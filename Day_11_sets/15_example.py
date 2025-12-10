w = input("enter the words to search vowels: ")
s = set(w)
v = {'a','e','o','u','s'}
d = s.intersection(v)
print("the different vowels present in ",w,"are",d)