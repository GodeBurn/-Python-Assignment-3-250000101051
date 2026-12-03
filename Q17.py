# Q17: Join a list of words into a single string using the join() method.

raw_words = input("Enter words separated by commas: ")

if raw_words.strip() == "":
    print("Error: No words were entered.")
else:
    words_list = [word.strip() for word in raw_words.split(",") if word.strip()]

    if not words_list:
        print("Error: No valid words were entered.")
    else:
        sentence = " ".join(words_list)
        print(f"Words list: {words_list}")
        print(f"Joined string: {sentence}")

