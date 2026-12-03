"""Run the literal cascade on either pinned scbursts experimental event file."""
import argparse
from bisect import bisect_right
from decimal import Decimal
from hashlib import sha1
from pathlib import Path

BLOBS = {
    'example1_tac.evt': '57ed21d1ca257311edba68dcf2c9de11cc0cd7b8',
    'example2.dwt': '1f40c2d73fc3e962644f61c184c831b24d4a071f',
}


def ticks(value, units):
    exact = Decimal(value) * units
    assert exact == int(exact)
    return int(exact)


def decode(name, data):
    blob = sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()
    if blob != BLOBS.get(name):
        raise ValueError(f'Unexpected file name or bytes for {name}: git blob {blob}')
    lines = data.decode('ascii').splitlines()
    if name.endswith('.evt'):
        header = lines[lines.index('Segments') + 1].split()
        start, end = [ticks(x, 10**9) for x in header[2:4]]
        records = [line.split() for line in lines[lines.index('Events') + 1:]]
        times = [ticks(row[1], 10**9) for row in records]
        states = [int(row[4]) for row in records]
        assert all(a < b for a, b in zip(times, times[1:])) and start < times[0] < times[-1] < end
        assert len(records) == 460 and states == [1, 0] * 230
        return start, end, [start] + times, [0] + states
    assert lines[0] == 'Segment: 1   Dwells: 11617'
    times, states = [], []
    t = 0
    for line in lines[1:]:
        bit, duration = line.split()
        times.append(t)
        states.append(int(bit))
        width = ticks(duration, 10**6)  # This file uses milliseconds.
        assert width > 0
        t += width
    assert len(states) == 11617 and states == [1, 0] * 5808 + [1]
    return 0, t, times, states


def run(trace, cadence_ns, phase_ns):
    start, end, times, states = trace
    count1 = count2 = 0
    left1 = left2 = None
    grid = range(start + phase_ns, end, cadence_ns)
    for t in grid:
        bit = states[bisect_right(times, t) - 1]
        if left1 is None:
            left1 = bit
        else:
            if left1 != bit:
                count1 += 1
                if left2 is None:
                    left2 = left1
                else:
                    count2 += left2 != left1
                    left2 = None
            left1 = None
    return len(grid), count1, count2


def report(name, data):
    trace = decode(name, data)
    print(name, 'segment seconds', (trace[1] - trace[0]) / 10**9)
    print('cadence_ms phase_ms N C1 C2 z boundary position')
    for cadence in (100000, 500000, 1000000, 2000000):
        for phase in (0, cadence // 2):
            n, c, d = run(trace, cadence, phase)
            if 4*d <= c:
                position = 'below' if 4*d < c else 'on excluded lower edge'
            elif d*(3*n-4*c) > c*(n-2*c):
                position = 'above'
            else:
                position = 'inside'
            print(cadence/1e6, phase/1e6, n, c, d,
                  f'{d/c:.6f}', f'{(1-2*c/n)/(3-4*c/n):.6f}', position)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('files', type=Path, nargs='+', help='Unmodified event files from the note')
    for path in parser.parse_args().files:
        report(path.name, path.read_bytes())
