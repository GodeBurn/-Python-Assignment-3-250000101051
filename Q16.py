# Q16: Split a sentence into individual words using the split() method.

sentence = input("Enter a sentence: ")

if sentence.strip() == "":
    print("Error: No words found in the input.")
else:
    words = sentence.split()
    print(f"List of words: {words}")
    print(f"Total words: {len(words)}")

