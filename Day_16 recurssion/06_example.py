def sum_digit(n):
    if n == 0:
        return 0
    return n % 10 + sum_digit(n//10)
s = sum_digit(12364)
print(s)