# Q45: Demonstrate the use of append(), extend() and insert() methods.

fruits = ["apple", "banana"]
print("Initial list:          ", fruits)

fruits.append("cherry")
print("After append('cherry'):", fruits)

fruits.extend(["date", "elderberry"])
print("After extend([...]):   ", fruits)

fruits.insert(1, "apricot")
print("After insert(1, ...):  ", fruits)

