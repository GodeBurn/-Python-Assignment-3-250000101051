# Q18: Find the longest word in a given sentence using string operations.

sentence = input("Enter a sentence: ")

if sentence.strip() == "":
    print("Error: Please enter a non-empty sentence.")
else:
    words = sentence.split()
    longest_word = words[0]

    for word in words:
        if len(word) > len(longest_word):
            longest_word = word

    print(f"Longest word: {longest_word}")
    print(f"Length: {len(longest_word)}")

