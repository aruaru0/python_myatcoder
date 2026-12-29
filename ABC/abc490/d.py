from collections import deque

n, m, y = map(int, input().split())
p = list(map(int, input().split()))

node = [[] for _ in range(n)]
for _ in range(m) :
    u, v, c = map(int, input().split())
    u -= 1
    v -= 1
    c -= 1
    node[u].append((v, c))
    node[v].append((u, c))

inf = 10**18

def bsf(s) :
    dist = [inf] * n
    dist[0] = 0
    q = deque([0])
    while len(q) != 0 :
        cur = q.popleft()
        for to, c in node[cur] :
            if (s>>c)%2 == 0 : continue
            if dist[to] != inf : continue
            dist[to] = dist[cur] + 1
            q.append(to)

    return dist[n-1]
    
    

ans = inf
for s in range(1<<8) :
    tot = 0
    for i in range(8):
        if (s>>i)%2 == 1 : tot += p[i]
    if tot > y : continue
    ret = bsf(s)
    ans = min(ans, ret)

if ans == inf :
    print(-1)
else :
    print(ans)

