n = int(input())
s = input()

# prefix: minimal i s.t. s[0..i] has A,B,C
p = -1
cnt = [0, 0, 0]
for i in range(n):
    cnt[ord(s[i]) - 65] += 1
    if cnt[0] and cnt[1] and cnt[2]:
        p = i
        break

# suffix: maximal j s.t. s[j+1..n-1] has A,B,C
q = -1
cnt = [0, 0, 0]
for i in range(n - 1, -1, -1):
    cnt[ord(s[i]) - 65] += 1
    if cnt[0] and cnt[1] and cnt[2]:
        q = i - 1
        break

ans = 0
if p >= 0 and q >= 0:
    cnt = [0, 0, 0]
    ok = 0
    r = -1
    for l in range(n):
        while r + 1 < n and ok < 3:
            r += 1
            c = ord(s[r]) - 65
            cnt[c] += 1
            if cnt[c] == 1:
                ok += 1
        if ok < 3:
            break
        i = l - 1
        if i >= p and r <= q:
            ans += q - r + 1
        c = ord(s[l]) - 65
        cnt[c] -= 1
        if cnt[c] == 0:
            ok -= 1

print(ans)
