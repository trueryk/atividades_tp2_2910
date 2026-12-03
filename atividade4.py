class Filme:
    def __init__(self, titulo, diretor, ano):
        self.titulo = titulo
        self.diretor = diretor
        self.ano = ano

    def mostrar_informacoes(self):
        print(f'Título: {self.titulo}\nDiretor: {self.diretor}\nAno: {self.ano}\n\n')

filme1 = Filme('Tudo em Todo o Lugar ao Mesmo Tempo','Daniel Scheinert e Daniel Kwan','2022')
filme2 = Filme('Encanto','Jared Bush','2021')
filme1.mostrar_informacoes()
filme2.mostrar_informacoes()