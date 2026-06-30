import math
def solve():
    n,x,y,z = map(int, input().split())
    out1 = math.ceil((n+10*z*y)/(x+10*y))
    out2 = math.ceil(n/(x+y))
    if(out1 > z and out1 < out2): 
        print(out1)
    else:
        print(out2)         

t = int(input())
for _ in range(t):
    solve()