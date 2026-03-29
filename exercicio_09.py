#Crie um sistema de avaliação de empréstimo que:
#Verifica se tem restrições no CPF (se sim, negado independente do salário)
#Se salário >= R$ 3.000: aprovado
#Se salário entre R$ 2.000 e R$ 2.999: análise especial
#Se salário < R$ 2.000: negado
##Se for cliente há mais de 2 anos: aumenta chance de aprovação
#Use salario = 3500.00, tem_restricoes = False e tempo_cliente = 3 anos.

salario = 3500.00
tem_restricoes = True
tempo_cliente = 3  

# Verificar restrições 
if tem_restricoes:
    print("Empréstimo NEGADO")
    print("Motivo: Restrições no CPF")
elif salario >= 3000:
    print("Empréstimo APROVADO")
    print(f"Salário: R$ {salario:.2f}")
    if tempo_cliente > 2:
        print("Cliente antigo - Condições especiais!")
elif salario >= 2000:
    print("Empréstimo em ANÁLISE ESPECIAL")
    print(f"Salário: R$ {salario:.2f}")
    if tempo_cliente > 2:
        print("Cliente antigo - Maior chance de aprovação")
else:
    print("Empréstimo NEGADO")
    print(f"Salário: R$ {salario:.2f}")
    print("Salário mínimo: R$ 2.000,00")

