def custom_sort(word):
    return (len(word), word)

n = int(input())
words = set()
for _ in range(n):
    word = input().strip()
    words.add(word)

sorted_words = sorted(words, key=custom_sort)

for word in sorted_words:
    print(word)
