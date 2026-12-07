"""Testes das dificuldades já existentes no Sprint 2."""

from dificuldades.dificuldades import escolher_jogada, procurar_jogada_vencedora


def test_facil_escolhe_casa_livre():
    """Verifica que a dificuldade fácil escolhe uma casa desocupada."""
    tabuleiro = ["X", "O", "X", "O", "X", " ", "O", "X", " "]
    assert escolher_jogada(tabuleiro, "facil") in (5, 8)


def test_medio_joga_para_ganhar():
    """Verifica que a dificuldade média aproveita uma vitória possível."""
    tabuleiro = ["O", "O", " ", "X", "X", " ", " ", " ", " "]
    assert escolher_jogada(tabuleiro, "medio") == 2


def test_medio_bloqueia_adversario():
    """Verifica que a dificuldade média bloqueia uma vitória adversária."""
    tabuleiro = ["X", "X", " ", "O", " ", " ", " ", "O", " "]
    assert escolher_jogada(tabuleiro, "medio") == 2


def test_medio_ocupa_centro():
    """Verifica que a dificuldade média ocupa o centro quando disponível."""
    tabuleiro = ["X", " ", " ", " ", " ", " ", " ", " ", " "]
    assert escolher_jogada(tabuleiro, "medio") == 4


def test_tabuleiro_sem_espaco():
    """Verifica que nenhuma dificuldade joga num tabuleiro sem casas livres."""
    tabuleiro = ["X", "O", "X", "X", "O", "O", "O", "X", "X"]
    assert escolher_jogada(tabuleiro, "facil") is None
    assert escolher_jogada(tabuleiro, "medio") is None


def test_procura_vitoria_nao_altera_tabuleiro():
    """Verifica que procurar uma vitória não altera o tabuleiro."""
    tabuleiro = ["O", "O", " ", "X", "X", " ", " ", " ", " "]
    anterior = tabuleiro.copy()
    assert procurar_jogada_vencedora(tabuleiro, "O") == 2
    assert tabuleiro == anterior
