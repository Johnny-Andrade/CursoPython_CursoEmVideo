from rich import print
from rich.panel import Panel
class Churrasco:
    def __init__(self, nome = 'Churrasco', pessoas = 1, consumo = .4, custo = 82.4):
        self.nome = nome
        self.pessoas = pessoas
        self.consumo = consumo
        self.preco = custo
    
    def analisar(self):
        carneRecomendada = self.consumo*self.pessoas
        custoTotal = carneRecomendada * self.preco
        precopessoa = custoTotal / self.pessoas
        msg = f'Analisando [green]{self.nome}[/] com [blue]{self.pessoas} convidados[/]!\nConsiderando que cada participante come {self.consumo}Kg de carne e cada Kg custa R${self.preco:,.2f}\nRecomendo comprar [blue]{carneRecomendada:,.2f}Kg[/] de Carne.\nO custo total será de [green]R${custoTotal:,.2f}[/]\nCada pessoa pagará [red]R${precopessoa}[/]'
        caixa = Panel(f'{msg}', title=self.nome, style='white', width=104)
        print(caixa)

c1 = Churrasco('Churras dos Amigos', 15)
c1.analisar()
