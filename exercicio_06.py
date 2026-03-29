#Crie um programa que calcula desconto baseado no valor da compra:
#= 200: 20% de desconto
#= 100: 10% de desconto
#= 50: 5% de desconto
#< 50: sem desconto
#Calcule e exiba o valor final. Use valor_compra = 150.00.

valor_compra = 150.00

if valor_compra >= 200:
    desconto = 0.20
elif valor_compra >= 100:
    desconto = 0.10
elif valor_compra >= 50:
    desconto = 0.05
else:
    desconto = 0

valor_final = valor_compra * (1 - desconto)

print(f"O valor bruto é de R$ {valor_compra}")
print(f"O desconto foi de: {desconto:.0%}")
print(f"O valor final foi de R${valor_final}")