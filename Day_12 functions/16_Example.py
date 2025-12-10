# function calling function

def square(n):
    return n*n

def square_sum(a,b):
    return square(a)+square(b)

print(square_sum(2,3))