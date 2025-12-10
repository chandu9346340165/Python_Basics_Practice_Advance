marks = (44,60,40,70,90,88)

total = sum(marks)
avg = total /len(marks)
highest = max(marks)
least = min(marks)
above_60 = sum(1 for x in marks if x>60 )

print("total: ",total)
print("avg: ",avg)
print("highest",highest)
print("least: ",least)
print("above 60",above_60)