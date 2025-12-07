s = input("Enter a string: ")

is_binary = True
for char in s:
    if char != '0' and char != '1':
        is_binary = False
        break

if is_binary:
    print("true")
else:
    print("false")