# Q39: Merge two lists into a single list.

list1 = input("Enter elements of first list separated by spaces: ").split()
list2 = input("Enter elements of second list separated by spaces: ").split()

if not list1 and not list2:
    print("Error: Both lists are empty.")
else:
    merged_list = list1 + list2
    print(f"First list:  {list1}")
    print(f"Second list: {list2}")
    print(f"Merged list: {merged_list}")

