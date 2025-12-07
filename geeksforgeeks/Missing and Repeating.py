arr = list(map(int, input().split()))
n = len(arr)

s = sum(arr)
ss = sum(x * x for x in arr)

exp_s = n * (n + 1) // 2
exp_ss = n * (n + 1) * (2 * n + 1) // 6

diff = s - exp_s
sum_diff = (ss - exp_ss) // diff

duplicate = (diff + sum_diff) // 2
missing = sum_diff - duplicate

print([duplicate, missing])