def isPalindrome(valStr):

    return valStr == valStr[::-1]

def toBinaryIfNumber(value):

    if value.isdigit():
        return bin(int(value))[2:]
    return None


user_input = input("Enter a value: ")

print("Input is a palindrome:", isPalindrome(user_input))


binary_value = toBinaryIfNumber(user_input)
if binary_value:
    print("Binary equivalent:", binary_value)
    print("Binary is a palindrome:", isPalindrome(binary_value))
else:
    print("(No binary conversion since input is text)")
