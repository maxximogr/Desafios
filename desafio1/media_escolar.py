print("=== Média Escolar ===")
primeiro_bimestre = float(input("Nota Primeiro Bimestre: ").replace(",","."))
while primeiro_bimestre < 0 or primeiro_bimestre > 10:
    print("Erro! A Nota deve ser entre 0 e 10.")
    primeiro_bimestre = float(input("Nota Primeiro Bimestre: ").replace(",","."))

segundo_bimestre = float(input("Nota Segundo Bimestre: ").replace(",","."))
while segundo_bimestre < 0 or segundo_bimestre > 10:
    print("Erro! A Nota de ser entre 0 e 10.")
    segundo_bimestre = float(input("Nota Segundo Bimestre: ").replace(",","."))

terceiro_bimestre = float(input("Nota Terceiro Bimestre: ").replace(",","."))
while terceiro_bimestre < 0 or terceiro_bimestre > 10:
    print("Erro! A Nota de ser entre 0 e 10.")
    terceiro_bimestre = float(input("Nota Terceiro Bimestre: ").replace(",","."))

quarto_bimestre = float(input("Nota Quarto Bimestre: ").replace(",","."))
while quarto_bimestre < 0 or quarto_bimestre > 10:
    print("Erro! A Nota deve ser entre 0 e 10.")
    quarto_bimestre = float(input("Nota Quarto Bimestre: ").replace(",","."))

print("\n--- Resultado Final")
media = (primeiro_bimestre + segundo_bimestre + terceiro_bimestre + quarto_bimestre) / 4

print("\n--- Resultado Final ---")

if media < 5:
    print(f"Média: {media:.1f}. Você foi Reprovado!")
else:
    print(f"Média: {media:.1f}. Você foi Aprovado!")

