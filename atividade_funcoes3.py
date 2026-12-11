def soma_imposto(taxa,custo):
    return custo + (custo * taxa / 100)

custo = float(input("Digite o custo do produto: "))
taxa = float(input("Insira a taxa de imposto: "))

print("O preço final do produto é: ", soma_imposto(taxa,custo))