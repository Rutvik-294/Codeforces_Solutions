def solve():
    s = str(input())
    n = len(s)
    rem = sum(int(char) for char in s) % 9
    x=0
    y=0
    for i in range(n):
        if s[i] == '2':
            x += 1
        elif s[i] == '3':
            y += 1

    for i in range(x+1):
        for j in range(y+1):
            if (rem + 2*i + 6*j) % 9 ==0:
                print("YES")
                return
    print("NO")
    return        
        
 
t = int(input())
for _ in range(t):
    solve()