# Short exercises: counting names, longest name, reversing a word, palindromes



# 1. Count how many names in the list start with the letter A, then print the total.

names = ["noor", "hi", "bye", "Aisha"]
count = 0

for name in names:
   if name[0] == "A":
      count += 1
print(count)


# 2. Find the longest name in the list and print it.

longest = ""
names = ["noor", "hi", "bye", "Aisha"]

for name in names:
   if len(name) > len(longest) :
      longest = name
print(longest)

# 3. Ask the user for a word, and print it backwards.

word = input("Enter word: ")
reverse = ""

for x in range (0, len(word)):
   reverse = word[x] + reverse

print(word[::-1]) #It means "the whole word, going backwards one step at a time".

# 4. Ask for a word, and say whether it's a Palindrome:

word = input("Enter word: ")
reverse = ""

for x in range (0, len(word)):
   reverse = word[x] + reverse
if reverse.lower() == word.lower():
   print("This word is a palindrome")
else:
   print(f"{word} is not a palindrome")

#4.1 
def is_palindrome(word):
 
 reverse = ""
 palindrome = False

 for x in range (0, len(word)):
   reverse = word[x] + reverse
 if reverse.lower() == word.lower():
   palindrome = True

 return palindrome

#4.2 Go through this list and print only the palindromes, then print how many there were.
words = ["level", "python", "Hannah", "noon", "code"]
count = 0

for word in words:
   if is_palindrome(word):
      count += 1
      print (word)
print(count)
