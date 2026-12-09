from rich import print
class Caneta:
    def __init__(self, cor = 'azul'):
        self.tampa = False
        if cor.lower() == 'azul':
            self.cor = 'blue'
        elif cor.lower() == 'verde':
            self.cor = 'green'
        elif cor.lower() == 'vermelho':
            self.cor = 'red'
    
    def destampar(self):
        if self.tampa == True:
            print('A caneta já [red]está destampada[/]!')
        else:
            self.tampa = True
    
    def tampar(self):
        if self.tampa == False:
            print('A caneta já [red] está tampada[/]!')
        else:
            self.tampa = False
    
    def escrever(self, msg):
        if self.tampa == False:
            print(':no_entry_sign: A caneta está [red]tampada[/]!')
        else:
            print(f'[{self.cor}]{msg}[/]', end='')
    
    def quebrar_linha(self, x):
        for n in range(0,x):
            print()

c1 = Caneta('azul')
c2 = Caneta('vermelho')
c3 = Caneta('verde')

c2.destampar()
c3.destampar()

c1.escrever('Olá')
c1.destampar()

c1.escrever('Olá')
c1.quebrar_linha(5)
c2.escrever('Como vai? ')
c3.escrever('Tudo certo?')
