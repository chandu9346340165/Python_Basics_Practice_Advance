# use module inside function

def area_circle(r):
    import math
    return math.pi*r*r

print(area_circle(3))