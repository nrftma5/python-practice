# Counts how many vowels are in a word, ignoring capitals



word = input("Enter a word: ")
vowels = ["a", "e", "i", "o", "u"]
count = 0

for letter in word:
   for x in range (0, len(vowels)):
        if letter.lower() == vowels[x]:
                count += 1
print (count)
print (word[::-1])



