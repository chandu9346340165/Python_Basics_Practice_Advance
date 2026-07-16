def count_digit(n):
    if n == 0:
        return 0
    return 1 + count_digit(n//10)
c = count_digit(14261410)
print(c)