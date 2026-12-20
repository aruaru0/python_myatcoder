n, s, t = map(int, input().split())
d = list(map(int, input().split()))
d.sort()

for e in d :
    if e <= s :
        s += e
if s >= t :
    print("Yes")
else :
    print("No")