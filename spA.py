def solve():
    a,b,x = map(int, input().split())
    buff = 0
    out = abs(a-b)
    while a != b:
        if a > b:
            a //= x
        else:
            b //= x
        buff += 1    
        out = min(out, abs(a-b) + buff)    
    print(out)    


               

t = int(input())
for _ in range(t):
    solve()