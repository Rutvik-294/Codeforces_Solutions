def solve():
    n = int(input())
    arr = [n]
    for i in range(1, n+1):
        arr += [i, i]
    arr += list(range(1, n+1))
    arr += list(range(1, n))  
    print(*arr) 

t = int(input())
for _ in range(t):
    solve()