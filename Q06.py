# Q06: Count uppercase and lowercase characters in a string.

text = input("Enter a string: ")

if text == "":
    print("Input string is empty.")
else:
    upper_count = 0
    lower_count = 0

    for char in text:
        if char.isupper():
            upper_count += 1
        elif char.islower():
            lower_count += 1

    print(f"Uppercase characters: {upper_count}")
    print(f"Lowercase characters: {lower_count}")

