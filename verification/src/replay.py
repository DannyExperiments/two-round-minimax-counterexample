"""Independently enumerate four-ply games and compare coefficients exactly."""
from fractions import Fraction
from itertools import product
from math import comb


def winning_counts(alice_word, bob_word):
    rows = 4 if alice_word else 3
    cols = 4 if bob_word else 3
    size = rows * cols

    def cell(a, b, c, d):
        row = 2*a + c if alice_word else a + c
        col = 2*b + d if bob_word else b + d
        return row*cols + col

    histories = [cell(*bits) for bits in product(range(2), repeat=4)]
    result = [0] * (size + 1)
    for mask in range(1 << size):
        layer = [(mask >> index) & 1 for index in histories]
        for choose in (any, all, any, all):
            layer = [choose(layer[i:i+2]) for i in range(0, len(layer), 2)]
        if layer[0]:
            result[bin(mask).count("1")] += 1
    return result


def coefficients(counts):
    size = len(counts) - 1
    return [
        sum(counts[k] * (-1)**(j-k) * comb(size-k, j-k) for k in range(j+1))
        for j in range(size+1)
    ]


def evaluate(coeffs, value):
    return sum(a * value**i for i, a in enumerate(coeffs))


def convolve(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i+j] += a*b
    return result


ab, aB, Ab = (winning_counts(*flags) for flags in [(0, 0), (0, 1), (1, 0)])
assert ab[:4] == [0, 0, 0, 17] and aB[:4] == [0, 0, 0, 16]
a, b, c = (coefficients(counts) for counts in (ab, aB, Ab))
gap = [i-j for i, j in zip(a+[0]*3, b)]
r = [1, -38, 77, -69, 34, -9, 1]
assert gap == convolve([0, 0, 0, 1, -3, 3, -1], r)
mapped = [
    sum(r[k]*comb(6-k, j-k) for k in range(j+1))
    for j in range(7)
]
assert mapped == [1, -32, -98, -121, -76, -24, -3]
low, high = (Fraction(i, 10**15) for i in (27848605245219, 27848605245220))
assert evaluate(r, low) > 0 > evaluate(r, high)
p = Fraction(1, 1000)
assert evaluate(gap, p) >= p**3 * (1 - 597*p) > 0

# Rebuild the branch formulas as polynomial identities via exact interpolation:
# both sides have degree at most 12, so equality at 13 distinct points suffices.
for p0 in (Fraction(k, 12) for k in range(13)):
    q = 2*p0 - p0*p0
    shared = p0 + (1-p0)*p0*p0
    disjoint = q*q
    for coeffs, s in ((a, shared), (b, disjoint)):
        assert evaluate(coeffs, p0) == 2*(q-s)*q*q + s*(2*q-s)**2
    assert evaluate(c, p0) == (2*(q-shared)*q + shared*(2*q-shared))**2

for mode, counts in zip(("ab", "aB", "Ab"), (ab, aB, Ab)):
    print(mode, counts)
print("Exact gap at p=1/1000:", evaluate(gap, p))
print("Exact crossing bracket:", low, high)
print("Verified three polynomial identities and the crossing transformation.")
