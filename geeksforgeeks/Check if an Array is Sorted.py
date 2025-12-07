arr = list(map(int, input().split()))
a = sorted(arr)
b = arr
if a == b:
    print("true")
else:
    print("false")