# hierarchical inheritance

class animal:
    def sound(self):
        print("Animal makes sound")

class dog(animal):
    def bark(self):
        print("Dog is barking")

class cat(animal):
    def meow(self):
        print("cat is meowing")

d = dog()
c = cat()

d.sound()
d.bark()

c.sound()
c.meow()