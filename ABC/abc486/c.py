n, k = map(int, input().split())
s = input()

ans = 0
for i in range(k) :
    cnt, pre = 0, ' '
    for j in range (i, n, k) :
        if s[j] == pre :
            continue
        if s[j] == 'o' :
            cnt+=1
        pre = s[j]
    ans += cnt

print(ans)