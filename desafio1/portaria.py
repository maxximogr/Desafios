print("Bem Vindo ao Copacabana Palace Security")
login = ["maxximogr", "lauramx", "tatianebv"]
senha = ["f74c33g6", "laura2014", "tati1905"]

#Menu de opções
while True: 
    print("\n1 - Fazer Login")
    print("2 - Cadastrar Novo Usuário")
    print("3 - Sair")
    opcao = input("Escolha uma opção: ")

#Bloco de login para usuários existentes
    if opcao == "1":
        login_cadastrado = input("Digite seu login: ")


        while login_cadastrado not in login:
            print("Erro! Digite o login correto!")
            login_cadastrado = input("Digite seu login: ")

        posicao = login.index(login_cadastrado)

        senha_cadastrada = input("Digite sua senha: ")
        tentativas = 1

        while senha_cadastrada != senha[posicao] and tentativas < 3:
            print(f"Erro! Digite a senha correta! Tentativas:{tentativas}")
            tentativas += 1
            senha_cadastrada = input("Digite sua senha: ")

        if senha_cadastrada == senha[posicao]:
            print(f"\n--- Acesso liberado! Bem-vindo(a), {login_cadastrado}!")
        else:    
            print("Senha Bloqueada! Aguarde 10 minutos para tentar novamente.")

#Bloco para novos cadastros
    elif opcao == "2":
        novo_login = input("Crie um login: ")
        while novo_login in login:
            print("Login já cadastrado! Tente novamente")
            novo_login = input("Crie um login: ")
        login.append(novo_login)

        nova_senha = input("Crie uma nova senha: ")
        while len(nova_senha) < 6 or len(nova_senha) > 10:
            print("Erro! A senha precisa ter entre 6 e 10 caracteres.")
            nova_senha = input("Crie uma senha (de 6 a 10 caracteres): ")
        senha.append(nova_senha)

        print("\n--- Senha Cadastrada com sucesso!")

#Bloco de encerramento
    elif opcao == "3":
        print("Encerrando o sistema...")
        break

    else:
        print("Opção inválida! Digite 1, 2 ou 3.")

    
        


