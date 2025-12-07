arr = list(map(int, input().split()))
k = int(input("k-ni daxil edin-"))
a = max(arr)
cem = 0
for i in range(len(arr)):
    if (a - arr[i]) % k  != 0:
        print(-1)
        break
else:
    for i in range(len(arr)):
        cem+= (a - arr[i]) // k
    print(cem)