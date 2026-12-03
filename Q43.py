# Q43: Find the index of a specified element in a list.

items = input("Enter list elements separated by spaces: ").split()

if not items:
    print("Error: The list is empty.")
else:
    target = input("Enter the element to find: ")

    try:
        position = items.index(target)
        print(f"Element '{target}' found at index {position}.")
    except ValueError:
        print(f"Error: Element '{target}' was not found in the list.")

