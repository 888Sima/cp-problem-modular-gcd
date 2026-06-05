from itertools import combinations
from math import gcd
import sys

def bf():
    data = sys.stdin.read().split()
    if not data: return
    n, m = int(data[0]), int(data[1])
    a = [int(x) for x in data[2:2+n]]
    best = 0
    for r in range(1, n+1):
        for comb in combinations(a, r):
            if sum(comb) % m == 0:
                g = comb[0]
                for x in comb[1:]: g = gcd(g, x)
                best = max(best, g)
    print(best)

if __name__ == "__main__":
    bf()