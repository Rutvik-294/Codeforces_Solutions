def solve():
    n = int(input())
    arr = list(map(int, input().split()))
    dp = [0]*n
    dp[n-1] = arr[n-1]
    for i in range(n-2,-1,-1):
        dp[i] = max(arr[i], dp[i+1]+1)
    print(max(dp))

t = int(input())
for _ in range(t):
    solve()