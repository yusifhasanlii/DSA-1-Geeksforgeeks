k = int(input())
arr = list(map(int, input().split()))

seen = {}
result = 'No'

for i, num in enumerate(arr):
    if num in seen and i - seen[num] <= k:
        result = 'Yes'
        break
    seen[num] = i

print(result)