arr = list(map(int, input().split()))
a = []
n = len(arr)
for i in range(n):
    for j in range(i,n):
        a.append(arr[i:j+1])

print(a)