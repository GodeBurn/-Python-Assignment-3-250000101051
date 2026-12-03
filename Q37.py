# Q37: Find the second-largest element in a list.

raw_input = input("Enter numbers separated by spaces: ")
parts = raw_input.split()

if not parts:
    print("Error: The list is empty.")
else:
    try:
        numbers = [
            int(float(item)) if float(item).is_integer() else float(item)
            for item in parts
        ]
        unique_numbers = sorted(set(numbers), reverse=True)

        if len(unique_numbers) < 2:
            print("Error: Need at least two distinct numbers to find the second-largest.")
        else:
            print(f"Second-largest element: {unique_numbers[1]}")
    except ValueError:
        print("Error: Please enter valid numbers only.")

