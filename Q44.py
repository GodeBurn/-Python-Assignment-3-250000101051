# Q44: Copy one list into another and demonstrate the difference between copy() and direct assignment.

original = [1, 2, 3]

assigned_list = original

copied_list = original.copy()

assigned_list.append(4)
print("After assigned_list.append(4):")
print("original:     ", original)
print("assigned_list:", assigned_list)
print("copied_list:  ", copied_list)

copied_list.append(99)
print("\nAfter copied_list.append(99):")
print("original:     ", original)
print("copied_list:  ", copied_list)

