def solve():
    n, m = map(int, input().split())
    a = list(map(int, input().split()))

    ans = 0
    for g in range(max(a), 0, -1):
        # Filter elements divisible by g
        b = [x for x in a if x % g == 0]
        if not b:
            continue

        # dp[i] will store a boolean indicating if sum % m == i is possible
        dp = [False] * m
        dp[0] = True # An empty subsequence (sum 0) is possible

        for x in b:
            # Since we are adding x, we iterate backwards to avoid using x multiple times in a single pass
            for i in range(m):
                if dp[i]:
                    dp[(i + x // g) % m] = True # Use x/g because we are working with sum/g here

        if dp[0]: # If sum % m == 0 is possible for sum of (elements // g)
            ans = g
            break

    print(ans)

solve()
