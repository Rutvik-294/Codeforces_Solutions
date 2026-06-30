def solve():
    n = int(input())
    arr = list(map(int, input().split()))
    out = []
    if arr[0] > 0 and arr[1] <0:
        out.append(0)
    for i in range(1,n-1):
        if arr[i] > 0 and arr[i-1] < 0:
            out.append(i-1)
        if arr[i] > 0 and arr[i+1] < 0:
            out.append(i)    
    if arr[n-1] > 0 and arr[n-2] < 0:
        out.append(n-2)
        out.append(n-1)
    if arr[n-1] > 0 and arr[n-2] > 0:
        out.append(n-1)    
    out1 = [x+1 for x in out]
    out1.sort(reverse=True)
    print(len(out))
    print(*out1)

t = int(input())

for _ in range(t):
    solve()