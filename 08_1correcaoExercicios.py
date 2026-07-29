# Loja de Tintas
import math # método ceil
area = float(input("Digite a quantidade em m² que você deseja pintar: "))
volumeEmLitros = area /3
latasNecessarias = math.ceil(volumeEmLitros / 18)
valorTotal = latasNecessarias * 80

print(f"Você precisará de {latasNecessarias}.")
print(f"E custará R$ {valorTotal:.2f}")

# --------------------------------------------------------------------------------

# 3 números
num1 = int(input("Digite um número: "))
num2 = int(input("Digite outro número: "))
num3 = int(input("Digite mais um número: "))

if num1 <= num2 and num1 <= num3:
    print(num1)
    if num2 <= num3:
        print(num2)
        print(num3)
    else:
        print(num3)
        print(num2)
elif num2 <= num1 and num2 <= num3:
    print(num2)
    if num1 <= num3:
        print(num1)
        print(num3)
    else:
        print(num3)
        print(num1)
else:
    print(num3)
    if num1 <= num2:
        print(num1)
        print(num2)
    else:
        print(num2)
        print(num1)