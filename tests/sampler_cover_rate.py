n = 2000
m = n*30
dp = {}
dp[(0, 0)] = 1.
dp[(0, -1)] = 0.
for j in range(1, n+1):
    dp[(0, j)] = 0.
for i in range(1, m+1):
    dp[(i, -1)] = 0
    for j in range(0, n+1):
        dp[(i, j)] = (dp[(i-1, j-1)] * (n-j+1) + dp[(i-1, j)] * (j))/n
        # print(int(dp[(i,j)]),end="  ")
    # print()
tot = 0.
for i in range(0, n+1):
    tot = tot + dp[(m, i)]

print(dp[(m, n)]/tot)
