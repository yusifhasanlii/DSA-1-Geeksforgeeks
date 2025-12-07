arr = list(map(int, input().split()))
d = int(input("d-ni daxil edin-"))
d = d % len(arr)
a = arr[-d:] + arr[:-d]
print(a)