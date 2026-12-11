m, s = map(int, input().split())
b = list(map(int, input().split()))

q, r = s//m, s%m
for i in range(m):
    b[i] += q
    if i < r :
        b[i] += 1

a = [0] * (m+1)
for i in range(m) :
    a[i+1] = a[i] + b[i]


n = int(input())
for _ in range(n): 
    l, r = map(int,input().split())
    print(a[r]-a[l-1])
      