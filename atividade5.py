class Retangulo():
    def __init__(self, larg, alt):
        self.larg = larg
        self.alt = alt

    def area(self):
        return (self.larg * self.alt)

retangulo1 = Retangulo(4,5)
print(retangulo1.area())

retangulo2 = Retangulo(6,7)
print(retangulo2.area())
