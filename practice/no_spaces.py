# Removes all the spaces from some text without using .replace()



def no_spaces(text):
    newText = ""

    for letter in text:
        if letter != " ":
            newText += letter
    return newText

text = input("Enter text: ")
print(no_spaces(text))
