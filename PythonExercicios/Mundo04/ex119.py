from rich import print
from time import sleep
class Livro:
    pageNow = 1
    def __init__(self, titulo = 'Livro', paginas = 1):
        self.title = titulo
        self.pageMax = paginas
        print(f':book: [blue]Você acabou de abrir o livro \'[red]{self.title}[/]\' que possui [green]{self.pageMax}[/] páginas no total. Você agora está na [yellow]página {self.pageNow}[/].[/]\n')
    
    def fim_do_livro(self):
        return True if self.pageNow == self.pageMax else False
        
    def avancar(self, qtd = 1):
        contador = 0
        print(f'Pág{self.pageNow} :arrow_forward: ',end='')
        sleep(.5)
        for pag in range (0, qtd, 1):
            if not self.fim_do_livro():
                contador += 1
                self.pageNow += 1
                print(f'Pág{self.pageNow} :arrow_forward: ', end='')
                sleep(.3)
        print(f'[blue]Você avançou [strong]{contador}[/] páginas e agora está na[/] [yellow]página {self.pageNow}[/]\n')
        if self.fim_do_livro():
            print(f'[red]:closed_book: Você chegou ao final do livro \'{self.title}\'')

l1 = Livro("10 Coisas que aprendi", 20)
l1.avancar(5)
l1.avancar(10)
l1.avancar(50)
