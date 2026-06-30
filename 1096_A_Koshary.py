t=int(input())
while t>0:
    x,y=map(int,input().split())
    if x%2!=0 and y%2!=0:
        print("NO")
    else:
        print("YES")    
    t-=1