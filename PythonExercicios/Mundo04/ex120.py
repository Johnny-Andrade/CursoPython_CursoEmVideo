from rich import print
from rich.panel import Panel
class Gamer:
    def __init__(self, nome = 'Fulano de Tal', nick = 'FulanoGames'):
        self.nome = (nome).title()
        self.nick = nick
        self.jogos = list()
        
    def add_favoritos(self, jogo):
        self.jogos.append(str(jogo).strip().title())
        self.jogos.sort()
    
    def preencherFicha(self):
        conteudo = f'Nome real: [yellow on black] {self.nome} [/]\nJogos favoritos:\n'
        for indice, jogo in enumerate(self.jogos):
            conteudo += f':video_game:[blue] {self.jogos[indice]}[/]\n'
        return conteudo.strip()
    
    def ficha(self):
        caixa = Panel(self.preencherFicha(),title=f'Jogador <{self.nick}>',width=44, style='green')
        print(caixa)
    
j1 = Gamer('Johnny Andrade', 'Dahnonny')
j1.add_favoritos('Rimworld')
j1.add_favoritos('Stellaris')
j1.add_favoritos('Duck Game')
j1.add_favoritos('Pathfinder WOTR')
j1.add_favoritos('Bloons TD 6')
j1.ficha()

j2 = Gamer('Camilla Rodrigues', 'rgfalso')
j2.add_favoritos('The sims 4')
j2.add_favoritos('pathfinder wotr')
j2.add_favoritos('hades')
j2.add_favoritos('dressmaker')
j2.ficha()
