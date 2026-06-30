from collections import Counter

def solve():
    n = int(input())
    a = list(map(int, input().split()))

    runs = []
    i = 0
    while i < n:
        j = i
        while j < n and a[j] == a[i]:
            j += 1
        runs.append((a[i], j - i))
        i = j

    freq = Counter(v for v, c in runs)
    bad = [v for v in freq if freq[v] > 1]

    if len(bad) == 0:
        print("YES")

    elif len(bad) == 1:
        x = bad[0]
        xruns = [(i, c) for i, (v, c) in enumerate(runs) if v == x]

        if len(xruns) == 2:
            i1, c1 = xruns[0]
            i2, c2 = xruns[1]
            if i2 == i1 + 2:
                mid_val, mid_c = runs[i1 + 1]
                if mid_c == 1 and freq[mid_val] == 1:
                    print("YES")
                else:
                    print("NO")
            else:
                print("NO")

        elif len(xruns) == 3:
            i1, c1 = xruns[0]
            i2, c2 = xruns[1]
            i3, c3 = xruns[2]
            if i2 == i1 + 2 and i3 == i2 + 2:
                mid1_val, mid1_c = runs[i1 + 1]
                mid2_val, mid2_c = runs[i2 + 1]
                if mid1_val == mid2_val and mid1_c == 1 and mid2_c == 1 and freq[mid1_val] == 2:
                    print("YES")
                else:
                    print("NO")
            else:
                print("NO")

        else:
            print("NO")

    elif len(bad) == 2:
        x, y = bad[0], bad[1]
        xruns = [(i, c) for i, (v, c) in enumerate(runs) if v == x]
        yruns = [(i, c) for i, (v, c) in enumerate(runs) if v == y]

        combined = sorted([(i, 'x', c) for i, c in xruns] + [(i, 'y', c) for i, c in yruns])

        alternates = all(combined[k][1] != combined[k+1][1] for k in range(len(combined)-1))

        if not alternates:
            print("NO")
            return

        inner = combined[1:-1]
        if all(c == 1 for _, _, c in inner):
            print("YES")
        else:
            print("NO")

    else:
        print("NO")

t = int(input())
for _ in range(t):
    solve()