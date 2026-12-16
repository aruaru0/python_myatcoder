def count_inv(a, lim):
    n = len(a)
    tmp = [0] * n
    width = 1
    inv = 0
    while width < n:
        step = width << 1
        for l in range(0, n, step):
            mid = l + width
            if mid >= n:
                tmp[l:n] = a[l:n]
                continue
            r = l + step
            if r > n:
                r = n
            i = l
            j = mid
            k = l
            while i < mid and j < r:
                if a[i] <= a[j]:
                    tmp[k] = a[i]
                    i += 1
                else:
                    tmp[k] = a[j]
                    j += 1
                    inv += mid - i
                k += 1
            if i < mid:
                tmp[k:r] = a[i:mid]
            else:
                tmp[k:r] = a[j:r]
            if inv >= lim:
                return lim
        a, tmp = tmp, a
        width = step
    return inv


n, k = map(int, input().split())
A = list(map(int, input().split()))

lo = 1
hi = 10 ** 9 + 1
while hi - lo > 1:
    mid = (lo + hi) // 2
    p = [0] * (n + 1)
    s = 0
    for i in range(n):
        s += A[i] - mid
        p[i + 1] = s
    if count_inv(p, k) < k:
        lo = mid
    else:
        hi = mid

print(lo)
