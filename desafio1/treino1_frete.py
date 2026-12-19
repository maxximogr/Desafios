#Entrada
print("=== Calculadora de Frete ===")
valor_compra = float(input("Digite o valor da compra: ").replace(",", "."))
distancia = float(input("Digite a distância da sua residencia em (Km): ").replace(",", "."))

#Processamento

if valor_compra >= 150.00:
    frete = 0.0
    print(f"Frete grátis!")
else:
    frete = distancia * 1.50

valor_final = valor_compra + frete

#saída
print(f"\n--- Valor da compra:{valor_compra: .2f} , Valor Frete:{frete:.2f}")
print(f"Valor Final:{valor_final: .2f}")

