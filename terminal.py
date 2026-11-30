# Versão de terminal (aula 1). Não precisa da Arcade nem das imagens.

from ArcadeAboboraPy.mundo import Mundo


def executar():
    mundo = Mundo()
    rodando = True

    while rodando:
        mundo.renderizar()
        comando = input("\n> ").strip().lower()

        if comando == 'w':
            mundo.mover_jogador(0, -1)
        elif comando == 's':
            mundo.mover_jogador(0, 1)
        elif comando == 'a':
            mundo.mover_jogador(-1, 0)
        elif comando == 'd':
            mundo.mover_jogador(1, 0)
        elif comando == 'q':
            rodando = False
            continue
        else:
            print("Comando inválido.")
            continue

        mundo.vagar_inimigos()

    print("Obrigado por jogar!")


if __name__ == "__main__":
    executar()