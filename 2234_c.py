def get_shifted_range(n, i):
    if n <= 0:
        return []    
    i = i % n     
    first_part = list(range(i + 2, n))
    second_part = list(range(0, max(0, i - 1)))
    return first_part + second_part

def solve():
    n = int(input())
    h = list(map(int, input().split()))
    fah = []
    for s in range(n):
        w1 = [0] * n
        w2 = [0] * n
        for i in range(1, n):
            w1[(s + i) % n] = max(w1[(s + i - 1) % n], h[(s + i - 1) % n])
        for i in range(1, n):
            w2[(s + n - i) % n] = max(w2[(s + n - i + 1) % n], h[(s + n - i) % n])
        w = [min(w1[i], w2[i]) for i in range(n)]
        fah.append(sum(w))
    print(*fah)

t = int(input())
for _ in range(t):
    solve()

