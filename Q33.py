# Q33: Delete an element from a list using the remove() method.

raw_list = input("Enter list elements separated by spaces: ")
items = raw_list.split()

if not items:
    print("Error: The list is empty.")
else:
    target = input("Enter the element to remove: ")

    try:
        items.remove(target)
        print(f"Element '{target}' removed.")
        print(f"Updated list: {items}")
    except ValueError:
        print(f"Error: '{target}' was not found in the list.")

