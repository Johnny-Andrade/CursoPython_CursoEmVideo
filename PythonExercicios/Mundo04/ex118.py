from rich import print
from rich.panel import Panel
class Churrasco:
    consumo_padrao:float = .400
    preco:float = 82.4
        
    def __init__(self, nome = 'Churrasco', pessoas = 1):
        self.nome = nome
        self.pessoas = pessoas
        
    def __str__(self):
            return f'Esse é o {self.nome} com {self.pessoas} pessoas participando!'
    
    def calcular_qtd_carne(self) -> float:
        return self.pessoas * self.consumo_padrao
    
    def calcular_custo_total(self) -> float:
        return self.calcular_qtd_carne() * self.__class__.preco
    
    def calcular_custo_individual(self) -> float:
        return self.calcular_custo_total() / self.pessoas
    
    def analisar(self):
        conteudo = f'Analisando [green]{self.nome}[/] com [blue]{self.pessoas} convidados[/]!'
        conteudo += f'\nConsiderando que cada participante come {self.consumo_padrao}Kg de carne e cada Kg custa R${self.preco:,.2f}'
        conteudo += f'\nRecomendo comprar [blue]{self.calcular_qtd_carne():.3f}Kg[/] de Carne.'
        conteudo += f'\nO custo total será de [green]R${self.calcular_custo_total():,.2f}[/]'
        conteudo += f'\nCada pessoa pagará [red]R${self.calcular_custo_individual():,.2f}[/]'
        
        caixa = Panel(conteudo, title=self.nome, style='white', width=104)
        print(caixa)

c1 = Churrasco('Churras dos Amigos', 15)
c1.analisar()

c2 = Churrasco('Festa do Findiano', 80)
c2.analisar()