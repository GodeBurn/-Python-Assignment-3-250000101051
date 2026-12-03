# Q27: Access the first, last and middle elements of a list.

raw_input = input("Enter list elements separated by spaces: ")
items = raw_input.split()

if not items:
    print("Error: The list is empty.")
else:
    first_element = items[0]
    last_element = items[-1]
    middle_index = len(items) // 2

    print(f"List: {items}")
    print(f"First element: {first_element}")
    print(f"Last element: {last_element}")

    if len(items) % 2 == 1:
        print(f"Middle element: {items[middle_index]}")
    else:
        print(
            f"Middle elements (even length): "
            f"{items[middle_index - 1]} and {items[middle_index]}"
        )

