arr = list(map(int,input().split()))
a = []
for i in range(0,len(arr),2):
    
    a.append(arr[i])
print(" ".join(map(str,a)))