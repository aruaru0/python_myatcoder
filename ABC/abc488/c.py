n = int(input())
s = input()
d = [0] * (n + 1)
for i in range(n):
    d[i + 1] = d[i] + (s[i] == '1')
m = d[n]
print(m - max(d[i] - d[i - m] for i in range(m, n + 1)))
