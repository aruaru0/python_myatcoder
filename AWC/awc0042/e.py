from atcoder.segtree import SegTree

N, K, M = map(int, input().split())
A = list(map(int, input().split()))
S = [0]
for a in A:
  S.append(S[-1] + a)

seg0 = SegTree(max, -10**18, N+1)
seg1 = SegTree(max, -10**18, N+1)

seg0.set(0, 0)
seg1.set(0, 0)

for i in range(1, N+1):
  seg0.set(i, seg1.prod(max(0, i-M+1), i) - S[i])
  seg1.set(i, seg0.prod(max(0, i-K+1), i) + S[i])

print(max(seg0.get(N) + S[N], seg1.get(N)))
