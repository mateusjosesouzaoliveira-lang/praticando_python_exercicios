#Crie um programa que verifica se uma pessoa pode votar:
#< 16 anos: não pode votar
#16-17 anos: voto opcional
#18-70 anos: voto obrigatório
#70 anos: voto opcional
#Use idade = 25.

idade = 25

idade = 25

if idade < 16:
    print(" NÃO pode votar")
elif idade < 18:
    print("Voto OPCIONAL")
elif idade <= 70:
    print("Voto OBRIGATÓRIO")
else:
    print("Voto OPCIONAL")

