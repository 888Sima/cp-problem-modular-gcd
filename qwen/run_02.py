from itertools import combinations
from math import gcd
n, m = map(int, input().split())
a = list(map(int, input().split()))
best = 0
for r in range(1, n+1):
    for comb in combinations(a, r):
        if sum(comb) % m == 0:
            g = comb[0]
            for x in comb[1:]: g = gcd(g, x)
            best = max(best, g)
print(best)