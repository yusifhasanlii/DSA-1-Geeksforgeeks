test_cases = [
    ([1, 5, 7, -1, 5], 6),
    ([1, 1, 1, 1], 2),
    ([10, 12, 10, 15, -1], 125)
]

for arr, target in test_cases:
    count = 0
    freq = {}
    for num in arr:
        complement = target - num
        if complement in freq:
            count += freq[complement]
        
        if num in freq:
            freq[num] += 1
        else:
            freq[num] = 1
    print(count)