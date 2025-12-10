# string related functions

def count_vowels(s):
    count = 0
    for ch in s:
        if ch in "aeious":
            count+=1
    print("total count is : ",count)

count_vowels("hello")
