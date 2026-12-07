from collections import deque 

n = int(input())
a = [list(map(int, input().split())) for _ in range(n)]

inf = 10**9
dist = [[inf for _ in range(n)] for _ in range(n)]

dist[0][0] = 1
q = deque()
q.append((0,0))

dr = [-1, 1, 0, 0]
dc = [0, 0, -1, 1]


while len(q) != 0 :
    r, c =  q.popleft()
    for i in range(4):
        nr = r + dr[i]
        nc = c + dc[i]
        if nr < 0 or nr >= n or nc < 0 or nc >= n : 
            continue
        ncnt = dist[r][c] + 1
        if ncnt%2 == 0 and a[r][c] <= a[nr][nc] : continue
        if ncnt%2 == 1 and a[r][c] >= a[nr][nc] : continue
        
        if dist[nr][nc] > dist[r][c] + 1 :
            dist[nr][nc] = dist[r][c] + 1
            q.append((nr, nc))
        

ans = dist[n-1][n-1]
if ans == inf :
    print(-1)
else :
    print(ans)