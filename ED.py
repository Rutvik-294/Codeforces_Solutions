import sys
input = sys.stdin.readline

def solve():
    
    n, k = map(int, input().split())
    s = input().strip()
    
    L = [0] * (n + 1)
    for i in range(n):
        L[i+1] = L[i] + (1 if s[i] == '(' else 0)
        
    R = [0] * (n + 1)
    for i in range(n - 1, -1, -1):
        R[i] = R[i+1] + (1 if s[i] == ')' else 0)
        
    M = n + 1
    j = -1
    for i in range(n + 1):
        if L[i] + R[i] < M:
            M = L[i] + R[i]
            j = i
            
    d = min(k, M)
    x = min(d, L[j])
    y = d - x
    
    ans = ['0'] * n
    
    for i in range(j):
        if s[i] == '(' and x > 0:
            ans[i] = '1'
            x -= 1
            
    for i in range(j, n):
        if s[i] == ')' and y > 0:
            ans[i] = '1'
            y -= 1
            
    print("".join(ans))

t = int(input())
for _ in range(t):
    solve()