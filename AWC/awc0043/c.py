import sys
sys.setrecursionlimit(10**6)

n = int(input())

node  = [[] for _ in range(n)]
for i, e in enumerate(list(map(int, input().split()))):
    e -= 1
    node[e].append(i+1)


w = list(map(int, input().split()))

def dfs(cur) : 
    tot = w[cur]
    for e in node[cur] :
        dfs(e)
        tot += w[e]
    w[cur] = tot

dfs(0)

inf = 10**18
ans = 0
for e in node :
    if len(e) == 0 : continue
    mi, mx = inf, -inf 
    for v in e :
        mi = min(mi, w[v])
        mx = max(mx, w[v])
    ans = max(ans, mx - mi)

print(ans)