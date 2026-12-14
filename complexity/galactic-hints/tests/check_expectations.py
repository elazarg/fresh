"""RU17–18. Finite exact checks of the conditional means and path scaling."""
from fractions import Fraction as F
from itertools import combinations, product


def means(values):
    if len(values) == 1:
        return {(0, 0): values[0]}
    half = len(values)//2
    left, right = means(values[:half]), means(values[half:])
    table = {(0, 0): (left[0, 0]+right[0, 0])/2,
             (half, 0): left[0, 0], (half, 1): right[0, 0]}
    for a, b, c in product(range(1, half), range(2), range(2)):
        table[a+c*half, b] = (left[a, b]+right[a, b ^ c])/2
    return table


def transforms():
    for n in range(1, 7):
        size = 2**n
        # Basis vectors test the entire linear map.
        for x in range(size):
            table = means([F(int(i == x)) for i in range(size)])
            assert len(table) == 2*size-1 and table[0, 0] == F(1, size)
            for a in range(1, size):
                b = (a & x).bit_count() % 2
                assert table[a, b] == F(2, size) and table[a, 1-b] == 0
                sign = (-1)**b
                assert (table[a, 0]-table[a, 1])/2 == F(sign, size)
                assert table[0, 0]+F(sign, size) == table[a, 0]


def path_scaling():
    # Walsh circuit with redundant cancellation and arbitrary gate scalings.
    n = 3
    size = 2**n
    gates = []
    layer = list(range(size))
    for j in range(n):
        prev = layer.copy()
        for i in range(size):
            left = i & ~(1 << j)
            gates.append((prev[left], 1, prev[left+(1 << j)], -1 if left != i else 1))
            layer[i] = size+len(gates)-1
    gates.append((layer[0], 311, layer[1], 281))
    gates.append((size+len(gates)-1, F(1, 311), layer[1], F(-281, 311)))
    layer[0] = size+len(gates)-1

    def run(scales):
        paths = [F(1)]*size
        values = [[F(int(x == y)) for x in range(size)] for y in range(size)]
        for i, (a, alpha, b, beta) in enumerate(gates, size):
            u, v = scales[i]*alpha/scales[a], scales[i]*beta/scales[b]
            paths.append(max(abs(u)*paths[a], abs(v)*paths[b]))
            assert abs(u)*paths[a]/paths[-1] <= 1 and abs(v)*paths[b]/paths[-1] <= 1
            values.append([u*x+v*y for x, y in zip(values[a], values[b])])
        for a, i in enumerate(layer):
            assert [x/scales[i] for x in values[i]] == [
                (-1)**((a & x).bit_count() % 2) for x in range(size)]
        return [paths[i]/abs(scales[i]) for i in layer]

    before = run([F(1)]*(size+len(gates)))
    after = run([F(1)]*size+[F((-3)**j, j+1) for j in range(len(gates))])
    assert before == after
    for k in range(1, size+1):
        for group in combinations(before, k):
            volume_sq = F(size)**k
            for p in group:
                volume_sq /= p*p
            assert volume_sq <= 4**len(gates)


if __name__ == "__main__":
    transforms()
    path_scaling()
    print("All basis vectors through 64 inputs and all 255 Walsh row subsets passed.")
