"""Funções de desenho e cores da interface Pygame (Sprint 3).

A lógica das jogadas continua nos módulos originais do Sprint 2.
"""

import math

import pygame

from regras_e_tabuleiro.regras_e_tabuleiro import LINHAS_VITORIA

LARGURA, ALTURA = 1050, 700
FPS = 60
PAINEL = (16, 25, 47)
PAINEL_CLARO = (22, 35, 61)
BRANCO = (235, 244, 255)
SUAVE = (140, 159, 191)
CIANO = (80, 235, 249)
ROSA = (250, 96, 188)
ROXO = (142, 113, 250)
VERDE = (105, 235, 166)

TAB_X, TAB_Y, LADO, ESPACO = 82, 176, 128, 12

_fontes = {}  # Guarda as fontes já criadas.


def fonte(tamanho, negrito=False):
    """Escolhe uma fonte que já esteja instalada no computador."""
    chave = (tamanho, negrito)
    if chave not in _fontes:
        _fontes[chave] = pygame.font.SysFont("segoeui", tamanho, bold=negrito)
    return _fontes[chave]


def texto(
    superficie, mensagem, tamanho, cor, x, y, centro=False, negrito=False
):
    """Escreve uma mensagem na superfície, na posição indicada."""
    imagem = fonte(tamanho, negrito).render(str(mensagem), True, cor)
    retangulo = imagem.get_rect()
    if centro:
        retangulo.center = (x, y)
    else:
        retangulo.topleft = (x, y)
    superficie.blit(imagem, retangulo)


def caixa(superficie, retangulo, cor, contorno=None, raio=20):
    """Desenha uma caixa arredondada com contorno opcional."""
    pygame.draw.rect(superficie, cor, retangulo, border_radius=raio)
    if contorno is not None:
        pygame.draw.rect(
            superficie, contorno, retangulo, width=1, border_radius=raio
        )


