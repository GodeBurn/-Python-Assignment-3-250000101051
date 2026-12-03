# Q03: Count vowels and consonants separately in a string.

text = input("Enter a string: ")

if text.strip() == "":
    print("Input string is empty.")
else:
    vowels = "aeiouAEIOU"
    vowel_count = 0
    consonant_count = 0

    for char in text:
        if char.isalpha():
            if char in vowels:
                vowel_count += 1
            else:
                consonant_count += 1

    print(f"Vowels: {vowel_count}")
    print(f"Consonants: {consonant_count}")

