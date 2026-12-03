# Q13: Check whether a given string starts and ends with a particular character.

text = input("Enter a string: ")
target = input("Enter a character to check: ")

if text == "":
    print("Error: The input string is empty.")
elif len(target) != 1:
    print("Error: Please enter exactly one character.")
else:
    starts = text.startswith(target)
    ends = text.endswith(target)

    print(f"Starts with '{target}': {starts}")
    print(f"Ends with '{target}': {ends}")

    if starts and ends:
        print(f"The string both starts and ends with '{target}'.")
    else:
        print(f"The string does not both start and end with '{target}'.")

