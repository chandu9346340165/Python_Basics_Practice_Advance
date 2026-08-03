# using **kwargs , formatted studetn profile

def student_profile(**details):

    for key, value in details.items():
        print(key, ":", value)    

student_profile(Name = "chandu", Father_name = "subash", Mother_name = "savitri", City = "srikakulam", study = "Dgree", Goal = "Software developer")