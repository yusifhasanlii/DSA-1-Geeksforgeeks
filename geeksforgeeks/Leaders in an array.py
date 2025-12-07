arr = list(map(int,input().split()))
a = []

for i in range(len(arr)):
    b=0
    for j in range(i+1,len(arr)):
        if arr[i] > arr[j]:
            b += 1
    if b == int(len(arr))- i - 1:
        a.append(arr[i])
            
print(" ".join(map(str,a)))