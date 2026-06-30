def solve():
    n = int(input())
    arr = list(map(int, input().split()))
    
    k = 0
    for i in range(n - 1):
        if arr[i] > arr[i+1]:
            k = max(k, arr[i] - arr[i+1])
            
    for i in range(1, n):
        if arr[i-1] > arr[i]:
            arr[i] += k
    
    for i in range(n - 1):
        if arr[i] > arr[i+1]:
            print("NO")
            return
            
    print("YES")

t = int(input())
for _ in range(t):
    solve()