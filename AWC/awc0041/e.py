from bisect import bisect_left


n, q = map(int, input().split())
h = list(map(int, input().split()))

def calc_right(arr):
    res = [n] * n
    st = []
    for i in range(n):
        while st and arr[st[-1]] < arr[i]:
            res[st.pop()] = i
        st.append(i)
    return res

r = calc_right(h)
l_rev = calc_right(h[::-1])

s = []
for i in range(n):
    R = r[i]
    L = n - 1 - l_rev[n - 1 - i] if l_rev[n - 1 - i] != n else -1
    s.append(R - L - 1)

s.sort()

for i in range(q) :
    x = int(input())
    out = n - bisect_left(s, x)
    print(out)



