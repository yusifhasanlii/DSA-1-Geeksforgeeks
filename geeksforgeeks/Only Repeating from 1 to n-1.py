arr = list(map(int, input().split()))
n = len(arr)
print(sum(arr) - (n * (n - 1) // 2))