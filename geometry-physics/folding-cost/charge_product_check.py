from itertools import combinations

from rank_check import differences, rank


if __name__ == "__main__":
    vertices = range(6)
    weight = 0
    for size in range(7):
        subsets = list(combinations(vertices, size))
        incidence = [tuple(i in subset for i in vertices) for subset in subsets]
        assert rank(differences(incidence)) == (0 if size in (0, 6) else 5)
        if size in (2, 3, 4):
            for i in vertices:
                contains = [sum(subset) for subset in subsets if i in subset]
                omits = [sum(subset) for subset in subsets if i not in subset]
                # Integer margins remain strict under shifts smaller than
                # sqrt(13)/100 per generator in each sum.
                assert min(max(contains) - min(omits),
                           max(omits) - min(contains)) >= 1
            weight += 2**6
        else:
            weight += 2**(0 if size in (0, 6) else 5)
    assert weight == 258
    assert (weight - 1).bit_length() == 9
    print("Verified slice ranks, cut obstructions and Kraft demand 258 > 256.")
