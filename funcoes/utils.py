# ------------------------------
# Função pode_entrar
# ------------------------------
def pode_entrar(idade):
    return idade >= 18


# ------------------------------
# Função verifica_pagamento
# ------------------------------
def verifica_pagamento(forma, valor):
    forma = forma.lower()

    if forma == "cartao" and valor > 20:
        return "Aceito"
    elif forma == "pix":
        return "Aceito"
    elif forma == "dinheiro" and valor == 10:
        return "Aceito"
    else:
        return "Não aceito"


# ------------------------------
# Jogo da adivinhação
# ------------------------------
def jogo_adivinha():
    segredo = 7
    tentativas = 0

    while True:
        chute = int(input("Adivinhe o número (0–10): "))
        tentativas += 1

        if chute == segredo:
            print("Acertou!")
            break
        elif chute < segredo:
            print("Muito baixo!")
        else:
            print("Muito alto!")

    print(f"Tentativas totais: {tentativas}")
