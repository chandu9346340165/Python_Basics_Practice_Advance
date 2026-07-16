class book():
    def __init__(self,tilte,author):
        self.title = tilte
        self.author = author

b = book("basic python","some other")
print(b.title)
print(b.author)