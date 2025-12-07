stack = list(map(int, input().split()))
temp_stack = []

while stack:
    temp = stack.pop()
    temp_stack.insert(0, temp)

print(temp_stack)
