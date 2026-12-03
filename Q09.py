# Q09: Remove all spaces from a given string.

text = input("Enter a string: ")

if text == "":
    print("Input string is empty.")
else:
    result = text.replace(" ", "")
    print(f"String without spaces: {result}")

