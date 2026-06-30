def solve():
    a=list(map(int,input().split()))
    a.sort(reverse=True)
    sum=a[0]-a[1]-a[2]-a[3]-a[4]-a[5]-a[6]   
    print(sum)
    
t=int(input())
for _ in range(t):
    solve()