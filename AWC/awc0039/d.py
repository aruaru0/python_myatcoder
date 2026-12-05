import heapq

n, m = map(int, input().split())

node = [[] for  _ in range(n)]
for _ in range(m) :
    u, v, c = map(int, input().split())
    u -= 1
    v -= 1
    node[u].append((v, c))


inf = 10**18
dist = [inf] * n
pq = []
heapq.heappush(pq, (0, 0))
dist[0] = 0

while len(pq) != 0 :
    cur_cost, cur_to = heapq.heappop(pq)
    if cur_cost > dist[cur_to] :
        continue
    for e in node[cur_to] :
        to, cost = e[0], e[1]
        if dist[to] > dist[cur_to] + cost :
            dist[to] = dist[cur_to] + cost
            heapq.heappush(pq, (dist[to], to))

print(dist[n-1])