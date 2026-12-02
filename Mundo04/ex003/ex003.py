class ContaBancaria:
    """
    Cria uma conta bancária, permitindo fazer saques e depósitos
    """
    def __init__(self, id, nome, saldo = 0):
        self.id = id
        self.titular = nome
        self.saldo = saldo
        print(f'Conta {self.id} criada com sucesso! Saldo atual de R${self.saldo:,.2f}')

    def __str__(self):
        return f'A conta {self.id} de {self.titular} possui R${self.saldo:,.2f} de saldo.'
    
    def depositar(self, valor):
        self.saldo += valor
        print(f"Depósito de {valor:,.2f} autorizado na conta {self.id}.")
    
    def sacar(self, valor):
        if valor > self.saldo:
            print(f'Saque de R${valor:,.2f} NEGADO: \033[31mSaldo Insuficiente\033[m')
        else:
            self.saldo -= valor
            print(f"Saque de {valor:,.2f} autorizado na conta {self.id}.")
        
    

conta1 = ContaBancaria(112, "Gustavo", 3000)
conta1.depositar(500)
print(conta1)
conta1.sacar(2_000_000) #Pode colocar underline para organização, o número ainda é 2 milhões.
print(conta1)
