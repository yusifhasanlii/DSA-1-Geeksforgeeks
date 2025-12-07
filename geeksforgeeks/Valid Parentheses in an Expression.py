s = input()
stack = []
pairs = {')':'(', '}':'{', ']':'['}
balanced = True

for c in s:
    if c in '({[':
        stack.append(c)
    elif c in ')}]':
        if not stack or stack[-1] != pairs[c]:
            balanced = False
            break
        stack.pop()

if stack:
    balanced = False

print(str(balanced).lower())
