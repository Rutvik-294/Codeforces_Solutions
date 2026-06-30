def solve():
    n = int(input())
    a = list(map(int, input().split()))
    
    prefix = [0] * (n + 1)
    for i in range(n):
        prefix[i+1] = prefix[i] + a[i]
    
    suffmax = [0] * (n + 1)
    suffmax[n] = prefix[n]
    for i in range(n - 1, -1, -1):
        suffmax[i] = max(prefix[i], suffmax[i + 1])
    
    count = sum(1 for k in range(n) if suffmax[k+1] - prefix[k] > 0)
    print(count)

t = int(input())
for _ in range(t):
    solve()