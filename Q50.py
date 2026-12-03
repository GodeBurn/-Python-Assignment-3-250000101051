# Q50: Create two sets and perform union, intersection, difference and symmetric difference operations.

raw_set1 = input("Enter elements of first set separated by spaces: ").split()
raw_set2 = input("Enter elements of second set separated by spaces: ").split()

if not raw_set1 or not raw_set2:
    print("Error: Both sets must contain at least one element.")
else:
    set1 = set(raw_set1)
    set2 = set(raw_set2)

    print("Set 1:", sorted(set1))
    print("Set 2:", sorted(set2))

    print("Union (set1 | set2):               ", sorted(set1 | set2))
    print("Intersection (set1 & set2):        ", sorted(set1 & set2))
    print("Difference (set1 - set2):          ", sorted(set1 - set2))
    print("Symmetric Difference (set1 ^ set2):", sorted(set1 ^ set2))

