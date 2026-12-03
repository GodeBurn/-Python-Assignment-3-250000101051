# Q02: Count the number of vowels in a given string.

text = input("Enter a string: ")

if text == "":
    print("Input string is empty. Number of vowels: 0")
else:
    vowels = "aeiouAEIOU"
    vowel_count = 0

    for char in text:
        if char in vowels:
            vowel_count += 1

    print(f"Number of vowels: {vowel_count}")

