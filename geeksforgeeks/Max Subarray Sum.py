arr = list(map(int, input().replace('[', '').replace(']', '').replace(',', ' ').split()))

res = arr[0]
cur = arr[0]

for x in arr[1:]:
    cur = max(x, cur + x)
    res = max(res, cur)

print(res)