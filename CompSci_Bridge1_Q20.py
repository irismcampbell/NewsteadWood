word = input("enter a word")

ReverseWord = []
for i in range(0, len(word)):
    ReverseWord.insert(0, word[i])

NewWord = "".join(ReverseWord)

if word == NewWord:
    print("The word you have entered is a palindrome")
else:
    print("Your word is not a palindrome")


