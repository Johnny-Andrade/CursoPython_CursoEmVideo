from rich import print
class Caneta:
    def __init__(self, cor = 'azul'):
        self.tampa = False
        match cor.lower().strip():
            case "azul":
                self.cor = 'blue'
            case "verde":
                self.cor = 'green'
            case "vermelho" | "vermelha":
                self.cor = 'red'
            case _:
                self.cor = 'black'
                print('Não encontramos sua cor, portanto escolhemos preto!')
    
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
            print(':prohibited: A caneta está [red]tampada[/]!')
        else:
            print(f'[{self.cor}]{msg}[/]', end='')
    
    def quebrar_linha(self, quant):
        print('\n' * quant, end='')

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
