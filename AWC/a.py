n, m, q = map(int, input().split())

ps = []
for _ in range(m) :
    p, c = input().split()
    ps.append((int(p)-1, c))


for _ in range(q) :
    t = input()
    ok = True
    for e in ps :
        if t[e[0]] != e[1] :
            ok = False
            break
    if ok :
        print("Yes")
    else:
        print("No")