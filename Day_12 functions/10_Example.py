# pallindrome

def is_pallindrome(s):
    return s == s[::-1]

print(is_pallindrome(input("enter the text: ")))