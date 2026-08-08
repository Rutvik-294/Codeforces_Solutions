def solve():
    n = int(input())
    weights = list(map(int, input().split()))
    if n%2==1:
        return("NO")
    max_e = 0
    min_e = float('inf')
    for i in range(0,n,2):
        min_e = min(min_e,weights[i])
    for i in range(1,n,2):
        max_e = max(max_e,weights[i])    
    if min_e >= max_e+2 :
        return("YES")
    else :
        return("NO")
        
            
t = int(input())
for _ in range(t):
    print(solve())