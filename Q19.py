# Q19: Count the frequency of each character in a string.

text = input("Enter a string: ")

if text == "":
    print("Error: Input string is empty.")
else:
    frequency = {}

    for char in text:
        if char in frequency:
            frequency[char] += 1
        else:
            frequency[char] = 1

    print("Character frequencies:")
    for char, count in frequency.items():
        print(f"'{char}': {count}")

