# count even numbers in list

def count_even(lst):
    return sum(1 for x in lst if x%2==0)

print("total count", count_even([1,2,4,8,5,9,10,12,13]))