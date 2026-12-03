# Q28: Find the largest and smallest elements in a list.

raw_input = input("Enter numbers separated by spaces: ")
parts = raw_input.split()

if not parts:
    print("Error: The list is empty.")
else:
    try:
        numbers = [float(item) for item in parts]
        largest = numbers[0]
        smallest = numbers[0]

        for num in numbers[1:]:
            if num > largest:
                largest = num
            if num < smallest:
                smallest = num

        print(f"Largest element: {int(largest) if largest.is_integer() else largest}")
        print(f"Smallest element: {int(smallest) if smallest.is_integer() else smallest}")
    except ValueError:
        print("Error: Please enter valid numbers only.")

