n, m, t = map(int, input().split())

score = [0] * n
cnt = [0] * n

for _ in range(m) :
    c, s = map(int, input().split())
    c -= 1
    score[c] += s
    cnt[c] += 1


ans = 0
for s, c in zip(score, cnt) :
    if s < t * c : ans += 1

print(ans)