from rich import print
from time import sleep
class Livro:
    def __init__(self, titulo = 'Livro', paginas = 1):
        self.title = titulo
        self.pageMax = paginas
        self.pageNow = 1
        print(f':book: [blue]Você acabou de abrir o livro \'[red]{self.title}[/]\' que possui [green]{self.pageMax}[/] páginas no total. Você agora está na [yellow]página {self.pageNow}[/].[/]\n')
    
    def avancar(self, x):
        contador = 0
        if (self.pageNow + x) <= self.pageMax:
            for pag in range (0,x):
                contador += 1
                self.pageNow += 1
                print(f'Pág{self.pageNow} :point_right: ', end='')
                sleep(.3)
        else:
            fix = self.pageMax - self.pageNow
            if fix > 0:
                for pag in range (0,fix):
                    contador += 1
                    self.pageNow +=1
                    print(f'Pág{self.pageNow} :point_right: ', end='')
                    sleep(.3)
        print(f'[blue]Você avançou [strong]{contador}[/] páginas e agora está na[/] [yellow]página {self.pageNow}[/]\n')
        if self.pageNow == self.pageMax:
            print(f'[red]:book: Você chegou ao final do livro \'{self.title}\'')

l1 = Livro("10 Coisas que aprendi", 20)
l1.avancar(5)
l1.avancar(10)
l1.avancar(100)
