# Q42: Count the frequency of a given element in a list.

items = input("Enter list elements separated by spaces: ").split()
target = input("Enter the element to count: ")

if not items:
    print("Error: The list is empty.")
elif target == "":
    print("Error: Target element cannot be empty.")
else:
    frequency = items.count(target)
    print(f"'{target}' appears {frequency} time(s) in the list.")

