# counting arguments

def count(*items):
    count = 0
    for i in items:
        count += 1
    return count
print(count("apple", "banana", "grapes"))
