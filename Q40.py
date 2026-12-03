# Q40: Find common elements between two lists.

list1 = input("Enter elements of first list separated by spaces: ").split()
list2 = input("Enter elements of second list separated by spaces: ").split()

if not list1 or not list2:
    print("Error: Each list must contain at least one element.")
else:
    common = []

    for item in list1:
        if item in list2 and item not in common:
            common.append(item)

    if common:
        print(f"Common elements: {common}")
    else:
        print("No common elements found.")

