import csv
from fractions import Fraction as F
from itertools import product
from math import comb
from pathlib import Path

here = Path(__file__).parent


def read(name):
    with (here / name).open(newline="", encoding="utf-8") as stream:
        return list(csv.reader(stream))[1:]


older = [tuple(map(int, row[1:])) for row in read("observational.csv")]
a, n, b, m = map(sum, zip(*older))
assert F(a, n) - F(b, m) == F(8, 100)
assert [F(a, n) - F(b, m) for a, n, b, m in older] == [F(-1, 10)] * 2
assert sum(F(a, n) for a, n, _, _ in older) / 2 == F(1, 4)
assert sum(F(b, m) for _, _, b, m in older) / 2 == F(35, 100)
(e, ey, en, eu), (d, dy, dn, du) = [
    tuple(map(int, row[1:])) for row in read("rollout.csv")
]
assert (e, d) == (ey + en + eu, dy + dn + du)
assert F(ey, e - eu) - F(dy, d - du) == F(11, 190)
assert F(ey, e) - F(dy, d) == F(7, 100)
bounds = {(i, j): F(ey + i, e) - F(dy + j, d)
          for i, j in product(range(eu + 1), range(du + 1))}
assert len(bounds) == 66
assert min(bounds.values()) == bounds[0, 10] == F(-3, 100)
assert max(bounds.values()) == bounds[5, 0] == F(12, 100)
assert all((v == 0) == (j-i == 7) and (v < 0) == (j-i >= 8)
           for (i, j), v in bounds.items())
assert bounds[2, 9] == 0 and bounds[2, 10] < 0
assert comb(12, 6) == 924
print("12 checks passed; enumerated 66 missing-outcome completions.")
