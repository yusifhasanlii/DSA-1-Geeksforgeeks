s = input("Enter a sentence: ")
words = s.split()

if len(words) > 0:
    result = words[0]
    for i in range(1, len(words)):
        result += words[i].title()
    print(result)
else:
    print("")