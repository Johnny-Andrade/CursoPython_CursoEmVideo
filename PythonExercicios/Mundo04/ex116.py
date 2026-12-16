from rich import print

class Funcionario:
    """
    Cria um funcionário, com Nome, Setor e Cargo. Permite também que ele faça uma breve apresentação.
    """
    # Atributo de Classe (Todos dessa classe possuem)
    empresa = 'Curso em Vídeo'
    
    #Atributo de Instância (Cada instância pode ter valores diferentes um dos outros)
    def __init__(self, nome = 'Fulano', setor = 'Desconhecido', cargo = 'Trabalhador'):
        self.nome = str(nome).capitalize().strip()
        self.setor = str(setor).capitalize().strip()
        self.cargo = str(cargo).capitalize().strip()
    
    def apresentar(self) -> str:
        return f':handshake: Olá! Sou [blue]{self.nome}[/], trabalho no setor de [green]{self.setor}[/] como [white]{self.cargo}[/] na empresa [yellow]{Funcionario.empresa}[/].' 
        #self.__class__.empresa também funciona, ao invés de Funcionario.empresa
    

c1 = Funcionario("Maria", 'Administração', 'Diretora')
c1.empresa = 'Estudonauta'
print(c1.empresa) #Esse e o de cima são diferentes! Este é o atributo de classe, o outro é um atributo de instancia criado de forma não permanente.
print(c1.apresentar())

c2 = Funcionario("Pedro", "TI", "Programador")
print(c2.apresentar())
