long = input()

short = ''.join(word[0] for word in long.split('-'))
print(short)
