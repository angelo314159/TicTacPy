"""Interface do TicTacPy: janela, eventos, menus e tabuleiro."""

import pygame

from grafico.botoes import Botao, BotaoNeon
from grafico.jogo import Jogo
from grafico.desenho import (
    LARGURA, ALTURA, FPS, PAINEL_CLARO, BRANCO, SUAVE, CIANO,
    ROSA, ROXO, VERDE, gradiente, texto, caixa, brilho,
    desenhar_x, desenhar_o, casa_retangulo, indice_clicado,
    centro_casa, linha_vencedora, barra_estado, painel_estatisticas,
)


class Interface:
    """Coordena a janela, os eventos do rato e o desenho no ecrã."""

    def __init__(self):
        """
        Inicializa a janela, o estado do jogo e os botões da interface.
        """
        pygame.init()
        pygame.display.set_caption("TicTacPy | Neon Edition — v0.3")
        self.janela = pygame.display.set_mode((LARGURA, ALTURA))
        self.relogio = pygame.time.Clock()
        self.jogo = Jogo()
        self.estado = "menu"
        self.ativo = True
        self.jogar = BotaoNeon(378, 342, 295, 64, "COMEÇAR A JOGAR")
        self.sair = Botao(378, 420, 295, 60, "SAIR")
        self.novo = BotaoNeon(86, 628, 220, 52, "NOVA PARTIDA")
        self.menu = Botao(330, 628, 220, 52, "MENU PRINCIPAL")
        self.repor = Botao(646, 628, 320, 52, "REPOR ESTATÍSTICAS")
        self.confirmar_reposicao = False
        self.erro_reposicao = ""
        self.cancelar_reset = Botao(273, 419, 222, 54, "CANCELAR")
        self.confirmar_reset = BotaoNeon(
            517, 419, 268, 54, "APAGAR HISTÓRICO", ROSA
        )
        self.facil = Botao(646, 511, 145, 52, "FÁCIL")
        self.medio = Botao(806, 511, 145, 52, "MÉDIO")

    def tratar_clique(self, posicao, momento):
        """Executa a ação associada ao botão ou à casa clicada."""
        # Enquanto a confirmação está aberta, não se pode jogar
        # nem mudar de ecrã.
        if self.confirmar_reposicao:
            if self.cancelar_reset.foi_clicado(posicao):
                self.confirmar_reposicao = False
            elif self.confirmar_reset.foi_clicado(posicao):
                if self.jogo.repor_estatisticas():
                    self.confirmar_reposicao = False
                else:
                    self.erro_reposicao = (
                        "Erro: não foi possível guardar o ficheiro JSON."
                    )
            return

        if self.estado == "menu":
            if self.jogar.foi_clicado(posicao):
                self.jogo.nova_partida()
                self.estado = "jogo"
            elif self.sair.foi_clicado(posicao):
                self.ativo = False
            return

        if self.novo.foi_clicado(posicao):
            self.jogo.nova_partida()
        elif self.menu.foi_clicado(posicao):
            self.estado = "menu"
        elif self.facil.foi_clicado(posicao):
            self.jogo.mudar_dificuldade("facil")
        elif self.medio.foi_clicado(posicao):
            self.jogo.mudar_dificuldade("medio")
        elif self.repor.foi_clicado(posicao):
            self.erro_reposicao = ""
            self.confirmar_reposicao = True
        else:
            self.jogo.jogar_humano(indice_clicado(posicao), momento)

    def tratar_eventos(self, momento):
        """Processa os eventos da janela, do teclado e do rato."""
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                self.ativo = False
            elif (
                evento.type == pygame.KEYDOWN
                and evento.key == pygame.K_ESCAPE
            ):
                if self.confirmar_reposicao:
                    self.confirmar_reposicao = False
                elif self.estado == "jogo":
                    self.estado = "menu"
                else:
                    self.ativo = False
            elif evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                self.tratar_clique(evento.pos, momento)

    def desenhar_menu(self, rato):
        """Desenha o menu principal e os respetivos botões."""
        brilho(self.janela, (522, 260), CIANO, 190)
        texto(self.janela, "O JOGO DO GALO", 20, SUAVE, 525, 188,
              centro=True, negrito=True)
        texto(self.janela, "COM UM NOVO BRILHO", 34, BRANCO, 525, 252,
              centro=True, negrito=True)
        texto(self.janela, "Desafia o computador e conquista três em linha.",
              17, SUAVE, 525, 298, centro=True)
        self.jogar.desenhar(self.janela, rato)
        self.sair.desenhar(self.janela, rato)
        texto(self.janela, "Versão 0.3", 14, SUAVE, 525, 613, centro=True)

    def desenhar_jogo(self, rato, momento):
        """
        Desenha o tabuleiro, o estado da partida e as estatísticas.
        """
        jogo = self.jogo
        barra_estado(self.janela, jogo.tabuleiro, jogo.resultado,
                     jogo.vez_pc, jogo.dificuldade)
        for indice in range(9):
            area = casa_retangulo(indice)
            sobre = (
                area.collidepoint(rato)
                and jogo.tabuleiro[indice] == " "
                and not jogo.vez_pc
                and jogo.resultado is None
            )
            fundo = (28, 54, 80) if sobre else PAINEL_CLARO
            borda = CIANO if sobre else (52, 74, 109)
            caixa(self.janela, area, fundo, borda, 18)
            if sobre:
                brilho(self.janela, area.center, CIANO, 58)
            simbolo = jogo.tabuleiro[indice]
            if simbolo != " ":
                progresso = min(
                    1.0, max(0.0, (momento - jogo.hora_animacao[indice]) / 200)
                )
                if simbolo == "X":
                    desenhar_x(self.janela, area.center, CIANO, progresso)
                else:
                    desenhar_o(self.janela, area.center, ROSA, progresso)

        if jogo.resultado in ("X", "O"):
            linha = linha_vencedora(jogo.tabuleiro)
            if linha is not None:
                inicio = centro_casa(linha[0])
                fim = centro_casa(linha[1])
                progresso = min(1.0, (momento - jogo.hora_fim) / 650)
                destino = (int(inicio[0] + (fim[0] - inicio[0]) * progresso),
                           int(inicio[1] + (fim[1] - inicio[1]) * progresso))
                cor = VERDE if jogo.resultado == "X" else ROSA
                pygame.draw.line(self.janela, cor, inicio, destino, 7)

        painel_estatisticas(self.janela, jogo.estatisticas)
        self.facil.desenhar(self.janela, rato, jogo.dificuldade == "facil")
        self.medio.desenhar(self.janela, rato, jogo.dificuldade == "medio")
        self.novo.desenhar(self.janela, rato)
        self.menu.desenhar(self.janela, rato)
        self.repor.desenhar(self.janela, rato)
        # A última linha do tabuleiro acaba em y=584: legenda
        # totalmente por baixo.
        texto(self.janela, "X = Jogador    O = Computador", 14, SUAVE, 95, 595)

    def desenhar_confirmacao(self, rato):
        """Pede confirmação antes de apagar o histórico de partidas."""
        sombra = pygame.Surface((LARGURA, ALTURA), pygame.SRCALPHA)
        sombra.fill((3, 7, 18, 200))
        self.janela.blit(sombra, (0, 0))
        caixa(self.janela, pygame.Rect(200, 190, 650, 310),
              (17, 26, 48), (103, 85, 125), 23)
        texto(self.janela, "REPOR ESTATÍSTICAS?", 28, BRANCO,
              237, 228, negrito=True)
        texto(self.janela, "Todas as partidas registadas serão apagadas.",
              18, BRANCO, 237, 294)
        texto(self.janela, "As vitórias, derrotas e empates ficam a zero.",
              16, SUAVE, 237, 327)
        texto(
            self.janela, "A dificuldade mantém-se e começa uma nova partida.",
            15, SUAVE, 237, 356,
        )
        if self.erro_reposicao:
            texto(self.janela, self.erro_reposicao, 14, ROSA, 237, 393)
        self.cancelar_reset.desenhar(self.janela, rato)
        self.confirmar_reset.desenhar(self.janela, rato)

    def executar(self):
        """
        Executa o ciclo principal da interface até o utilizador sair.
        """
        while self.ativo:
            momento = pygame.time.get_ticks()
            rato = pygame.mouse.get_pos()
            self.tratar_eventos(momento)
            if self.estado == "jogo":
                self.jogo.atualizar(momento)
            gradiente(self.janela)
            texto(self.janela, "TicTacPy", 43, BRANCO, 74, 25, negrito=True)
            texto(self.janela, "NEON EDITION / SPRINT 3", 13, CIANO,
                  322, 49, negrito=True)
            pygame.draw.line(self.janela, (42, 62, 96), (70, 85), (980, 85), 1)
            if self.estado == "menu":
                self.desenhar_menu(rato)
            else:
                self.desenhar_jogo(rato, momento)
            if self.confirmar_reposicao:
                self.desenhar_confirmacao(rato)
            pygame.display.flip()
            self.relogio.tick(FPS)
        pygame.quit()
