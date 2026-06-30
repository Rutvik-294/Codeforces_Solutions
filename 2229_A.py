def solve():
    n = int(input())
    arr = list(map(int, input().split()))
    arr.sort()
    fin = (arr[n-1]+arr[0])//2
    ans = max(fin-arr[0],arr[n-1]-fin)
    print(ans)    

t = int(input())
for _ in range(t):
    solve()