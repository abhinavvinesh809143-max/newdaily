text = input("Enter a word or number: ").strip()
cleaned = text.lower()

if cleaned == cleaned[::-1]:
    print("Palindrome")
else:
    print("Not a palindrome")
