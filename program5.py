# Given list of strings
words = ['abc', 'whale', 'abba', '1221', 'madam', 'cat']

count = 0

for word in words:
    if len(word) >= 2 and word[0] == word[-1]:
        count += 1

print("Number of strings:", count)
