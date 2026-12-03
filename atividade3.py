class Cachorro:
    def __init__(self, nome, raca):
        self.nome = nome
        self.raca = raca

    def latir(self):
        print(f'{self.nome} está latindo!')

cachorro1 = Cachorro('Duke', 'Vira-Lata')
cachorro1.latir()