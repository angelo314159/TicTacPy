"""Testes das regras do Jogo do Galo."""

from regras_e_tabuleiro.regras_e_tabuleiro import (
    criar_tabuleiro, validar_jogada, aplicar_jogada,
    obter_posicoes_livres, verificar_vencedor,
)


def test_tabuleiro_inicial():
    """Verifica que o tabuleiro é criado com nove casas vazias."""
    assert criar_tabuleiro() == [" "] * 9


def test_jogada_valida_e_casa_ocupada():
    """Verifica a validação e aplicação de jogadas numa casa."""
    tabuleiro = criar_tabuleiro()
    assert validar_jogada(tabuleiro, 4)
    assert aplicar_jogada(tabuleiro, 4, "X")
    assert not aplicar_jogada(tabuleiro, 4, "O")
    assert tabuleiro[4] == "X"


def test_limites_do_tabuleiro():
    """Verifica que posições fora do tabuleiro são rejeitadas."""
    tabuleiro = criar_tabuleiro()
    assert not validar_jogada(tabuleiro, -1)
    assert not validar_jogada(tabuleiro, 9)


def test_vitoria_horizontal_e_diagonal():
    """
    Verifica a deteção de vitórias em linhas horizontais e diagonais.
    """
    assert verificar_vencedor(
        ["X", "X", "X", " ", "O", " ", "O", " ", " "]
    ) == "X"
    assert verificar_vencedor(
        ["O", "X", "X", "X", "O", " ", " ", " ", "O"]
    ) == "O"


def test_empate():
    """Verifica a deteção de empate quando o tabuleiro está completo."""
    tabuleiro = ["X", "O", "X", "X", "O", "O", "O", "X", "X"]
    assert verificar_vencedor(tabuleiro) == "empate"


def test_posicoes_livres():
    """Verifica que são devolvidos os índices das casas vazias."""
    tabuleiro = ["X", " ", "O", " ", " ", "X", "O", "X", " "]
    assert obter_posicoes_livres(tabuleiro) == [1, 3, 4, 8]
