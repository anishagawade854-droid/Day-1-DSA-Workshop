ch = ord(input("Enter any character: "))  # convert to ASCII value

# ord function converts character to ASCII code

if ch >= 65 and ch <= 90:   # A-Z
    print("Your entered character is in uppercase")

elif ch >= 97 and ch <= 122:   # a-z
    print("Your entered character is in lowercase")

elif ch >= 48 and ch <= 57:   # 0-9
    print("Your entered character is a digit")

else:
    print("Your entered character is a special symbol")