# Q48: Demonstrate tuple concatenation, repetition and slicing.

tuple1 = (1, 2, 3)
tuple2 = (4, 5, 6)

combined = tuple1 + tuple2
print("tuple1:", tuple1)
print("tuple2:", tuple2)
print("Concatenated (tuple1 + tuple2):", combined)

repeated = tuple1 * 3
print("Repeated (tuple1 * 3):       ", repeated)

print("Slice combined[1:5]:         ", combined[1:5])
print("Slice combined[::-1]:        ", combined[::-1])

