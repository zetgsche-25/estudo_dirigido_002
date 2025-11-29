def simulador_caixa():
    print("=== Simulador de Caixa ===")

    nome = input("Nome do cliente: ")
    saldo = float(input("Saldo disponível: "))

    print("\nProdutos disponíveis:")
    print("1 - Camisa (R$ 50)")
    print("2 - Boné (R$ 30)")
    print("3 - Meias (R$ 10)")

    opcao = int(input("Escolha um produto (1, 2 ou 3): "))
    quantidade = int(input("Quantidade: "))

    if opcao == 1:
        preco = 50
        produto = "Camisa"
    elif opcao == 2:
        preco = 30
        produto = "Boné"
    elif opcao == 3:
        preco = 10
        produto = "Meias"
    else:
        print("Opção inválida!")
        return

    total = preco * quantidade
    print(f"\nTotal da compra: R$ {total}")

    if saldo >= total:
        saldo -= total
        print(f"\nCompra aprovada! Você comprou {quantidade} {produto}(s).")
    else:
        print("\nSaldo insuficiente!")

    print(f"Saldo final: R$ {saldo}")
