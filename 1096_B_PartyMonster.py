t=int(input())
while t>0:
    n=int(input())
    s=str(input())
    if s.count("(")==n/2:
        print("YES")
    else:
        print("NO")    
    t-=1