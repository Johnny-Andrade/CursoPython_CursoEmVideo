from rich import print
from rich.panel import Panel
class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = f'R${preco:,.2f}'
    
    def etiqueta(self):
        caixa = Panel(f'{self.nome:.^30}\n'
                      +'.'*30+
                      f'\n{self.preco:.^30}',
                      title='Produto',style='white',width=34)
        print(caixa)
        
prod = Produto('Iphone 17 Pro Max', 25_000.85)
prod.etiqueta()

prod2 = Produto('Notebook Gamer', 8_000)
prod2.etiqueta()
