s1 = input("Enter s1: ")
s2 = input("Enter s2: ")

i, j = 0, 0
n, m = len(s1), len(s2)

while i < n and j < m:
    if s1[i] == s2[j]:
        i += 1
    j += 1

if i == n:
    print("true")
else:
    print("false")