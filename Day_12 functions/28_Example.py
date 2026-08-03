# *args we can loop any number of positional arguments by using * args
def show(*numbers):

    for num in numbers:
        print(num)

show(12, 2, 45, 85 96)