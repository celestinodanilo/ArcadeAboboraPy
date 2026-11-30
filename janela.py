# Parte visual do jogo: desenha o mundo e lê o teclado.

import arcade

from ArcadeAboboraPy.config import (
    TAMANHO_TILE,
    ESCALA,
    INTERVALO_MOVIMENTO_INIMIGO,
    CAMINHO_PAREDE,
    CAMINHO_CHAO,
    CAMINHO_JOGADOR_IDLE,
    CAMINHO_INIMIGO_PARADO,
)
from ArcadeAboboraPy.mundo import Mundo


class JanelaJogo(arcade.Window):

    def __init__(self):
        super().__init__(640, 480, "RPG do Tripulante")
        self.mundo = Mundo()
        self.tempo_desde_ultimo_passo_inimigo = 0.0

        self.sprites_cenario = arcade.SpriteList()
        self.sprites_jogador = arcade.SpriteList()
        self.montar_cenario()
        self.montar_personagens()

    # ---------- Conversão matriz -> tela ----------

    def para_tela_x(self, x):
        return x * TAMANHO_TILE + TAMANHO_TILE / 2

    def para_tela_y(self, y):
        num_linhas = len(self.mundo.grade)
        return (num_linhas - 1 - y) * TAMANHO_TILE + TAMANHO_TILE / 2

    def atualizar_posicao_sprite(self, sprite, grade_x, grade_y):
        sprite.center_x = self.para_tela_x(grade_x)
        sprite.center_y = self.para_tela_y(grade_y)

    # ---------- Criação das sprites ----------

    def montar_cenario(self):
        for y, linha in enumerate(self.mundo.grade):
            for x, celula in enumerate(linha):
                caminho = CAMINHO_PAREDE if celula == 'B' else CAMINHO_CHAO
                sprite = arcade.Sprite(caminho, scale=ESCALA)
                self.atualizar_posicao_sprite(sprite, x, y)
                self.sprites_cenario.append(sprite)

    def montar_personagens(self):
        self.sprite_jogador = arcade.Sprite(CAMINHO_JOGADOR_IDLE, scale=ESCALA)
        self.atualizar_posicao_sprite(
            self.sprite_jogador, self.mundo.jogador_x, self.mundo.jogador_y
        )
        self.sprites_jogador.append(self.sprite_jogador)

        self.sprites_inimigos = arcade.SpriteList()
        for inimigo in self.mundo.inimigos:
            sprite = arcade.Sprite(CAMINHO_INIMIGO_PARADO, scale=ESCALA)
            self.atualizar_posicao_sprite(sprite, inimigo[0], inimigo[1])
            self.sprites_inimigos.append(sprite)

    # ---------- Eventos da Arcade ----------

    def on_draw(self):
        self.clear()
        self.sprites_cenario.draw()  # O cenário vem primeiro (fica no fundo)
        self.sprites_jogador.draw()
        self.sprites_inimigos.draw()

    def on_key_press(self, key, modifiers):
        moveu = False
        if key in (arcade.key.W, arcade.key.UP):
            moveu = self.mundo.mover_jogador(0, -1)
        elif key in (arcade.key.S, arcade.key.DOWN):
            moveu = self.mundo.mover_jogador(0, 1)
        elif key in (arcade.key.A, arcade.key.LEFT):
            moveu = self.mundo.mover_jogador(-1, 0)
        elif key in (arcade.key.D, arcade.key.RIGHT):
            moveu = self.mundo.mover_jogador(1, 0)
        elif key == arcade.key.Q or key == arcade.key.ESCAPE:
            arcade.close_window()
            return

        if moveu:
            self.atualizar_posicao_sprite(
                self.sprite_jogador, self.mundo.jogador_x, self.mundo.jogador_y
            )

    def on_update(self, delta_time):
        self.tempo_desde_ultimo_passo_inimigo += delta_time

        if self.tempo_desde_ultimo_passo_inimigo >= INTERVALO_MOVIMENTO_INIMIGO:
            self.mundo.vagar_inimigos()

            for i, inimigo in enumerate(self.mundo.inimigos):
                sprite = self.sprites_inimigos[i]
                self.atualizar_posicao_sprite(sprite, inimigo[0], inimigo[1])
            self.tempo_desde_ultimo_passo_inimigo = 0.0
