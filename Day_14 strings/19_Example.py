# count vowels 

s = input("enter the string: ")
count = 0
for ch in s:
    if ch.lower() in 'aeious':
        count+=1
print('total vowels = ',count)
