# method overriding
class animal:
    def sound(self):
        print("Animal makes sounds")
class dog(animal):
    def sound(self):
        print("Dog barks")

class cat(animal):
    def sound(self):
        print("cat sounds meows")

animals = [dog(), cat()]

for animal in animals:
    animal.sound()