from collections import Counter, defaultdict
from itertools import product


def strip_test():
    def canonical(ds):
        return min(ds, ds[::-1], tuple(-x for x in ds),
                   tuple(-x for x in ds[::-1]))

    certificates = {}
    peak_certificates = defaultdict(set)
    for xs in product(range(4), repeat=7):
        curvature = canonical(tuple(a - 2*b + c for a, b, c in
                                    zip(xs, xs[1:], xs[2:])))
        counts = [Counter(b-a for a, b in zip(xs, xs[k:]))
                  for k in range(1, len(xs))]
        profile = tuple(max(histogram.values()) for histogram in counts)
        shifts = tuple(tuple(sorted(6*d - k*(xs[-1]-xs[0])
                                    for d, c in histogram.items() if c == height))
                       for k, (histogram, height) in enumerate(zip(counts, profile), 1))
        reflected = tuple(tuple(-d for d in ds[::-1]) for ds in shifts)
        peak_certificates[profile, min(shifts, reflected)].add(curvature)
        certificates.setdefault(curvature, (profile, xs))
        assert certificates[curvature][0] == profile
    buckets = defaultdict(list)
    for curvature, record in certificates.items():
        profile, xs = record
        buckets[profile].append(xs)
    single = sum(len(bucket) == 1 for bucket in buckets.values())
    print(len(certificates), len(buckets), single,
          Counter(map(len, buckets.values())), max(map(len, buckets.values())))
    print("collision", next((p, b[:2]) for p, b in buckets.items() if len(b) > 1))
    assert sum(map(len, peak_certificates.values())) == len(certificates)
    print("augmented profiles, singleton classes, maximum bucket",
          len(peak_certificates),
          sum(len(b) == 1 for b in peak_certificates.values()),
          max(map(len, peak_certificates.values())))


def response(edges, n):
    out = []
    for b in range(2):
        counts = [0] * (len(edges)+1)
        for tail in product(range(2), repeat=n-2):
            labels = (0, b, *tail)
            counts[sum(labels[i] != labels[j] for i, j in edges)] += 1
        out.append(counts)
    return out


def ising_test():
    first_triangle = [(0, 1), (1, 2), (2, 0)]
    leaf = first_triangle + [(2, 3), (3, 4), (4, 2), (2, 5)]
    leafless = first_triangle + [(3, 4), (4, 5), (5, 3), (2, 3)]
    assert response(leaf, 6) == response(leafless, 6)
    print("response", response(leaf, 6))


ising_test()
strip_test()
