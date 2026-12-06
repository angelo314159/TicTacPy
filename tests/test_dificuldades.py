"""Testes das dificuldades já existentes no Sprint 2."""

from dificuldades.dificuldades import escolher_jogada, procurar_jogada_vencedora


def test_facil_escolhe_casa_livre():
    tabuleiro = ["X", "O", "X", "O", "X", " ", "O", "X", " "]
    assert escolher_jogada(tabuleiro, "facil") in (5, 8)


def test_medio_joga_para_ganhar():
    tabuleiro = ["O", "O", " ", "X", "X", " ", " ", " ", " "]
    assert escolher_jogada(tabuleiro, "medio") == 2


def test_medio_bloqueia_adversario():
    tabuleiro = ["X", "X", " ", "O", " ", " ", " ", "O", " "]
    assert escolher_jogada(tabuleiro, "medio") == 2


def test_medio_ocupa_centro():
    tabuleiro = ["X", " ", " ", " ", " ", " ", " ", " ", " "]
    assert escolher_jogada(tabuleiro, "medio") == 4


def test_tabuleiro_sem_espaco():
    tabuleiro = ["X", "O", "X", "X", "O", "O", "O", "X", "X"]
    assert escolher_jogada(tabuleiro, "facil") is None
    assert escolher_jogada(tabuleiro, "medio") is None


def test_procura_vitoria_nao_altera_tabuleiro():
    tabuleiro = ["O", "O", " ", "X", "X", " ", " ", " ", " "]
    anterior = tabuleiro.copy()
    assert procurar_jogada_vencedora(tabuleiro, "O") == 2
    assert tabuleiro == anterior
