test_cases = [
    [2, 2, 3, 3, 7, 5],
    [1, 2, 3, 4, 5]
]

for arr in test_cases:
    result = []
    seen = set()
    for x in arr:
        if x not in seen:
            result.append(x)
            seen.add(x)
    print(result)