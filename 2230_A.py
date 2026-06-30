def solve():
    n,a,b = map(int,input().split())
    print((n//3)*(min(3*a,2*a+b,a+b,b))+(min(a,b) if n%3==1 else 0)+(min(2*a,a+b,b) if n%3==2 else 0))           
t = int(input())
for _ in range(t):
    solve()