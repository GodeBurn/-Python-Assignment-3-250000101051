# Q24: Demonstrate string concatenation and repetition.

first = input("Enter the first string: ")
second = input("Enter the second string: ")
repeat_input = input("Enter a non-negative integer for repetition: ")

if first == "" and second == "":
    print("Error: Both strings cannot be empty.")
else:
    try:
        repeat_count = int(repeat_input)
        if repeat_count < 0:
            print("Error: Repetition count cannot be negative.")
        else:
            concatenated = first + " " + second
            repeated = first * repeat_count

            print(f"Concatenated string: {concatenated}")
            print(f"First string repeated {repeat_count} time(s): {repeated}")
    except ValueError:
        print("Error: Please enter a valid integer for repetition.")

