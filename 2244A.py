import math

def solve():
    n = int(input())
    string = str(input())
    out = 0
    temp = 0
    for i in range(n):
        if string[i] == '#':
            temp += 1
        else:
            temp = math.ceil(temp/2)
            out = max(out,temp)
            temp = 0
        if i==n-1 :
            temp = math.ceil(temp/2)    
            out = max(out,temp)  
    print(out)        

t = int(input())
for _ in range(t):
    solve()