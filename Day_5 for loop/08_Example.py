# count vowels in a string

name = "chaitanya engineering college"
count = 0 

for ch in name:
    if ch in "ieous":
        count+=1
print(count)