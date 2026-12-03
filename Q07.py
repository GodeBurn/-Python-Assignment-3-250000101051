# Q07: Count the number of digits, alphabets and special characters in a string.

text = input("Enter a string: ")

if text == "":
    print("Input string is empty.")
else:
    digit_count = 0
    alpha_count = 0
    special_count = 0

    for char in text:
        if char.isalpha():
            alpha_count += 1
        elif char.isdigit():
            digit_count += 1
        else:
            special_count += 1

    print(f"Alphabets: {alpha_count}")
    print(f"Digits: {digit_count}")
    print(f"Special characters: {special_count}")

