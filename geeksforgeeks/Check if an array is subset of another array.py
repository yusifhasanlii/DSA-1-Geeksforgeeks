test_cases = [
    ([11, 1, 13, 21, 3, 7], [11, 3, 7, 1]),
    ([1, 2, 3, 4, 5, 6], [1, 2, 4]),
    ([10, 5, 2, 23, 19], [19, 5, 3])
]

for a, b in test_cases:
    elements_of_a = set(a)
    is_subset = True
    for x in b:
        if x not in elements_of_a:
            is_subset = False
            break
    print(is_subset)