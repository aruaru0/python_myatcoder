import sys
from bisect import bisect_left, bisect_right


def main():
    input = sys.stdin.buffer.readline
    n, q = map(int, input().split())

    pts = []
    for _ in range(n):
        x, v = map(int, input().split())
        pts.append((x, v))
    pts.sort()

    xs = [p[0] for p in pts]
    a = [p[1] for p in pts]

    # スコアを座標圧縮
    uniq = sorted(set(a))
    comp = {v: i for i, v in enumerate(uniq)}
    A = [comp[v] for v in a]
    d = len(uniq)

    # Mo のブロック幅（移動回数が最小になるよう調整）
    B = max(1, int(n * 1.25 / (q ** 0.5))) if q else 1

    ans = [0] * q
    qs = []
    for j in range(q):
        L, R = map(int, input().split())
        l = bisect_left(xs, L)
        r = bisect_right(xs, R) - 1
        if l <= r:
            b = l // B
            qs.append((b, r if b % 2 == 0 else -r, l, r, j))

    qs.sort()

    # cnt[v] = 現在の区間内のスコア v の人数, eq = 同スコアのペア数
    cnt = [0] * d
    cl = 0
    cr = -1
    eq = 0
    cntl = cnt
    Al = A

    for _, _, l, r, j in qs:
        if cl > l:
            for v in Al[l:cl]:
                c = cntl[v]
                eq += c
                cntl[v] = c + 1
            cl = l
        if cr < r:
            for v in Al[cr + 1:r + 1]:
                c = cntl[v]
                eq += c
                cntl[v] = c + 1
            cr = r
        if cl < l:
            for v in Al[cl:l]:
                c = cntl[v] - 1
                eq -= c
                cntl[v] = c
            cl = l
        if cr > r:
            for v in Al[r + 1:cr + 1]:
                c = cntl[v] - 1
                eq -= c
                cntl[v] = c
            cr = r

        m = r - l + 1
        ans[j] = m * (m + 1) // 2 - eq

    sys.stdout.write("\n".join(map(str, ans)) + "\n")


main()
