class movie():
    def __init__(self,name,rating):
        self.name = name
        self.rating = rating
    
    def check(self):
        if self.rating >= 7:
            print(self.name," HIT")
        else:
            print(self.name," FLOP")

m = movie("bahubali",8)
m.check()