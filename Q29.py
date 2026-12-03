# Q29: Calculate the sum and average of all elements in a list.

raw_input = input("Enter numbers separated by spaces: ")
parts = raw_input.split()

if not parts:
    print("Error: The list is empty.")
else:
    try:
        numbers = [float(item) for item in parts]
        total = sum(numbers)
        average = total / len(numbers)

        print(f"Sum: {int(total) if total.is_integer() else total}")
        print(f"Average: {average:.2f}")
    except ValueError:
        print("Error: Please enter valid numbers only.")

