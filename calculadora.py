import math

#Recebe o input do usuário
def pedir_numeros(coeficiente):
    x = float(input(f"Digite o coeficiente {coeficiente}: "))
    return x

#Calcula o delta
def calc_delta(a, b, c):
    delta = (b ** 2) - (4 * a * c)
    return delta

#Calcula as raízes e exibe para o usuário
def raizes(delta, a, b):
    if delta > 0:
        x1 = (-b + math.sqrt(delta)) / (2 * a)
        x2 = (-b - math.sqrt(delta)) / (2 * a)
        print(f"\nRAÍZES: {x1:.2f}  e  {x2:.2f}\n")
    if delta == 0:
        raiz_unica = -b / (2 * a)
        print(f"\nRAIZ ÚNICA: {raiz_unica:.2f}\n")
    if delta < 0:
        print("\nNão existem raízes reais\n")

def main():
    a = pedir_numeros("A")
    b = pedir_numeros("B")
    c = pedir_numeros("C")

    delta = calc_delta(a, b, c)

    raizes(delta, a, b)

main()