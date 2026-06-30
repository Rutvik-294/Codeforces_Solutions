import heapq

def solve():
    n = int(input())
    
    a = [int(x) - 1 for x in input().split()]
    b_input = input().split()
    b = [int(x) - 1 if x != '-1' else -1 for x in b_input]
    
    visited = [False] * n
    cycle_of = [-1] * n
    cycles = []
    
    for i in range(n):
        if not visited[i]:
            c_idx = len(cycles)
            curr = i
            c_list = []
            while not visited[curr]:
                visited[curr] = True
                c_list.append(curr)
                cycle_of[curr] = c_idx
                curr = a[curr]
            cycles.append(c_list)
            
    cycle_length = [len(c) for c in cycles]
    num_cycles = len(cycles)
    
    src_cycle_mapped = [False] * num_cycles
    dest_cycle_used = [False] * num_cycles
    b_final = [-1] * n
    
    possible = True
    
    for i in range(n):
        if b[i] != -1:
            if b_final[i] != -1:
                if b_final[i] != b[i]:
                    possible = False
                    break
                continue
                
            u = b[i]
            c_src = cycle_of[i]
            c_dst = cycle_of[u]
            
            if cycle_length[c_src] != cycle_length[c_dst]:
                possible = False
                break
                
            if src_cycle_mapped[c_src] or dest_cycle_used[c_dst]:
                possible = False
                break
                
            src_cycle_mapped[c_src] = True
            dest_cycle_used[c_dst] = True
            
            curr_i = i
            curr_u = u
            for _ in range(cycle_length[c_src]):
                if b[curr_i] != -1 and b[curr_i] != curr_u:
                    possible = False
                    break
                if b_final[curr_i] != -1 and b_final[curr_i] != curr_u:
                    possible = False
                    break
                
                b_final[curr_i] = curr_u
                curr_i = a[curr_i]
                curr_u = a[curr_u]
                
            if not possible:
                break
                
    if not possible:
        print("NO")
        return
        
    pq = {}
    for c in range(num_cycles):
        if not dest_cycle_used[c]:
            L = cycle_length[c]
            if L not in pq:
                pq[L] = []
            for v in cycles[c]:
                pq[L].append(v)
                
    for L in pq:
        heapq.heapify(pq[L])
        
    for i in range(n):
        if b_final[i] == -1:
            c_src = cycle_of[i]
            L = cycle_length[c_src]
            
            if L not in pq:
                possible = False
                break
                
            u = -1
            while pq[L]:
                v = heapq.heappop(pq[L])
                if not dest_cycle_used[cycle_of[v]]:
                    u = v
                    break
                    
            if u == -1:
                possible = False
                break
                
            c_dst = cycle_of[u]
            src_cycle_mapped[c_src] = True
            dest_cycle_used[c_dst] = True
            
            curr_i = i
            curr_u = u
            for _ in range(L):
                b_final[curr_i] = curr_u
                curr_i = a[curr_i]
                curr_u = a[curr_u]
                
    if not possible:
        print("NO")
    else:
        print("YES")
        print(*(x + 1 for x in b_final))

t = int(input())
for _ in range(t):
    solve()