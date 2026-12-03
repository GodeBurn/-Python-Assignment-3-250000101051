# Q32: Append five elements to an existing list.

items = ["apple", "banana", "cherry"]
print("Initial list:", items)

raw_input = input("Enter 5 elements separated by spaces to append: ")
new_elements = raw_input.split()

if len(new_elements) != 5:
    print(f"Error: Expected 5 elements, but got {len(new_elements)}.")
else:
    for element in new_elements:
        items.append(element)

    print("Updated list:", items)

