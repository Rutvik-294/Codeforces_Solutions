def solve():
    n = int(input())
    arr = []
    for i in range(n):
        a,b = map(int, input().split())
        arr.append((a, b/100))

    score = 0

    for i in range(n-1,-1,-1):
        score = max(score, score*(1-arr[i][1])+arr[i][0])
    
        
    print(score)    
    

t = int(input())
for _ in range(t):
    solve()