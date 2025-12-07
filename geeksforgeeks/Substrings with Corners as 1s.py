s = input("Enter a binary string: ")

count_ones = 0
for char in s:
    if char == '1':
        count_ones += 1

result = count_ones * (count_ones - 1) // 2

print(result)