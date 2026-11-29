n, m = map(int, input().split())

d = set(list(map(int, input().split())))

for _ in range(m) :
    x, y = map(int, input().split())
    d.remove(x)
    d.add(y)

ans = list(d)
ans.sort()
print(*ans)