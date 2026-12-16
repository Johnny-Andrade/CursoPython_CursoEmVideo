from rich import print
from rich.panel import Panel
class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = f'R${preco:,.2f}'
    
    def __str__(self):
        return f'{self.nome} custa {self.preco}'
    
    def etiqueta(self):
        conteudo = f"{self.nome.center(30, '.')}\n"
        conteudo += f"{'.'*30}\n"
        conteudo += f"{self.preco.center(30, '.')}"
        caixa = Panel(f'{conteudo}', title='Produto',style='white',width=34)
        print(caixa)
        
prod = Produto('Iphone 17 Pro Max', 25_000.85)
prod.etiqueta()

prod2 = Produto('Notebook Gamer', 8_000)
prod2.etiqueta()
