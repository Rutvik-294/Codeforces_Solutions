from collections import Counter

def solve():
    n, k = map(int, input().split())
    a = list(map(int, input().split()))
    
    freq = Counter(a)
    distinct_vals = sorted(freq.keys())
    
    parts = []
    current_part = []
    for val in distinct_vals:
        if not current_part:
            current_part.append(val)
        elif val - current_part[-1] <= k:
            current_part.append(val)
        else:
            parts.append(current_part)
            current_part = [val]
    if current_part:
        parts.append(current_part)
        
    for part in parts:
        tot = 0
        for val in reversed(part):
            count = freq[val]
            tot += count

            if count % 2 == 0 :
                print("YES")
                return
                
            
            if tot % 2 == 0:
                print("YES")
                return
                
    print("NO")

t = int(input())
for _ in range(t):
    solve()