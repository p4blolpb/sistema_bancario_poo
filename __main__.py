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

    def depositar(self, valor, mostrarmsg=True):
        if valor <= 0:
            print('Valor inválido.')
            return
        self.__saldo += valor
        self.__historico.append(f'Depósito: +R${valor:.2f}')
        if mostrarmsg == True:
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
            conta_destino.depositar(valor,False)
            self.__historico.append(f'Transferência: -R${valor:.2f} -> {conta_destino.titular}')
            print(f'Transferência de R${valor:.2f} para {conta_destino.titular} concluída.')
        else:
            print('Valor insuficiente.')



def menu():
    print('-'*15)
    print('1 - Sacar\n'
          '2 - Depositar\n'
          '3 - Transferir\n'
          '4 - Ver extrato\n'
          '0 - Sair')
    print('-'*15)

c2 = ContaBancaria('Jorge')
c3 = ContaBancaria('Breno')
c4 = ContaBancaria('Caio')

criar = str(input('Informe seu nome: ')).strip().capitalize()
c1 = ContaBancaria(f'{criar}', 1000)
print(f'Seja bem vindo, {criar}!\n'
      f'Seu saldo disponivel é R${c1.saldo:.2f}')
while True:
    menu()
    perg = int(input('Escolha um opção: '))
    if perg == 1:
        valor = float(input('Digite o valor que você quer sacar: R$'))
        c1.sacar(valor)
    elif perg == 2:
        valor = float(input('Digite o valor que você quer depositar: R$'))
        c1.depositar(valor)
    elif perg == 3:
        print('Contatos:\n'
              'Caio\n'
              'Jorge\n'
              'Breno\n')
        destinatario = input('Para quem você quer transferir?: ').strip().capitalize()
        if destinatario == 'Breno':
            destinatario = c3
        elif destinatario == 'Jorge':
            destinatario = c2
        elif destinatario == 'Caio':
            destinatario = c4
        else:
            print('Esse contato não existe.')
            continue
        valor = float(input('Digite o valor que você quer transferir: R$'))
        c1.transferir(valor, destinatario)
    elif perg == 4:
        c1.extrato()
    elif perg == 0:
        print('Desligando sistema...')
        break
    else:
        print('Opção inválida.')

