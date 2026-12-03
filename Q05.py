# Q05: Check whether a given string is a palindrome.

text = input("Enter a string: ")

if text.strip() == "":
    print("Error: Please enter a non-empty string.")
else:
    normalized = text.lower()
    reversed_text = ""

    for char in normalized:
        reversed_text = char + reversed_text

    if normalized == reversed_text:
        print(f"'{text}' is a palindrome.")
    else:
        print(f"'{text}' is not a palindrome.")

