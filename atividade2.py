class Livro:
    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor

    def mostrar_informacoes(self):
        print(f'Título do livro: {self.titulo}\nAutor: {self.autor}')

livro1 = Livro('Memórias Póstumas de Brás Cubas', 'Machado de Assis')
livro2 = Livro('Manifesto do Partido Comunista','Karl Marx e Friedrich Engels')

livro1.mostrar_informacoes()
livro2.mostrar_informacoes()
