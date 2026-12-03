# Q01: Accept a string and display its length.

text = input("Enter a string: ")

if text == "":
    print("You entered an empty string. Length: 0")
else:
    length = len(text)
    print(f"Length of the string: {length}")

