test_cases = [
    ([12, 34, 11, 9, 3], [2, 1, 3, 5]),
    ([12, 34, 11, 9, 3], [7, 2, 1, 5])
]

for a, b in test_cases:
    set_a = set(a)
    is_disjoint = True
    for x in b:
        if x in set_a:
            is_disjoint = False
            break
    print(is_disjoint)