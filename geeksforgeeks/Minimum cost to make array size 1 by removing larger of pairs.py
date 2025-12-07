arr = list(map(int,input().split()))
cem = 0
arr.sort()
for i in range(0,len(arr)-1):
    cem += arr[0]
print(cem)