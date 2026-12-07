"""
Estado da partida. Reutiliza as funções originais de regras,
IA e JSON.
"""

from regras_e_tabuleiro.regras_e_tabuleiro import (
    criar_tabuleiro,
    aplicar_jogada,
    verificar_vencedor,
)
from dificuldades.dificuldades import escolher_jogada
from persistência_De_Dados.persistencia_de_dados import (
    carregar_dados,
    guardar_dados,
    guardar_partida,
    guardar_preferencia,
    obter_estatisticas,
)


class Jogo:
    """
    Concentra o estado e as regras da partida sem duplicar os
    módulos existentes.
    """

    def __init__(self):
        """Carrega as preferências e prepara uma nova partida."""
        dados = carregar_dados()
        self.dificuldade = dados.get("preferencias", {}).get(
            "dificuldade", "facil"
        )
        if self.dificuldade not in ("facil", "medio"):
            self.dificuldade = "facil"
        self.estatisticas = obter_estatisticas()
        self.nova_partida()

    def nova_partida(self):
        """
        Repõe o tabuleiro e os marcadores para iniciar uma partida.
        """
        self.tabuleiro = criar_tabuleiro()
        self.resultado = None
        self.vez_pc = False
        self.hora_pc = 0
        self.hora_animacao = [0] * 9
        self.hora_fim = 0

    def repor_estatisticas(self):
        """
        Apaga o histórico JSON, preserva a dificuldade e inicia
        nova partida.
        """
        dados = carregar_dados()
        dados["historico"] = []
        if not guardar_dados(dados):
            return False
        self.estatisticas = obter_estatisticas()
        self.nova_partida()
        return True

    def mudar_dificuldade(self, dificuldade):
        """Guarda uma dificuldade válida e inicia uma nova partida."""
        if (
            dificuldade in ("facil", "medio")
            and dificuldade != self.dificuldade
        ):
            self.dificuldade = dificuldade
            guardar_preferencia(dificuldade)
            self.nova_partida()

    def verificar_fim(self, momento):
        """Regista o resultado da partida quando esta termina."""
        # O resultado só é guardado uma vez, no momento em que a
        # partida termina.
        if self.resultado is not None:
            return
        self.resultado = verificar_vencedor(self.tabuleiro)
        if self.resultado is None:
            return
        nomes = {"X": "humano", "O": "computador", "empate": "empate"}
        guardar_partida(nomes[self.resultado], self.dificuldade)
        self.estatisticas = obter_estatisticas()
        self.hora_fim = momento

    def jogar_humano(self, indice, momento):
        """
        Aplica uma jogada válida do jogador e agenda a resposta do
        computador.
        """
        if self.resultado is not None or self.vez_pc or indice is None:
            return
        if aplicar_jogada(self.tabuleiro, indice, "X"):
            self.hora_animacao[indice] = momento
            self.verificar_fim(momento)
            if self.resultado is None:
                self.vez_pc = True
                self.hora_pc = momento + 460

    def atualizar(self, momento):
        """Executa a jogada do computador quando chega a sua vez."""
        if (
            not self.vez_pc
            or self.resultado is not None
            or momento < self.hora_pc
        ):
            return
        indice = escolher_jogada(self.tabuleiro, self.dificuldade, "O", "X")
        if indice is not None and aplicar_jogada(self.tabuleiro, indice, "O"):
            self.hora_animacao[indice] = momento
        self.vez_pc = False
        self.verificar_fim(momento)
