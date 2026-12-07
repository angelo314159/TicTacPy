"""Botões com programação orientada a objetos e herança."""

import pygame

from grafico.desenho import PAINEL_CLARO, BRANCO, CIANO, caixa, texto, brilho


class Botao:
    """Botão com posição, legenda e métodos de desenho/clique."""

    def __init__(self, x, y, largura, altura, legenda):
        """Define a área e o texto apresentado no botão."""
        self.area = pygame.Rect(x, y, largura, altura)
        self.legenda = legenda

    def foi_clicado(self, posicao):
        """Indica se a posição do rato está dentro do botão."""
        return self.area.collidepoint(posicao)

    def desenhar(self, superficie, rato, selecionado=False):
        """Desenha o botão e realça-o quando o rato passa por cima."""
        sobre = self.area.collidepoint(rato)
        fundo = (33, 75, 96) if sobre else PAINEL_CLARO
        borda = CIANO if sobre or selecionado else (49, 69, 102)
        caixa(superficie, self.area, fundo, borda, 14)
        texto(
            superficie, self.legenda, 18, BRANCO,
            self.area.centerx, self.area.centery,
            centro=True, negrito=True,
        )


class BotaoNeon(Botao):
    """
    Herda Botao, acrescenta uma cor de contorno e um efeito luminoso.
    """

    def __init__(self, x, y, largura, altura, legenda, cor=CIANO):
        """Inicializa o botão base e define a cor do efeito néon."""
        super().__init__(x, y, largura, altura, legenda)
        self.cor = cor

    def desenhar(self, superficie, rato, selecionado=False):
        """Desenha o botão normal e acrescenta o brilho néon."""
        # O brilho é desenhado primeiro para não tapar o texto do botão.
        if self.area.collidepoint(rato):
            brilho(superficie, self.area.center, self.cor, 60)
        super().desenhar(superficie, rato, selecionado)
        pygame.draw.rect(superficie, self.cor, self.area, 2, border_radius=14)
