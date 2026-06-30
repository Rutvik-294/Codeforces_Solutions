def solve():
    n,k=map(int,input().split())
    a=list(map(int,input().split()))
    p_idx=int(input())-1

    target = a[p_idx]
    other = 1 - target

    l_bound = p_idx
    while l_bound > 0 and a[l_bound - 1] == target:
        l_bound -= 1
        
    r_bound = p_idx
    while r_bound < n - 1 and a[r_bound + 1] == target:
        r_bound += 1
        
    def count_strips(segment):
        count = 0
        in_strip = False
        for val in segment:
            if val == other:
                if not in_strip:
                    count += 1
                    in_strip = True
            else:
                in_strip = False
        return count

    x = count_strips(a[:l_bound])
    y = count_strips(a[r_bound + 1:])
        
    print(2 * max(x, y))


t = int(input())
for _ in range(t):
    solve()