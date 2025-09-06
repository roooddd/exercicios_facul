#Informações do usuário
nome = str(input("Digite o seu nome: "))
idade = int(input("Digite sua idade: "))
renda_mensal = float(input("Digite sua renda mensal: "))
valor_emprestimo = float(input("Digite o valor do empréstimo: "))
valor_parcela = valor_emprestimo / 10

#Situação do empréstimo
if 21 <= idade <= 65 and renda_mensal >= (3 * (valor_parcela)):
    situacao = "APROVADO"
else:
    situacao = "REPROVADO"

#Output para o usuário
match situacao:
    case "APROVADO":
        print(f"\nNome do cliente: {nome}\nValor da parcela: R${valor_parcela:.2f}(x10)\nSituação: APROVADO\nTudo certo! Seu requerimento foi aprovado.")
    case "REPROVADO":
        print(f"\nNome do cliente: {nome}\nValor da parcela: R${valor_parcela:.2f}(x10)\nSituação: REPROVADO\nSinto muito. Seu requerimento foi reprovado.")