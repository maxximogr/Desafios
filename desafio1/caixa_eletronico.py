print("Bem Vindo ao Caixa Eletrônico")
conta = ["123456", "999999", "010101"]
usuario = ["Máximo G Rodrigues", "Laura Maximo V Guimarães", "Tatiane B V Guimarães"]
senha = ["706413", "190112", "118301"]
saldo = [2000.00, 1000.00, 6000.00]
logado = False
extrato = []

while True:
    print("\n1 - Acessar Conta Corrente ")
    print("2 - Saque")
    print("3 - Depositar")
    print("4 - Extrato")
    print("5 - Sair")
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        conta_corrente = input("Digite sua conta: ")

        while conta_corrente not in conta:
            print("Erro! Digite uma conta válida!")
            conta_corrente = input("Digite sua conta: ")

        posicao = conta.index(conta_corrente) 
        
        senha_conta = input("Digite sua senha: ")
        tentativas = 1

        while senha_conta != senha[posicao] and tentativas < 3:
            print(f"Senha incorreta! Digite a senha novamente. Tentativas:{tentativas} ")
            senha_conta = input("Digite sua senha: ")
            tentativas += 1

        if senha_conta == senha[posicao]:
            logado = True
            print(f"\n Bem Vindo! {usuario[posicao]}")
        else:
            print(f"Senha Bloqueada! Entre em contato com seu banco.")

    elif opcao == "2":
        if not logado:
            print("Erro! Acesse sua conta corrente primeiro (Opção 1).")
        else:
            valor = float(input("Digite o valor desejado: "))
            while valor <= 0 or valor > saldo[posicao]:
                print("Saldo Insuficiente ou valor inválido! Digite um valor válido.")
                valor = float(input("Digite o valor desejado: "))

            saldo[posicao] -= valor
            extrato.append(f"Saque: -R$ {valor:.2f}")
            print(f"Saque realizado com sucesso! Saldo: R$ {saldo[posicao]:.2f}")
    
    elif opcao == "3":
        if not logado:
            print("Erro! Acesse sua conta corrente primeiro (Opção 1).")
        else:
            valor = float(input("Digite o valor que deseja depositar: "))
            while valor <= 0:
                print("Digite um valor válido.")
                valor = float(input("Digite o valor que deseja depositar: "))

            saldo[posicao] += valor
            extrato.append(f"Deposito: +R$ {valor:.2f}")
            print(f"Deposito realizado com sucesso! Saldo: R$ {saldo[posicao]:.2f}")

    elif opcao == "4":
        if not logado:
            print("Acesse Negado! Acesse sua conta!")
        else:
            if len(extrato) == 0:
                print("Nenhuma movimentação realizada ainda.")
            else:
                print("\n=== Extrato Bancário ===")
                for item in extrato:
                    print(item)
                print(f"Saldo atual: R$ {saldo[posicao]:.2f}")

    elif opcao == "5":
        print("Acesso encerrado!Volte sempre!")
        break
    else:
        print("Opção inválida! Escolha de 1 a 5.")


        






