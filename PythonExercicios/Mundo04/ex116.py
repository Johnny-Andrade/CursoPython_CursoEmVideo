from rich import print
class Funcionario:
    """
    Cria um funcionário, com Nome, Setor e Cargo. Permite também que ele faça uma breve apresentação.
    """
    
    def __init__(self, nome = 'Fulano', setor = 'Setor', cargo = 'Trabalhador', empresa = 'Curso Em Vídeo'):
        self.nome = str(nome).capitalize().strip()
        self.setor = str(setor).capitalize().strip()
        self.cargo = str(cargo).capitalize().strip()
        self.empresa = str(empresa).capitalize().strip()
    
    def apresentar(self):
        return f':handshake: Olá! Sou [blue]{self.nome}[/], trabalho no setor de [green]{self.setor}[/] como [white]{self.cargo}[/] na empresa [yellow]{self.empresa}[/].'
    

c1 = Funcionario("Maria", 'Administração', 'Diretora', "Educa-Muito")
print(c1.apresentar())

c2 = Funcionario("Pedro", "TI", "Programador")
print(c2.apresentar())
