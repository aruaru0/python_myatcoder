a, b  = map(int, input().split())

if a*2 <= b : 
    print(-1)
    exit()

a <<= 16
b <<= 16

tot, cnt = 0,0
while tot < b :
    tot += a
    a >>= 1
    cnt += 1

print(cnt)