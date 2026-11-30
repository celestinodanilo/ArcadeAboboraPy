# Configurações do jogo: mapa, tamanhos, tempos e caminhos das imagens.

TAMANHO_TILE = 32                  # Tamanho do tile em pixels
ESCALA = 0.25                      # Tamanho das sprites
INTERVALO_MOVIMENTO_INIMIGO = 0.5  # Segundos entre os movimentos dos inimigos
DURACAO_FRAME_ANDANDO = 0.12       # Segundos entre os frames de caminhada
TEMPO_PARA_VOLTAR_AO_IDLE = 0.3    # Segundos parado até voltar ao idle

CAMINHO_PAREDE = "imagens_arcade/parede_tile.png"
CAMINHO_CHAO = "imagens_arcade/chao.png"
CAMINHO_JOGADOR_IDLE = "imagens_arcade/player/idle1.png"
CAMINHO_JOGADOR_UP = "imagens_arcade/player/up1.png"
CAMINHOS_JOGADOR_ANDANDO = [
    f"imagens_arcade/player/direita{i}.png"
    for i in range(1, 4)
]
CAMINHO_INIMIGO_PARADO = "imagens_arcade/inimigos/abobora/abobora1.png"
CAMINHO_INIMIGO_ANDANDO = "imagens_arcade/inimigos/abobora/abobora2.png"

ICONE_JOGADOR = "@"  # Usado só na versão de terminal

# B = parede | . = chão | E = inimigo | P = player
MAPA_TILES = [
    "BBBBBBBBBBBBBBBBBBBB",
    "B..................B",
    "B.....E............B",
    "B............B.....B",
    "B..BBBBB.....B.....B",
    "B...B........B.....B",
    "B...B..............B",
    "B...B.......BBB....B",
    "B..................B",
    "B.....BBBB.........B",
    "B.......E..........B",
    "B.............P....B",
    "B..................B",
    "B.....E............B",
    "BBBBBBBBBBBBBBBBBBBB",
]
