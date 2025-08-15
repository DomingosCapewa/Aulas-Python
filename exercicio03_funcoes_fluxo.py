fluxo_caixa = []

print("--------------")
print("@ Fluxo caixa")
print("--------------")
print("1- Adicionar receita")
print("2- Adicionar despesa")
print("\n Digite outro número para encerrar #\n")


def adicionar_transacao(tipo):
    nome = input("Nome: ")
    valor = float(input("Valor: "))
    fluxo_caixa.append({"nome": nome, "valor": valor, "tipo": tipo})


while True:
    opcao = int(input("Digite a opção: "))

    if opcao == 1:
        adicionar_transacao("receita")
    elif opcao == 2:
        adicionar_transacao("despesa")
    else:
        print("Opção inválida.")
        break
    
    total = 0
    for fc in fluxo_caixa:
        print("Nome", fc["nome"], "Valor", fc["valor"])
        total = total + fc["valor"]

    print("Total: R$" \
    "", total)
