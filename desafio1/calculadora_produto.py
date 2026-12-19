print("=== Calculadora de Produto ===")
nome_produto = input("Digite o nome do produto: ")
preco_unitario = float(input("Digite o preço unitário (ex: 19.90): "))
quantidade = int(input("Digite a quantidade desejada: "))

valor_total = preco_unitario * quantidade

print("\n--- Resumo da Compra ---")
print(f"Produto: {nome_produto} | Preço Unitário: R$ {preco_unitario:.2f} | Quantidade: {quantidade} | Total: R$ {valor_total:.2f}")
