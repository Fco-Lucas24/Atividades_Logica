matriz = []
maior_palavra = ""
while True:
    palavra = input("Adicione palavras, para sair digite 'fim': ")
    if palavra != "fim":
        matriz.append(palavra)
    if len(palavra) > len(maior_palavra):
        maior_palavra = palavra
    if palavra == "fim":
        break

print(matriz)
print(f"A maior palavra é: {maior_palavra}")