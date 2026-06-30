def solve():
    n = int(input())
    arr = list(map(int, input().split()))
    x = arr.count(0)
    y = arr.count(1)
    z = arr.count(2)
    ans = x + min(y,z) + (max(y,z)-min(y,z))//3
    print(ans)


t = int(input())
for _ in range(t):
    solve()