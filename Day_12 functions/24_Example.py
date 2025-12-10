#pass word strngth check

def strong(pas):
    return(len(pas))>=8 and any(ch.isdigit() for ch in pas) and any(ch.upper() for ch in pas)

print(strong("Chandu1234"))
print(strong("Chandu"))

