from atcoder.scc import SCCGraph


n = int(input())

g = SCCGraph(n)
a = list(map(int, input().split()))
for i in range(n) :
    g.add_edge(i, a[i]-1)


ans = 0
for e in g.scc() :
    if len(e) != 1 :
        ans += len(e)

print(ans)