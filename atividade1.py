class ContaBancaria:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo

    def mostrar(self):
        print(f' Titular: {self.titular}\n Saldo: {self.saldo}')

    def depositar(self, valor):
        self.saldo += valor

    def sacar(self, valor):
        if self.saldo >= valor:
            self.saldo -= valor
        else:
            print(f'Saque de {valor}  Saldo insuficiente')

conta1 = ContaBancaria('Henrique', 150)
conta1.mostrar()
conta1.depositar(50)
conta1.mostrar()
conta1.sacar(190)
conta1.mostrar()
conta1.sacar(100)
conta1.mostrar()
conta1.sacar(10)
conta1.mostrar()
