# Arquivo principal: rode este para abrir o jogo na janela.

import os

import arcade

from janela import JanelaJogo


def main():
    # Faz os caminhos "imagens_arcade/..." funcionarem de qualquer pasta
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    janela = JanelaJogo()
    arcade.run()


if __name__ == "__main__":
    main()