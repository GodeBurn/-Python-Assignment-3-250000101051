# Q34: Delete an element from a specified index using pop().

raw_list = input("Enter list elements separated by spaces: ")
items = raw_list.split()

if not items:
    print("Error: The list is empty.")
else:
    index_input = input("Enter the index of the element to delete: ")

    try:
        index = int(index_input)
        original_length = len(items)
        removed_item = items.pop(index)
        print(f"Removed element: {removed_item}")
        print(f"Updated list: {items}")
    except ValueError:
        print("Error: Index must be a valid integer.")
    except IndexError:
        print(f"Error: Index out of range. Valid range is -{original_length} to {original_length - 1}.")

