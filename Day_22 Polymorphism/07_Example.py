class calculator:
    def add(self, a, b):
        if isinstance (a, int) and isinstance(b, int):
            print(a + b)

        elif isinstance (a, str) and isinstance(b, str):
            print(a + b)

c = calculator()
c.add(50,20)
c.add(60,55)
            