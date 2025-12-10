# lambda with filter(even numbers)

num = [1,5,2,3,4,4,5]
even = list(filter(lambda x : x%2==0,num))
print(even)