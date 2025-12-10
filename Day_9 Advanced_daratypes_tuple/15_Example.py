#sum and averge

t = eval(input("enter the numbers: "))
L = len(t)
sum = 0
for i in t:
    sum = sum+i
print("sum",sum)
print("average: ",sum/L)