def brilho(superficie, centro, cor, raio):
    """Efeito neon com círculos transparentes, sem imagens externas."""
    tamanho = raio * 2 + 20
    camada = pygame.Surface((tamanho, tamanho), pygame.SRCALPHA)
    for escala, alfa in ((1.0, 10), (0.72, 15), (0.46, 22)):
        pygame.draw.circle(
            camada, (*cor, alfa), (tamanho // 2, tamanho // 2),
            int(raio * escala),
        )
    superficie.blit(
        camada, (centro[0] - tamanho // 2, centro[1] - tamanho // 2)
    )


def gradiente(superficie):
    """Desenha o fundo da janela com gradiente e efeitos decorativos."""
    for y in range(ALTURA):
        n = y / ALTURA
        cor = (int(8 + 5 * n), int(13 + 8 * n), int(30 + 15 * n))
        pygame.draw.line(superficie, cor, (0, y), (LARGURA, y))
    brilho(superficie, (170, 140), CIANO, 235)
    brilho(superficie, (895, 570), ROXO, 275)
    # Pequenos pontos decorativos, sempre nas mesmas posições.
    for i in range(30):
        x = (i * 193 + 70) % LARGURA
        y = (i * 97 + 33) % ALTURA
        pygame.draw.circle(superficie, (42, 63, 94), (x, y), 1)


def desenhar_x(superficie, centro, cor, progresso):
    """Desenha um X com animação de aparecimento."""
    cx, cy = centro
    r = 32 * progresso
    pygame.draw.line(superficie, cor, (cx - r, cy - r), (cx + r, cy + r), 9)
    pygame.draw.line(superficie, cor, (cx + r, cy - r), (cx - r, cy + r), 9)


def desenhar_o(superficie, centro, cor, progresso):
    """Desenha um O progressivamente, formando um arco."""
    if progresso > 0:
        pygame.draw.arc(
            superficie, cor, (centro[0] - 34, centro[1] - 34, 68, 68),
            0, 2 * math.pi * min(progresso, 0.999), 9,
        )


def casa_retangulo(indice):
    """Devolve o retângulo correspondente a uma casa do tabuleiro."""
    linha, coluna = divmod(indice, 3)
    return pygame.Rect(
        TAB_X + coluna * (LADO + ESPACO),
        TAB_Y + linha * (LADO + ESPACO), LADO, LADO,
    )


def indice_clicado(pos):
    """
    Devolve o índice da casa clicada ou None se for fora do tabuleiro.
    """
    for indice in range(9):
        if casa_retangulo(indice).collidepoint(pos):
            return indice
    return None


def linha_vencedora(tabuleiro):
    """Devolve os extremos de uma linha vencedora, se existir."""
    for a, b, c in LINHAS_VITORIA:
        if (
            tabuleiro[a] != " "
            and tabuleiro[a] == tabuleiro[b] == tabuleiro[c]
        ):
            return a, c
    return None


def centro_casa(indice):
    """Devolve as coordenadas do centro de uma casa do tabuleiro."""
    return casa_retangulo(indice).center


def barra_estado(superficie, tabuleiro, resultado, vez_pc, dificuldade):
    """Mostra o estado da partida e a dificuldade selecionada."""
    caixa(superficie, pygame.Rect(73, 99, 505, 56), PAINEL, (43, 62, 92), 15)
    if resultado == "X":
        mensagem, cor = "GANHASTE!", VERDE
    elif resultado == "O":
        mensagem, cor = "O COMPUTADOR GANHOU", ROSA
    elif resultado == "empate":
        mensagem, cor = "EMPATE", ROXO
    elif vez_pc:
        mensagem, cor = "O computador está a pensar...", ROSA
    else:
        mensagem, cor = "A tua vez — escolhe uma casa", CIANO
    pygame.draw.circle(superficie, cor, (96, 127), 6)
    texto(superficie, mensagem, 18, BRANCO, 113, 116, negrito=True)
    texto(superficie, "NÍVEL " + dificuldade.upper(), 13, SUAVE, 475, 119)


def painel_estatisticas(superficie, estatisticas):
    """
    Apresenta estatísticas; os botões são desenhados pela classe
    Interface.
    """
    caixa(
        superficie, pygame.Rect(623, 100, 353, 493), PAINEL, (50, 70, 108), 24
    )
    texto(superficie, "PAINEL DE JOGO", 17, SUAVE, 650, 129, negrito=True)
    texto(superficie, "JOGADOR", 15, CIANO, 650, 188, negrito=True)
    texto(superficie, "X", 48, CIANO, 650, 204, negrito=True)
    texto(superficie, "vs", 21, SUAVE, 782, 222)
    texto(superficie, "O", 48, ROSA, 885, 204, negrito=True)
    texto(superficie, "COMPUTADOR", 15, ROSA, 852, 188, negrito=True)
    pygame.draw.line(superficie, (48, 69, 105), (646, 277), (954, 277), 1)

    cartas = [
        ("VITÓRIAS", estatisticas["vitorias"], CIANO),
        ("EMPATES", estatisticas["empates"], ROXO),
        ("DERROTAS", estatisticas["derrotas"], ROSA),
    ]
    for numero, (rotulo, valor, cor) in enumerate(cartas):
        x = 647 + numero * 106
        caixa(superficie, pygame.Rect(x, 302, 97, 106), PAINEL_CLARO,
              (49, 68, 98), 14)
        texto(superficie, valor, 34, cor, x + 48, 337,
              centro=True, negrito=True)
        texto(superficie, rotulo, 11, SUAVE, x + 48, 384,
              centro=True, negrito=True)
    texto(superficie, "TOTAL DE PARTIDAS: " + str(estatisticas["total"]),
          15, SUAVE, 654, 437)
    texto(superficie, "DIFICULDADE", 13, SUAVE, 654, 480, negrito=True)
