# Q04: Reverse a string without using built-in reverse functions.

text = input("Enter a string: ")

if text == "":
    print("Input string is empty. Nothing to reverse.")
else:
    reversed_text = ""

    for char in text:
        reversed_text = char + reversed_text

    print(f"Reversed string: {reversed_text}")

