from collections import deque

n,k = map(int, input().split())
a = list(map(int, input().split()))


dq = deque()  # [pos, cnt] を保持
cur = 0
ans = 0

for i in range(n):
    # 1. 長さ K に達した区間を終了
    if i >= k and dq and dq[0][0] == i - k:
        cur -= dq[0][1]
        dq.popleft()

    if cur > a[i]:
        # 2. 開始位置が早い（先に期限が来る）区間から終了
        diff = cur - a[i]
        while diff > 0:
            if dq[0][1] <= diff:
                diff -= dq[0][1]
                dq.popleft()
            else:
                dq[0][1] -= diff
                diff = 0
        cur = a[i]
    elif cur < a[i]:
        # 3. 不足分を列 i から新規開始
        need = a[i] - cur
        ans += need
        dq.append([i, need])
        cur = a[i]

    print(cur, dq)

print(ans)


