print("=== Gasto Semanal ===")
gastos = []

for dia_semana in range(1, 6):
    valor_diario = float(input(f"Dia {dia_semana}: ").replace(",", "."))

    while valor_diario < 0:
        print("Erro! Digite um valor válido.")
        valor_diario = float(input(f"Dia {dia_semana}: ").replace(",", "."))

    gastos.append(valor_diario)
total_gasto = sum(gastos)
media_diaria = total_gasto / len(gastos)
maior_gasto = max(gastos)
menor_gasto = min(gastos)

indice_maior = gastos.index(maior_gasto)
dia_maior = indice_maior + 1

for dia, valor in enumerate(gastos, start=1):
    print(f"Dia {dia}: R$ {valor:.2f}")

print("\n --- Resumo de Gastos ---")
print(f"Gasto total da Semana = R${total_gasto:.2f}")
print(f"Gasto Médio Diário = R${media_diaria:.2f}")
print(f"Maior Gasto em um dia: R$ {maior_gasto:.2f} (Dia {dia_maior})")
print(f"Menor Gasto em um dia: R$ {menor_gasto:.2f}")
print("\n--- Extrato Detalhado ---")

