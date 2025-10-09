def word_count(filename):
    try:
        with open(filename, "r") as file:
            text = file.read().lower()   # read file & convert to lowercase

        # Remove punctuation
        for ch in ",.!?;:'\"()-":
            text = text.replace(ch, " ")

        words = text.split()   # split into words

        word_dict = {}
        for word in words:
            word_dict[word] = word_dict.get(word, 0) + 1

        # Sort alphabetically
        for word in sorted(word_dict):
            print(f"{word}: {word_dict[word]}")

    except FileNotFoundError:
        print("File not found. Please check the filename and try again.")


# Example usage
filename = input("Enter the filename (with extension): ")
word_count(filename)
