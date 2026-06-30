t=int(input())
while t>0:
    n=int(input())
    arr=list(map(int,input().split()))
    out=[x for x in arr if x%6==0]+[x for x in arr if x%2==0 and x%6!=0]+[x for x in arr if x%2!=0 and x%3!=0]+[x for x in arr if x%3==0 and x%6!=0]
    print(*out)
    t-=1