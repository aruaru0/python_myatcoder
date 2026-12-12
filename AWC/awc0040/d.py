import heapq

n, g, f = map(int, input().split())

a = []
for _ in range(n) :
    p, r = map(int, input().split())
    a.append((p, r))

a.append((g, 0))

a.sort()

pq = []
cnt = 0
for p, r in a :
    while len(pq) != 0 and p > f :
        f -= heapq.heappop(pq)
        cnt += 1
    if p > f :
        print(-1)
        exit()

    heapq.heappush(pq, -r)

print(cnt)