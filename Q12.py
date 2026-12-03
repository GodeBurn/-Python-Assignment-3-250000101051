# Q12: Find the first and last occurrence of a character using string methods.

text = input("Enter a string: ")
target = input("Enter a character to find: ")

if text == "":
    print("Error: The input string is empty.")
elif len(target) != 1:
    print("Error: Please enter exactly one character.")
else:
    first_index = text.find(target)
    last_index = text.rfind(target)

    if first_index == -1:
        print(f"Character '{target}' was not found in the string.")
    else:
        print(f"First occurrence index: {first_index}")
        print(f"Last occurrence index: {last_index}")

