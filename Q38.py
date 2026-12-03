# Q38: Remove duplicate elements from a list.

raw_input = input("Enter list elements separated by spaces: ")
items = raw_input.split()

if not items:
    print("Error: The list is empty.")
else:
    unique_items = []

    for item in items:
        if item not in unique_items:
            unique_items.append(item)

    print(f"Original list: {items}")
    print(f"List without duplicates: {unique_items}")

