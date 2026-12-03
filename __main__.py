class ContaBancaria:
    def __init__(self, titular, saldo=0):
        self.titular = titular
        self.__historico = []
        if saldo < 0:
            print('Valor inválido.')
            self.__saldo = 0
        else:
            self.__saldo = saldo

    @property
    def saldo(self):
        return self.__saldo

    def depositar(self, valor):
        if valor <= 0:
            print('Valor inválido.')
            return
        self.__saldo += valor
        self.__historico.append(f'Depósito: +R${valor:.2f}')
        print(f'Deposito de R${valor:.2f} realizado.')

    def sacar(self, valor):
        if valor <= 0:
            print('Valor inválido.')
            return
        if valor <= self.__saldo:
            self.__saldo -= valor
            self.__historico.append(f'Sacado: -R${valor:.2f}')
            print(f'Valor R${valor:.2f} sacado com sucesso. Seu saldo disponível agora é: R${self.__saldo:.2f}')
        else:
            print(f'Saldo de R${self.__saldo:.2f} insuficiente.')
    def extrato(self):
        print(f'Titular: {self.titular} | Saldo: R${self.saldo:.2f}')
        for c in self.__historico:
            print(c)

    def transferir(self, valor, conta_destino):
        if valor <= 0:
            print('Valor inválido.')
            return
        if conta_destino == self:
            print('Transferência bloqueada.')
            return
        if valor <= self.__saldo:
            self.__saldo -= valor
            conta_destino.depositar(valor)
            self.__historico.append(f'Transferência: -R${valor:.2f} -> {conta_destino.titular}')
            print(f'Transferência de R${valor:.2f} para {conta_destino.titular} concluída.')
        else:
            print('Valor insuficiente.')

c1 = ContaBancaria('Laura', -2000)
c1.depositar(5000)
c1.sacar(1000)
c2 = ContaBancaria('Jorge')
c1.transferir(1000, c2)
c1.extrato()
c2.extrato()


