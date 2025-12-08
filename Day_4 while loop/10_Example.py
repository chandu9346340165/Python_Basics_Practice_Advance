# reverse a number

num = 123
rev = 0

while num>0:
    digit = num%10
    rev = rev * 10 + digit
    num //=10
print("123 reverse is: ",rev)