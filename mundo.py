# Lógica do jogo. Este arquivo não usa a Arcade:
# por isso serve tanto para o terminal quanto para a janela.

import random

from ArcadeAboboraPy.config import MAPA_TILES, ICONE_JOGADOR


class Mundo:
    def __init__(self):
        self.grade = [list(linha) for linha in MAPA_TILES]
        self.jogador_x = 0
        self.jogador_y = 0
        self.inimigos = []

        for y, linha in enumerate(self.grade):
            for x, celula in enumerate(linha):
                if celula == 'P':
                    self.jogador_x, self.jogador_y = x, y
                    self.grade[y][x] = '.'
                elif celula == 'E':
                    self.inimigos.append([x, y])
                    self.grade[y][x] = '.'

    def esta_bloqueado(self, x, y):
        if y < 0 or y >= len(self.grade):
            return True
        if x < 0 or x >= len(self.grade[0]):
            return True
        return self.grade[y][x] == 'B'

    def inimigo_em(self, x, y):
        for inimigo in self.inimigos:
            if inimigo[0] == x and inimigo[1] == y:
                return inimigo
        return None

    def mover_jogador(self, dx, dy):
        novo_x = self.jogador_x + dx
        novo_y = self.jogador_y + dy

        if self.esta_bloqueado(novo_x, novo_y):
            print("Tem uma parede aí!")
            return False

        inimigo = self.inimigo_em(novo_x, novo_y)
        if inimigo:
            print("Tem um inimigo no caminho!")  # A batalha virá depois
            return False

        self.jogador_x, self.jogador_y = novo_x, novo_y
        return True

    def vagar_inimigos(self):
        for inimigo in self.inimigos:
            # cima, baixo, esquerda, direita ou parado
            dx, dy = random.choice([(0, -1), (0, 1), (-1, 0), (1, 0), (0, 0)])
            nx, ny = inimigo[0] + dx, inimigo[1] + dy
            if not self.esta_bloqueado(nx, ny) and (nx, ny) != (self.jogador_x, self.jogador_y):
                if not self.inimigo_em(nx, ny):
                    inimigo[0], inimigo[1] = nx, ny

    def renderizar(self):
        # Desenho do mapa no terminal
        for y, linha in enumerate(self.grade):
            texto_linha = ""
            for x, celula in enumerate(linha):
                if (x, y) == (self.jogador_x, self.jogador_y):
                    texto_linha += ICONE_JOGADOR
                elif self.inimigo_em(x, y):
                    texto_linha += 'E'
                else:
                    texto_linha += celula
            print("|" + texto_linha + "|")
        print("Movimento: W (cima) / S (baixo) / A (esquerda) / D (direita) / Q (sair)")
