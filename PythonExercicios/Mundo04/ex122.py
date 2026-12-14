from rich import print
from rich.panel import Panel
class ControleRemoto:
    def __init__(self):
        self.ligado = False
        self.canal = 1
        self.volume = 1
        self.comando = ''
    
    def alterarCanal(self):
        if self.comando == '>':
            if self.canal >= 5:
                self.canal = 1
            else:
                self.canal += 1
        if self.comando == '<':
            if self.canal <= 1:
                self.canal = 5
            else:
                self.canal -= 1
    
    def alterarVolume(self):
        if self.comando == '+':
            if self.volume < 5:
                self.volume += 1
        if self.comando == '-':
            if self.volume > 1:
                self.volume -= 1
    
    def ligaDesliga(self):
        if self.ligado == False:
            self.ligado = True
        else:
            self.ligado = False
    
    def PainelTV(self):
        TVOff = Panel(':no_entry_sign:[red] A TV está desligada[/]', title = '[ TV ]', style = 'white', width = 34)
        if self.ligado == False:
            print(TVOff)
        else:
            if self.canal == 1:
                CanalGrafico = '[white on yellow] 1 [/]  2   3   4   5 '
            elif self.canal == 2:
                CanalGrafico = ' 1  [white on yellow] 2 [/]  3   4   5 '
            elif self.canal == 3:
                CanalGrafico = ' 1   2  [white on yellow] 3 [/]  4   5 '
            elif self.canal == 4:
                CanalGrafico = ' 1   2   3  [white on yellow] 4 [/]  5 '
            elif self.canal == 5:
                CanalGrafico = ' 1   2   3   4  [white on yellow] 5 [/]'
            if self.volume == 1:
                VolGrafico = '[green on green]█[/]████'
            elif self.volume == 2:
                VolGrafico = '[green on green]██[/]███'
            elif self.volume == 3:
                VolGrafico = '[green on green]███[/]██'
            elif self.volume == 4:
                VolGrafico = '[green on green]████[/]█'
            elif self.volume == 5:
                VolGrafico = '[green on green]█████[/]'
            TVOn = Panel(f'{CanalGrafico}\n{VolGrafico}', title='[ TV ]', style='white', width=34)
            print(TVOn)
    
    def iniciar(self):
        while True:
            self.PainelTV()            
            self.comando = str(input(f'< CH{self.canal} >   - VOL{self.volume} +  ')).strip()
            if self.comando == '@':
                self.ligaDesliga()
            elif self.comando == '>' or self.comando == '<':
                self.alterarCanal()
            elif self.comando == '+' or self.comando == '-':
                self.alterarVolume()
            elif self.comando == 0 or self.comando == '0':
                break

controle = ControleRemoto()
controle.iniciar()
