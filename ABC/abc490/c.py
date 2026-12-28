w = int(input())
s1, s2 = input(), input()

dp = [0]*3
for a, b in zip(s1, s2) :
    tmp = [0]*3
    tmp[0] = max(dp)
    if a == '.' :
        tmp[1] = max(dp[0], dp[2]) + 1
    if b == '.' :
        tmp[2] = max(dp[0], dp[1]) + 1
    dp = tmp

print(max(dp))
