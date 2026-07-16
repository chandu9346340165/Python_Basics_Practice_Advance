# multilevel inheritance

class animal:
    def eat(self):
        print("animal is eating")

class dog(animal):
    def bark(self):
        print("dog is barking")

class puppy(dog):
    def sweep(self):
        print("puppy is sweeping")

p = puppy()
p.eat()
p.bark()
p.sweep()