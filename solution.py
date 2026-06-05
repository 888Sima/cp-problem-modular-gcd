import sys

def get_divisors(x):
    divs = set()
    i = 1
    while i * i <= x:
        if x % i == 0:
            divs.add(i)
            divs.add(x // i)
        i += 1
    return divs

def main():
    data = sys.stdin.read().split()
    if not data: return
    n, m = int(data[0]), int(data[1])
    a = [int(x) for x in data[2:2+n]]
    
    all_divs = set()
    for x in a:
        all_divs |= get_divisors(x)
    
    for g in sorted(all_divs, reverse=True):
        b = [x // g for x in a if x % g == 0]
        if not b: continue
        
        dp = [False] * m
        for x in b:
            new_dp = dp[:]
            new_dp[x % m] = True
            for r in range(m):
                if dp[r]:
                    new_dp[(r + x) % m] = True
            dp = new_dp
            if dp[0]:
                print(g)
                return
    print(0)

if __name__ == "__main__":
    main()