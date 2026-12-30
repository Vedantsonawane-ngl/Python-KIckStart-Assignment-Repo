text = input("String: ").lower()
print("Palindrome" if text == text[::-1] else "Not a palindrome")