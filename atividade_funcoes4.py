def lista_pares(lista):
    pares = []
    for numero in lista:
        if numero % 2 == 0:
            pares.append(numero)
    return pares

numeros = []

for i in range(10):
    numero = int(input("Digite um número: "))
    numeros.append(numero)

print(lista_pares(numeros))