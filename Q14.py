# Q14: Remove leading and trailing spaces from a string.

text = input("Enter a string with extra spaces: ")

if text == "":
    print("Input string is empty.")
else:
    cleaned = text.strip()
    print(f"Original: '{text}'")
    print(f"Trimmed: '{cleaned}'")

