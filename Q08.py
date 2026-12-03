# Q08: Replace all spaces in a string with hyphens.

text = input("Enter a string: ")

if text == "":
    print("Input string is empty.")
else:
    result = text.replace(" ", "-")
    print(f"Modified string: {result}")

