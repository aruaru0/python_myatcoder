n = int(input())
s = input()

ans = []
for e in s :
    if e == 'A' : ans.append("Alpha")
    if e == 'B' : ans.append("Bravo")
    if e == 'C' : ans.append("Charlie")


print(*ans)
