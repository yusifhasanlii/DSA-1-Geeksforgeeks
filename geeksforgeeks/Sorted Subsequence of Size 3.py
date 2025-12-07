arr = list(map(int, input().replace(',', ' ').replace('{', ' ').replace('}', ' ').split()))

min_val = float('inf')
mid = float('inf')
low = float('inf')
found = False

for x in arr:
    if x <= min_val:
        min_val = x
    elif x <= mid:
        mid = x
        low = min_val
    else:
        print(f"{low}, {mid}, {x}")
        found = True
        break

if not found:
    print("No such triplet exists.")