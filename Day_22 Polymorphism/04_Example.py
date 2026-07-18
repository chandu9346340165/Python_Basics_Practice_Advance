# duck typing 

class dog:
    def speak(self):
        print("dog speaks woof")

class cat:
    def speak(self):
        print("cat speaks meow")

def make_sound(animal):
        animal.speak()

d = dog()
c = cat()

make_sound(d)
make_sound(c)