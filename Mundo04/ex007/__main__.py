from rich import print, inspect
from classesex007 import Aluno, Professor, Funcionario

def main():
    a1 = Aluno("José", 17, "Informática", "T01")
    a1.fazer_aniversario()
    #inspect(a1, methods=True)
    a1.fazer_matricula()

    p1 = Professor("Samuel", 37, "Biologia", "Mestrado")
    p1.fazer_aniversario()
    p1.dar_aula()
    #inspect(p1)

    f1 = Funcionario("Cláudia", 27, "Secretária", "Secretaria")
    f1.fazer_aniversario()
    f1.bater_ponto()

    print()
    
    a1.estudar()
    p1.estudar()
    f1.estudar()

if __name__ == "__main__":
    main()
