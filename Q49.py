# Q49: Demonstrate tuple immutability and create a modified tuple using concatenation.

numbers = (10, 20, 30, 40)
print("Original tuple:", numbers)

try:
    numbers[1] = 25
except TypeError as error:
    print(f"Cannot modify tuple directly ({error}).")

modified_numbers = numbers[:1] + (25,) + numbers[2:]
print("Modified tuple via concatenation:", modified_numbers)

