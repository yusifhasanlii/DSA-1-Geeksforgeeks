arr = list(map(int, input().split()))
n = len(arr)
total_sum = 0

for i in range(n):
    total_sum += arr[i] * (i + 1) * (n - i)

print(total_sum)