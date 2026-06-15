class Livro:
    def __init__(self, titulo, autor, ano, sinopse):
        self.titulo = titulo
        self.autor = autor
        self.ano = ano
        self.sinopse = sinopse
        self.__downloads = 0

    def baixar(self):
        self.__downloads += 1

    def exibir(self):
        print(f"{self.titulo} - {self.autor}. Downloads: {self.__downloads}")

    @property
    def downloads(self):
        return self.__downloads