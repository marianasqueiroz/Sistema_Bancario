# Criando um Sistema Bancário com Python
# Regras: limite de 3 saques no dia e limite de no máximo 500 reais/saque

menu = '''

Este é o Menu do nosso sistema bancário

 
Digite a opção desejada

[1] = Saque
[2] = Depósito 
[3] = Extrato
[4] = Sair


'''

saldo = 0
limite = 500
extrato = ""
numero_saques = 0
LIMITE_SAQUES = 3

#Funções do programa
def depositar(valor,saldo,extrato):
    if valor > 0:
        saldo+= valor
        print(f"Depósito de R$ {valor:.2f} realizado com sucesso\n")
        extrato += f"Depósito de R$ {valor:.2f}\n"
    else:
        print("O valor do depósito deve ser positivo.")
    return saldo, extrato



def saque(valor, saldo, extrato, numero_saques):
        if valor > saldo:
            print(" Operação falhou! Saldo insuficiente.")
        elif valor > 0 and valor <= 500:
            saldo -= valor
            print(f" Saque de R$ {valor:.2f} realizado com sucesso\n")
            extrato += f" Saque de R$ {valor:.2f}\n"
            numero_saques+=1 
        elif valor > 500:
            print("Saldo diário limitado a R$ 500")
        else:
            print("Operação falhou! O valor do saque deve ser positivo.")
        return saldo, extrato, numero_saques
   
def mostrar_extrato(saldo,extrato):
    print("\n ----- EXTRATO ----- ")
    if not extrato:
        print("Não houveram movimentações")
    else:
        print(extrato, end = "")
    print(f"O Saldo é de {saldo:.2f}")

#Loop principal do programa
while True:
    print(menu)
    opcao = int(input("Informe a opção desejada: "))
    if opcao == 2:
        valor = float(input("Informe o valor do depósito: "))
        saldo, extrato = depositar(valor, saldo,extrato)
    elif opcao == 1:
        if numero_saques < LIMITE_SAQUES:
            valor = float(input("Informe o valor do saque: "))
            saldo,extrato,numero_saques = saque(valor,saldo,extrato, numero_saques)
        else:
            print("Máximo de saques diários atingido.")
    elif opcao == 3:
        mostrar_extrato(saldo,extrato)
    elif opcao == 4:
        print("Estamos encerrando o atendimento")
        break
    else:
        print("⚠️ Opção inválida, tente novamente.")





