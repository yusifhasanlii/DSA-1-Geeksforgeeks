arr = list(map(int, input().split()))
s,p=0,0
for i in range(len(arr)):
    if arr[i] == 0:
        a = arr[i]
        del(arr[i])
        arr.append(a)
        s +=1
    else:
        p +=1
if s == len(arr):
    print("siyahi deyismedi siyahida ancag 0 lar var - ", arr)
elif p == len(arr):
    print("siyahi deyismedi siyahida 0 yoxdu",arr)
else:
    print(arr)