from rich import print
from rich.panel import Panel
class ControleRemoto:
    canal_max = 5
    volume_max = 5
    def __init__(self):
        self.ligado:bool = False
        self.canal:int = 1
        self.volume:int = 1
        self.comando = ''
    
    def alterarCanal(self):
        if self.comando == '>':
            if self.canal >= self.canal_max:
                self.canal = 1
            else:
                self.canal += 1
        if self.comando == '<':
            if self.canal <= 1:
                self.canal = self.canal_max
            else:
                self.canal -= 1
    
    def alterarVolume(self):
        if self.comando == '+':
            if self.volume < self.volume_max:
                self.volume += 1
        if self.comando == '-':
            if self.volume > 1:
                self.volume -= 1
    
    def ligaDesliga(self):
        self.ligado = not self.ligado
    
    def PainelTV(self):
        TVOff = Panel(':prohibited:[red] A TV está desligada[/]', title = '[ TV ]', style = 'white', width = 34)
        if self.ligado == False:
            print(TVOff)
        else:
            CanalGrafico = 'CANAL = '
            for n in range (1,self.canal_max+1):
                if self.canal == (n):
                    CanalGrafico += f'[white on yellow] {n} [/]'
                else:
                    CanalGrafico += f' {n} '
            VolGrafico = 'VOLUME = '
            for volume in range(1,self.volume_max+1):
                if volume <= self.volume:
                    VolGrafico += '[green on green] [/]'
                else:
                    VolGrafico += '[black on white] [/]'
            TVOn = Panel(f'{CanalGrafico}\n{VolGrafico}', title='[ TV ]', style='white', width=34)
            print(TVOn)
    
    def iniciar(self):
        while True:
            self.PainelTV()            
            self.comando = str(input(f'< CH{self.canal} >   - VOL{self.volume} +  ')).strip()
            match self.comando:
                case '@':
                    self.ligaDesliga()
                case '>' | '<':
                    self.alterarCanal()
                case '+' | '-':
                    self.alterarVolume()
                case 0 | '0':
                    break
                case _:
                    print('\n:prohibited: [red]Comando não existente![/] ')
                
controle = ControleRemoto()
controle.iniciar()
