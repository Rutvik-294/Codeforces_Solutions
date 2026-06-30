import numpy as np 

def solve():
    n,k=map(int,input().split())
    a=np.array(list(map(int,input().split())))
    b=np.array(list(map(int,input().split())))
    out=[]
    x=n*(k+1)-np.sum(b)
    indices = np.where(b == k)[0] + 1
    out.extend(indices.tolist())
    for i in range(k-1,0,-1):     
        if i in b:
            indices = np.where(b == i)[0]
            split_indices=np.arange(a[i]-1,len(indices),a[i])
            parts=np.split(indices,split_indices)
            for part in parts:
                shift_part=part+1
                net = np.repeat(shift_part, k - i + 1)
                out.extend(net.tolist())
    print(x)
    print(*out)        

t = int(input())
for _ in range(t):
    solve()