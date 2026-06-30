from collections import Counter
def solve():
    n = int(input())
    a = list(map(int, input().split()))
    
    cnt = Counter(a)
    
    m = 0
    while cnt[m] > 0:
        m += 1
    
    for v in range(m):
        cnt[v] -= 1
    others = sorted(
        (v for v, c in cnt.items() for _ in range(c)),
        reverse=True
    )
    
    lo = len(others)
    M = others[0] if others else 0
    rest_len = lo - 1 if others else 0
    
    best = 0
    
    for k in range(m + 1):
        r = m - k
        score = (k * k                            
                 + (k + M) * (1 if others else 0) 
                 + r * k + r * (r + 1) // 2       
                 + r * M * (1 if others else 0)    
                 + rest_len * (m + M))             
        if not others:
            score = k * k + r * k + r * (r + 1) // 2 
        best = max(best, score)
    
    if others:
        alt = sum(others) + m * M + m * (m + 1) // 2
        best = max(best, alt)
    
    print(best)

t = int(input())
for _ in range(t):
    solve()