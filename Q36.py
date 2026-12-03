# Q36: Reverse a list using the built-in list method.

raw_input = input("Enter list elements separated by spaces: ")
items = raw_input.split()

if not items:
    print("Error: The list is empty.")
else:
    print(f"Original list: {items}")
    items.reverse()
    print(f"Reversed list: {items}")

