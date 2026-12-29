#pgm to print even positional characters from a string

s = input("Enter a string: ")
for i in range(len(s)):
    if i % 2 == 0:
        print(s[i], end=" ")