# Q11: Count the occurrences of a particular character in a string.

text = input("Enter a string: ")
target = input("Enter a character to count: ")

if text == "":
    print("Error: The input string is empty.")
elif len(target) != 1:
    print("Error: Please enter exactly one character.")
else:
    count = text.count(target)
    print(f"'{target}' occurs {count} time(s) in the string.")

