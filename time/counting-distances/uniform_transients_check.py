def partitions(total, minimum=1):
    if total == 0:
        yield ()
    for first in range(minimum, total + 1):
        for rest in partitions(total - first, first):
            yield (first,) + rest


def make_matrix(sizes, padding=0):
    labels = [label for label, size in enumerate(sizes) for _ in range(size)]
    labels += [-1] * padding
    return tuple(
        tuple(0 if i == j else 2 if a == b else len(labels) + 1
              if -1 in (a, b) else sum(sizes) + 1
              for j, b in enumerate(labels)) for i, a in enumerate(labels)
    )


def update(matrix):
    return tuple(tuple(sum(a != b for a, b in zip(x, y)) for y in matrix)
                 for x in matrix)


def orbit(matrix):
    history = []
    while matrix not in history:
        history.append(matrix)
        matrix = update(matrix)
    return history.index(matrix), len(history) - history.index(matrix), history


def bound(n):
    if n == 1:
        return 0
    if n <= 3:
        return 1
    if n <= 6:
        return 2
    return 2 * ((n - 3).bit_length() - 1)


if __name__ == "__main__":
    count = 0
    for n in range(1, 13):
        for sizes in partitions(n):
            start, period, _ = orbit(make_matrix(sizes))
            assert start <= bound(n) and period <= 2
            count += 1
    for rounds in range(1, 6):
        sizes = (1, 1, 2) if rounds == 1 else (
            (1, 1) + tuple(2**r for r in range(1, rounds)) + (3,)
        )
        for padding in (0, 2):
            start, period, history = orbit(make_matrix(sizes, padding))
            assert start == bound(sum(sizes) + padding) == 2 * rounds
            assert period == 1
            assert sum(map(sum, history[-2])) < sum(map(sum, history[-1]))
    print(f"Checked {count} size partitions and ten full-matrix threshold examples.")
