# Q26: Create a list of 10 numbers and display all its elements.

raw_input = input("Enter 10 numbers separated by spaces: ")
parts = raw_input.split()

if len(parts) != 10:
    print(f"Error: Expected 10 numbers, but got {len(parts)}.")
else:
    try:
        numbers = []
        for item in parts:
            num = float(item)
            numbers.append(int(num) if num.is_integer() else num)

        print("List of 10 numbers:", numbers)
        print("Elements one by one:")
        for index, value in enumerate(numbers, start=1):
            print(f"Element {index}: {value}")
    except ValueError:
        print("Error: All inputs must be valid numbers.")

