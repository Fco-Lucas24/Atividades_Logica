matriz = []
pares = 0
impares = 0
for i in range(3):
    linha = []

    for n in range(3):
        num = int(input("Digite um numero: "))
        linha.append(num)
        if num % 2 == 0:
            pares += 1

        else:
            impares += 1

    matriz.append(linha)

print(matriz)
print(f"{pares} números são pares e {impares} números são ímpares")
