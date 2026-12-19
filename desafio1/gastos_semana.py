print("=== Gasto Semanal ===")
total_gasto = 0

for dia_semana in range(1, 6):
    valor_diario = float(input(f"Dia {dia_semana}: ").replace(",", "."))

    while valor_diario < 0:
        print("Erro! Digite um valor válido.")
        valor_diario = float(input(f"Dia {dia_semana}: ").replace(",", "."))

    total_gasto += valor_diario

media_diaria = total_gasto / 5

print("\n --- Resumo de Gastos ---")
print(f"Gasto total da Semana = R${total_gasto:.2f}")
print(f"Gasto Médio Diário = R${media_diaria:.2f}")

    