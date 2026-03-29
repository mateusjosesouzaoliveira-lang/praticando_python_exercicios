#Crie um programa que verifica aprovação:
#Se nota >= 7.0, está aprovado
#Se aprovado, verifique se nota >= 9.0 (excelente) ou >= 8.0 (muito bom)
#Se reprovado, verifique se nota >= 5.0 (pode recuperar) ou < 5.0 (reprovado)
#Use nota = 8.5.

nota = 8.5

if nota >= 7:
    print("Aprovado")
    if nota >= 9:
        print("Excelente")
    if nota >= 8:
        print("Muito Bom")
elif nota >= 5:
    print("Pode Recuperar")
else:
    print("Reprovado!")