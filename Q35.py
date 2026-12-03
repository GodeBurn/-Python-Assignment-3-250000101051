# Q35: Sort a list in ascending and descending order.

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

        ascending = sorted(numbers)
        descending = sorted(numbers, reverse=True)

        print(f"Original list: {numbers}")
        print(f"Ascending order: {ascending}")
        print(f"Descending order: {descending}")
    except ValueError:
        print("Error: Please enter valid numbers only.")

