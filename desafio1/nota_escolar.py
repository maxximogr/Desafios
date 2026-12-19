print("=== Média Escolar v2 ===")
soma_notas = 0.0

for bimestre in range(1, 5):
    nota = float(input(f"Nota do {bimestre}º Bimestre: ").replace(",", "."))
    
    while nota < 0 or nota > 10:
        print("Erro! A nota deve ser entre 0 e 10.")
        nota = float(input(f"Nota do {bimestre}º Bimestre: ").replace(",", "."))
    
    soma_notas += nota

media = soma_notas / 4

print("\n--- Resultado Final ---")
if media < 5:
    print(f"Média: {media:.1f}. Você foi Reprovado!")
else:
    print(f"Média: {media:.1f}. Você foi Aprovado!")

