# Q31: Insert an element at a specified position in a list.

raw_list = input("Enter list elements separated by spaces: ")
items = raw_list.split()
new_element = input("Enter the element to insert: ")
pos_input = input("Enter the index position to insert at: ")

if new_element == "":
    print("Error: Element to insert cannot be empty.")
else:
    try:
        position = int(pos_input)

        if position < 0 or position > len(items):
            print(f"Error: Index out of range. Valid range is 0 to {len(items)}.")
        else:
            items.insert(position, new_element)
            print(f"Updated list: {items}")
    except ValueError:
        print("Error: Position must be a valid integer.")

