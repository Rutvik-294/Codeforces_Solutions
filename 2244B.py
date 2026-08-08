def solve():
    n = int(input())
    stack = list(map(int, input().split()))
    
    sum = 0
    for i in range(n):
        sum += stack[i]
        if(sum < (i+2)*(i+1)/2) :
            print("NO")
            return
            
    print("YES")        
            
t = int(input())
for _ in range(t):
    solve()