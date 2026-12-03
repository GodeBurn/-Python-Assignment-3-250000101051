# Q47: Count the occurrences of a given element in a tuple using count().

raw_input = input("Enter tuple elements separated by spaces: ")
items_tuple = tuple(raw_input.split())

if not items_tuple:
    print("Error: The tuple is empty.")
else:
    target = input("Enter the element to count: ")
    if target == "":
        print("Error: Target element cannot be empty.")
    else:
        occurrences = items_tuple.count(target)
        print(f"Tuple: {items_tuple}")
        print(f"'{target}' occurs {occurrences} time(s) in the tuple.")

