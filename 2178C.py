def solve():
    n = int(input())
    a = list(map(int, input().split()))
    pf = [0] * (n + 1)
    sf = [0] * n
    for i in range(1, n):
        pf[i + 1] = pf[i] + abs(a[i])
    for i in range(n - 1, 0, -1):
        sf[i - 1] = sf[i] - a[i]
    
    ans = sf[0]
    for i in range(1, n):
        ans = max(ans, a[0] + pf[i] + sf[i])
    print(ans)        


t = int(input())
for _ in range(t):
    solve()