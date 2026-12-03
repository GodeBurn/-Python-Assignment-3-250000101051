# Q15: Replace a particular word in a sentence using string methods.

sentence = input("Enter a sentence: ")
old_word = input("Enter the word to replace: ")
new_word = input("Enter the new word: ")

if sentence.strip() == "":
    print("Error: The sentence is empty.")
elif old_word == "":
    print("Error: The word to replace cannot be empty.")
elif old_word not in sentence:
    print(f"Word '{old_word}' was not found in the sentence.")
else:
    updated_sentence = sentence.replace(old_word, new_word)
    print(f"Updated sentence: {updated_sentence}")

