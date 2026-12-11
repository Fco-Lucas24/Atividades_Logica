def calcular_area_circulo(raio):
    return 3.14 * (raio ** 2)

def calcular_area_triangulo(base, altura):
    return (base * altura) / 2

def calcular_area_retangulo(base, altura):
    return base * altura

print("Cauculo de áreas de figuras geometricas")
print("1. Círculo")
print("2. triangulo")
print("3. retangulo")

area = int(input("Escolha uma opção: "))

if area == 1:
    raio = float(input("Digite o raio: "))
    print("A área do círculo é: ", calcular_area_circulo(raio))
elif area == 2:
    base = float(input("Digite a base: "))
    altura = float(input("Digite a altura: "))
    
    print("A área do triangulo é: ", calcular_area_triangulo(base, altura))
elif area == 3:
    base = float(input("Digite a base: "))
    altura = float(input("Digite a altura: "))
    print("A área do retângulo é: ", calcular_area_retangulo(base, altura))
else:
    print("Opção inválida!")