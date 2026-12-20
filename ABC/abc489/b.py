n, m = map(int, input().split())

st = set()
for _ in range(m) :
    a, b = map(int, input().split())
    if a > b :
        a, b = b, a
    st.add((a, b))

print(len(st))