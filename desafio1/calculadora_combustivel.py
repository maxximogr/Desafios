print("=== Calculadora de Combustível ===")
modelo_carro = input("Digite o modelo do carro: ")

distancia_total = float(input("Digite a distância total a ser percorrida (em km): ").replace(",", "."))
consumo_medio = float(input("Digite o consumo médio do carro (em km/L): ").replace(",", "."))
preco_combustivel = float(input("Digite o preço do combustível por Litro (em R$): ").replace(",", "."))

if consumo_medio <= 0:
    print("Erro: o consumo médio deve ser maior que zero.")
else:
    combustivel_necessario = distancia_total / consumo_medio
    custo_total = combustivel_necessario * preco_combustivel

    print("\n--- Resumo da Viagem ---")
    print(f"Modelo do Carro: {modelo_carro} | Distância Total: {distancia_total:.2f} km | Consumo Médio: {consumo_medio:.2f} km/L | Preço do Combustível: R$ {preco_combustivel:.2f}/L")
    print(f"Combustível Necessário: {combustivel_necessario:.2f} L | Custo Total: R$ {custo_total:.2f}")
