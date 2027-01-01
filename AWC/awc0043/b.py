n, m = map(int, input().split())

r = [(e, i) for i, e in enumerate(list(map(int, input().split())))]

r.sort(reverse=True)

p = [[] for _ in range(n)]
for _ in range(m):
    u, v = map(int, input().split())
    u -= 1
    v -= 1
    p[u].append(v)
    p[v].append(u)

for i in range(n) :
    p[i].sort()


pos = [0] * n

used = [False] * n
for e, i in r :
    if used[i] == True : continue
    used[i] = True
    while used[p[i][pos[i]]] == True :
        pos[i] += 1
    pair = p[i][pos[i]]
    pos[i] += 1
    used[pair] = True
    if i == 0 :
        print(pair+1)
        break
    if pair == 0 :
        print(i+1)
        break
    

