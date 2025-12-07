test_cases = [
    ([1, 1, 2, 2, 2, 4], [2, 2, 4, 4]),
    ([3, 5, 10, 10, 10, 15, 15, 20], [5, 10, 10, 15, 30])
]

for a, b in test_cases:
    result = []
    i, j = 0, 0
    n, m = len(a), len(b)

    while i < n and j < m:
        while i + 1 < n and a[i] == a[i + 1]:
            i += 1
        while j + 1 < m and b[j] == b[j + 1]:
            j += 1
        
        if a[i] < b[j]:
            result.append(a[i])
            i += 1
        elif b[j] < a[i]:
            result.append(b[j])
            j += 1
        else:
            result.append(a[i])
            i += 1
            j += 1
            
    while i < n:
        while i + 1 < n and a[i] == a[i + 1]:
            i += 1
        result.append(a[i])
        i += 1
        
    while j < m:
        while j + 1 < m and b[j] == b[j + 1]:
            j += 1
        result.append(b[j])
        j += 1
        
    print(result)