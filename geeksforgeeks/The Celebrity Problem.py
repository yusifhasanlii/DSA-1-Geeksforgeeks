mat = []
n = int(input())
for _ in range(n):
    mat.append(list(map(int, input().split())))

a = 0
b = n - 1

while a < b:
    if mat[a][b] == 1:
        a += 1
    else:
        b -= 1

cand = a

for i in range(n):
    if i != cand:
        if mat[cand][i] == 1 or mat[i][cand] == 0:
            print(-1)
            break
else:
    print(cand)
