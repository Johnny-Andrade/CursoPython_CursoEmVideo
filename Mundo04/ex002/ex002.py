#Declaração de Classe
class Gafanhoto:
    """
    Essa classe cria um Gafanhoto, uma pessoa com nome e idade.
    
    Para criar uma nova pessoa, use:
    var = Gafanhoto(nome, idade)
    """
    
    def __init__(self, nome = 'Fulano', idade = 0): #Método construtor
        #Atributos de Instância
        self.nome = nome
        self.idade = idade
        
        #Métodos de Instância
    def aniversario(self):
        self.idade += 1
    
    def __str__(self): # Dunder Method
        return f"{self.nome} é Gafanhoto(a) e tem {self.idade} anos de idade!"
           
    def __getstate__(self):
        return f'Estado: nome = {self.nome} ; idade = {self.idade}'
#Declaração de Objetos
g1 = Gafanhoto("Maria", 17)
g1.aniversario()
print(g1)

g2 = Gafanhoto("Mauro", 53)
print(g2)

g3 = Gafanhoto()
print(g3)

print(Gafanhoto.__doc__) #Dunder Attribute
print(g1.__dict__) #Exibição como dicionário, Atributo
print(g1.__getstate__()) #Igual acima, mas em Método (se tornando personalizável)
