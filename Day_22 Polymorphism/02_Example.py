# some times you want to keep the parent behaviour too
class animal:
    def sound(self):
        print("animal makes sounds")

class dog(animal):
    def sound(self):
        super().sound()
        print("dog barks")

dog().sound()