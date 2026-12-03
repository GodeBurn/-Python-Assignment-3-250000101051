# Q30: Count the number of even and odd elements in a list.

raw_input = input("Enter integers separated by spaces: ")
parts = raw_input.split()

if not parts:
    print("Error: The list is empty.")
else:
    try:
        numbers = [int(item) for item in parts]
        even_count = 0
        odd_count = 0

        for num in numbers:
            if num % 2 == 0:
                even_count += 1
            else:
                odd_count += 1

        print(f"Even numbers count: {even_count}")
        print(f"Odd numbers count: {odd_count}")
    except ValueError:
        print("Error: Please enter valid integers only.")

