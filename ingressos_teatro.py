def main():
    n_ingressos = int(input("Digite a quantidade de ingressos que deseja comprar: "))
    valor_bruto = 0
    for i in range(0, n_ingressos):
        desconto = str(input(f"\nIngresso {i + 1}:\n1 - Criança\n2 - Idoso\n3 - Professor/Estudante (com carteirinha)\n4 - Inteira\nEscolha a categoria: "))
        
        match desconto:
            case "1" | "2" | "3":
                valor_bruto += 50
            case "4":
                valor_bruto += 100
            case _:
                print("ERRO! Digite um valor entre 1 e 4.")   

    if n_ingressos >= 3:
        valor_liquido = valor_bruto - (valor_bruto * 0.10)
    else:
        valor_liquido = valor_bruto
    
    valor_a_vista = valor_liquido - (valor_liquido * 0.10)

    valor_com_juros = valor_liquido * (1.02 ** 6)

    print(f"\n--- RESUMO DA COMPRA ---\n\nQuantidade de ingressos: {n_ingressos}\nValor final com descontos aplicados: R${valor_liquido:.2f}\n")

    print(f"--- FORMAS DE PAGAMENTO ---\n\nÀ vista (10% desc.): R${valor_a_vista:.2f}\nParcelado em 3x de R${(valor_liquido / 3):.2f} (sem juros)\nParcelado em 6x de R${(valor_com_juros / 6):.2f} (total: R${valor_com_juros:.2f})\n")

main()