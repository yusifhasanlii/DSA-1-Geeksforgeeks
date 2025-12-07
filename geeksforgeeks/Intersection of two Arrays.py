test_cases = [
    ([1, 2, 1, 3, 1], [3, 1, 3, 4, 1]),
    ([1, 1, 1], [1, 1, 1, 1, 1]),
    ([1, 2, 3], [4, 5, 6])
]

for a, b in test_cases:
    result = list(set(a) & set(b))
    print(result)