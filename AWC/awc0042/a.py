n, k = map(int, input().split())

tot = 0
for _ in range(n) :
    x = sum(map(int, input().split()))
    tot += (x + k-1)//k

print(tot)