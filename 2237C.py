def solve():
    n = int(input())
    a = [1, 0, 0]
    x = 0
    ans = 0
    pre = ""
    y = 0
    for c in input():
        if c == "0":
            x -= 1
        else:
            x += 1
        x %= 3
        if c == pre:
            y = 1
        else:
            y += 1
        pre = c
        ans += sum(a) - a[x]
        a[x] += 1
        ans -= (y - 1) // 2
    print(ans)

t = int(input())
for _ in range(t):
    solve()    