#Crie um programa que calcula frete:
#Distância < 50 km: R$ 10,00
#Distância 50-200 km: R$ 15,00
#Distância > 200 km: R$ 20,00
#Além disso:
#Se peso > 10 kg: adicione R$ 5,00
#Se for cliente VIP: desconte 10% do frete total
#Use distancia = 150 km, peso = 12 kg e e_cliente_vip = True.

distancia = 150
peso = 12
e_cliente_vip = True

# calculo frete

if distancia < 50:
    frete = 10.00
elif distancia <= 200:
    frete = 15.00
else:
    frete = 20.00

# Calculo por peso

if peso > 10:
    taxa = 5.00
else:
    taxa = 0.00

# calculo total
frete_total = (frete + taxa)

# Desconto Cliente Vip
if e_cliente_vip:
    desconto = frete_total * 0.10
    frete_final = frete_total - desconto
else:
    desconto = 0
    frete_final = frete_total

print(f"Distancia: {distancia} Km")
print(f"Peso: {peso} Km")
print(f"Frete: {frete:.2f}")

if taxa > 0:
    print(f"Taxa por peso: R${taxa:.2f}")
if desconto > 0:
    print(f"Desconto Vip: R$ {desconto:.2f}")
print(f"Frete final: R$ {frete_final:.2f}")

