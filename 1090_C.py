def solve():
    n=int(input())
    a=[]
    for i in range(n):
        a+=[i+1,3*n-(2*i+1),3*n-2*i]
    print(*a)    

t=int(input())
for _ in range(t):
    solve()