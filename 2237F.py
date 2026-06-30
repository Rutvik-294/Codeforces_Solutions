import sys
input = sys.stdin.readline

def solve():
    n, m = map(int, input().split())
    arr = list(map(int, input().split()))
    
    err = n + m + 5
    tree = [-10**9] * (2 * err)
    
    def update(i, val):
        i += err
        tree[i] = val
        i //= 2
        while i > 0:
            left = tree[2 * i]
            right = tree[2 * i + 1]
            tree[i] = left if left > right else right
            i //= 2

    def query_max(l, r):
        l += err
        r += err
        res = -10**9
        while l <= r:
            if l % 2 == 1:
                if tree[l] > res: res = tree[l]
                l += 1
            if r % 2 == 0:
                if tree[r] > res: res = tree[r]
                r -= 1
            l //= 2
            r //= 2
        return res

    L = n
    tree[L + err] = 1 if arr[0] == 1 else 0
    idx = (L + err) // 2
    while idx > 0:
        left = tree[2 * idx]
        right = tree[2 * idx + 1]
        tree[idx] = left if left > right else right
        idx //= 2
        
    base = -10**9
    
    for i in range(2, n + 1):
        L = n - i + 2
        R = L + m - 1
        
        M_val = tree[R + err]
        if base > M_val: M_val = base
        
        MAX_val = query_max(L, R)
        if base > MAX_val: MAX_val = base
        
        if M_val > base:
            base = M_val
            
        next_L = L - 1
        update(next_L, MAX_val)
        
        idx_upd = next_L + arr[i - 1] - 1
        curr = tree[idx_upd + err]
        if base > curr: curr = base
        
        update(idx_upd, curr + 1)
        
    ans_kept = tree[m + err]
    if base > ans_kept: ans_kept = base
    
    print(n - ans_kept)

t = int(input())
for _ in range(t):
    solve()