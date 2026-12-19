print("=== Teste de Senha ===")

# 1. Primeiro definimos os dados corretos (como texto, entre aspas)
login = "maxximogr"
senha = "f74c33g6"

# 2. Depois pedimos os dados ao usuário
loginCadastrado = input("Digite seu login: ")

# 3. Validamos o login primeiro
while loginCadastrado != login:
    print("Erro! Digite um login válido!")
    loginCadastrado = input("Digite seu login: ")

# 4. Só depois de acertar o login, pedimos e validamos a senha
senhaDigitada = input("Digite sua senha: ")

while senhaDigitada != senha:
    print("Erro! Digite a senha correta!")
    senhaDigitada = input("Digite sua senha: ")

print("Acesso permitido! Bem-vindo.")




print("\n--- Seja Bem vindo!")
