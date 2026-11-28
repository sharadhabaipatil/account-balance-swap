
import sys

if len(sys.argv) > 1:
    word = sys.argv[1]
else:
    word = input("Enter a word: ")

word = word.lower()

if word == word[::-1]:
    print(word, "is a palindrome")
else:
    print(word, "is not a palindrome")
