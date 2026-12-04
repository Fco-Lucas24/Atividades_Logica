import random

compraram_rifa = []

while True:
    nome = input("Digite o nome do participante, para encerrar digite 'fim':")

    if nome != "fim":
        compraram_rifa.append(nome)
    if nome == "fim":
        break
sorteado = random.choice(compraram_rifa)

print(f"O ganhador foi {sorteado}")