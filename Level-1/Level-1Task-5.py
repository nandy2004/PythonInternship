def is_palindrome(text):
    text = text.lower().replace(" ", "")  # ignore case and spaces
    return text == text[::-1]

# Example usage
word = input("Enter a word to check palindrome: ")
if is_palindrome(word):
    print("✅ It's a Palindrome!")
else:
    print("❌ Not a Palindrome.")
