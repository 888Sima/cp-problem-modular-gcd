n, m = map(int, input().split())
a = list(map(int, input().split()))
dp = [False] * m
dp[0] = True
for x in a:
    new_dp = dp[:]
    for r in range(m):
        if dp[r]: new_dp[(r + x) % m] = True
    dp = new_dp
print(1)