string = input("Enter a string: ")

if string.lower() == string.lower()[::-1]:
    print("It is a palindrome")
else:
    print("It is not a palindrome")
