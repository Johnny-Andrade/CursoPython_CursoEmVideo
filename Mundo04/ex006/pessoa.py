class Pessoa:
    def __init__(self, nome = 'Fulano', idade = 0):
        self.nome = nome
        self.idade = idade
        
    def fazer_aniversario(self):
        self.idade += 1
        
