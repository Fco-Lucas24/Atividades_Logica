def maior_numero(num):
    numero_maior = num[0]

    for numero in num:
        if numero > numero_maior:
            numero_maior = numero
            
    return numero_maior

qtd_números = int(input("Digite a quantidade de números que deseja informar: "))

numeros = []

for i in range(qtd_números):
    numero = int(input("Digite um número: "))
    numeros.append(numero)

print("O maior número é: ", maior_numero(numeros))