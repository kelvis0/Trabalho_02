import random







def iniciar_jogo():


    print("--- BEM-VINDO AO DESAFIO DOS NÚMEROS --- Criado por: Lucas & Kelvis & willian & mateus preto")
    fase = 1
    pontuacao = 0
    jogando = True

    while jogando:
        print(f"\n>>> FASE {fase}")
        limite_maximo = fase * 10
        numero_secreto = random.randint(1, limite_maximo)
        tentativas_restantes = 5

        print(f"Tente adivinhar o número entre 1 e {limite_maximo}.")
        print(f"Você tem {tentativas_restantes} tentativas.")

        ganhou_fase = False
        while tentativas_restantes > 0:
            try:
                chute = int(input("Seu palpite: "))
            except ValueError:
                print("Por favor, digite um número válido!")
                continue

            if chute == numero_secreto:
                print(f"Parabéns! Você acertou. O número era {numero_secreto}.")
                pontuacao += (tentativas_restantes * 10)
                ganhou_fase = True
                break
            elif chute < numero_secreto:
                print("Mais alto...")
            else:
                print("Mais baixo...")

            tentativas_restantes -= 1
            if tentativas_restantes > 0:
                print(f"Restam {tentativas_restantes} tentativas.")

        if ganhou_fase:
            print(f"Pontuação total: {pontuacao}")
            proxima = input("Deseja ir para a próxima fase? (s/n): ").lower()
            if proxima == 's':
                fase += 1
            else:
                print(f"Fim de jogo! Você parou na fase {fase} com {pontuacao} pontos.")
                jogando = False
        else:
            print(f"\nGAME OVER! O número era {numero_secreto}.")
            print(f"Sua pontuação final foi: {pontuacao}")
            jogando = False


if __name__ == "__main__":
    iniciar_jogo()