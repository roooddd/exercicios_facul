#Pede o nome do usuário
nome = str(input("Nome do funcionário: "))

#Pede o valor de pontuação de produtividade
while True:
    try:
        produtividade = float(input("Pontuação de produtividade: "))
        if 0 <= produtividade <= 100:
            break
        else:
            print("ERRO! Digite um número entre 0 e 100.")
    except ValueError:
        print("ERRO! Digite apenas números.")

#Pede o valor de porcentagem de presença
while True:
    try:
        presenca = float(input("Porcentagem de presença: "))
        if 0 <= presenca <= 100:
            break
        else:
            print("ERRO! digite um número entre 0 a 100.")
    except ValueError:
        print("ERRO! digite apenas números.")

#Exibe as informações do usuário e um feedback do seu desempenho
print(f"\n====Informações do funcionário {nome}====\n\nPontuação de produtividade: {produtividade:.4g}\nPorcentagem de presença: {presenca:.4g}%\n")

if produtividade >= 80 and presenca >= 90:
    print(f"Desemprenho excelente!\nParabéns! Seu desempenho está muito bom e é extremamente valorizado pela empresa.\n")
elif produtividade >=60 and presenca >= 75:
    print(f"Bom desempenho!\nBoa! Você está no caminho certo, continue se esforçando para se destacar cada vez mais.\n")
else:
    print(f"Desempenho insatisfatório.\nCuidado! Seu desempenho não tem sido um dos melhores, mas sempre há como melhorar.\n")