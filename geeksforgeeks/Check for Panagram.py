s = input("Enter a string: ")
alphabet = "abcdefghijklmnopqrstuvwxyz"
s_lower = s.lower()
is_pangram = True

for char in alphabet:
    if char not in s_lower:
        is_pangram = False
        break

if is_pangram:
    print("true")
else:
    print("false")