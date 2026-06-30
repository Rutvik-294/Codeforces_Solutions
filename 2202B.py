def solve():
    n = int(input())
    s = str(input())
    st = n%2
    if st == 1 and (not(s[0] == 'a' or s[0] == '?')):
        print("NO")
        return
    
    s = s[st:]

    for i in range(n//2):
        if not (s[2*i] != s[2*i+1] or (s[2*i]=='?' and s[2*i+1]=='?')):
            print("NO")
            return
        
    print("YES")
    return    
               
t = int(input())
for _ in range(t):
    solve()