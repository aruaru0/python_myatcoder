from bisect import bisect_right

n, m = map(int, input().split())

w = list(map(int, input().split()))
b = list(map(int, input().split()))

ws = [0] * m
for i in range(m-1):
    ws[i+1] = max(ws[i], w[i])

for e in b :
    pos = bisect_right(ws, e)
    print(pos)