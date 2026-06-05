import random
n, m = random.randint(1, 10), random.randint(1, 10)
a = [random.randint(1, 50) for _ in range(n)]
total = sum(a)
if total % m != 0: a[0] += (m - total % m)
print(f"{n} {m}")
print(" ".join(map(str, a)))