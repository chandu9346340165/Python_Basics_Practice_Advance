# count digit in a number

i = 123454
count = 0

while i>0:
    i//=10
    count+=1
print("the digits count: ",count)

