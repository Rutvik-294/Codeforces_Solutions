import itertools
def solve():
    n = int(input())
    a = list(map(int, input().split()))
    a.sort()
    req = []
    left_count = 0 
    for item, group in itertools.groupby(a):
        block_len = len(list(group))
        L = left_count
        R = n - left_count - block_len
        current_max = max(L, R)
        req.append(current_max)
        left_count += block_len
    print(min(req))    

t = int(input())
for _ in range(t):
    solve()