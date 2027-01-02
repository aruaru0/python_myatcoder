import sys

n = int(input())
MOD = 10**9 + 7
digits = [int(ch) for ch in str(n)]

# unstarted[tight]: まだ 1 以上の数字を選んでいない通り数
# （スコアは常に 0、has_zero は 0）
unstarted = [0, 1]  # 最初は tight=1 で 1 通り

# cnt[tight][has_zero][last]: 通り数
# sumB[tight][has_zero][last]: 基本スコア B の総和
cnt = [[[0] * 10 for _ in range(2)] for _ in range(2)]
sumB = [[[0] * 10 for _ in range(2)] for _ in range(2)]

for limit_d in digits:
    new_unstarted = [0, 0]
    new_cnt = [[[0] * 10 for _ in range(2)] for _ in range(2)]
    new_sumB = [[[0] * 10 for _ in range(2)] for _ in range(2)]

    # 1. started == 0 からの遷移
    for tight in (0, 1):
        c = unstarted[tight]
        if c == 0:
            continue
        lim = limit_d if tight else 9
        for d in range(lim + 1):
            ntight = 1 if (tight and d == lim) else 0
            if d == 0:
                new_unstarted[ntight] = (new_unstarted[ntight] + c) % MOD
            else:
                new_cnt[ntight][0][d] = (new_cnt[ntight][0][d] + c) % MOD

    # 2. started == 1 からの遷移
    for tight in (0, 1):
        lim = limit_d if tight else 9
        for has_zero in (0, 1):
            for last in range(10):
                c = cnt[tight][has_zero][last]
                sb = sumB[tight][has_zero][last]
                if c == 0 and sb == 0:
                    continue
                for d in range(lim + 1):
                    ntight = 1 if (tight and d == lim) else 0
                    nhas_zero = 1 if (has_zero or d == 0) else 0
                    diff = abs(last - d)
                    new_cnt[ntight][nhas_zero][d] = (new_cnt[ntight][nhas_zero][d] + c) % MOD
                    new_sumB[ntight][nhas_zero][d] = (new_sumB[ntight][nhas_zero][d] + sb + c * diff) % MOD

    unstarted = new_unstarted
    cnt = new_cnt
    sumB = new_sumB

ans = 0
for tight in (0, 1):
    for has_zero in (0, 1):
        mult = 2 if has_zero else 1
        for last in range(10):
            ans = (ans + sumB[tight][has_zero][last] * mult) % MOD

print(ans)

