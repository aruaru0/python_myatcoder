n = int(input())
a = list(map(int,input().split()))
b = list(map(int,input().split()))

ans = 0
for i in range(n) :
    cnt = 0
    for j in range(n) :
        if a[(i+j)%n] == b[j] :
            cnt += 1

    ans = max(ans, cnt)

print(ans)