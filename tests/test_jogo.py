"""Testes da classe Jogo, sem iniciar a janela Pygame."""

from grafico.jogo import Jogo
from persistência_De_Dados import persistencia_de_dados as dados


def test_nova_partida_e_jogada_do_humano(tmp_path, monkeypatch):
    """Verifica o estado inicial e a jogada do jogador."""
    monkeypatch.setattr(dados, "FICHEIRO_DADOS", tmp_path / "partidas.json")
    jogo = Jogo()
    assert jogo.tabuleiro == [" "] * 9
    jogo.jogar_humano(4, 100)
    assert jogo.tabuleiro[4] == "X"
    assert jogo.vez_pc
    jogo.jogar_humano(0, 101)  # Não pode jogar outra vez antes do PC
    assert jogo.tabuleiro[0] == " "


def test_computador_responde_na_altura_certa(tmp_path, monkeypatch):
    """Verifica que o computador joga apenas após o tempo de espera."""
    monkeypatch.setattr(dados, "FICHEIRO_DADOS", tmp_path / "partidas.json")
    jogo = Jogo()
    jogo.jogar_humano(4, 100)
    jogo.atualizar(500)  # Ainda não passaram 460 milissegundos
    assert jogo.tabuleiro.count("O") == 0
    jogo.atualizar(560)
    assert jogo.tabuleiro.count("O") == 1
    assert not jogo.vez_pc


def test_repor_estatisticas_preserva_dificuldade(tmp_path, monkeypatch):
    """
    Verifica que repor as estatísticas preserva a dificuldade escolhida.
    """
    monkeypatch.setattr(dados, "FICHEIRO_DADOS", tmp_path / "partidas.json")
    dados.guardar_partida("humano", "medio")
    dados.guardar_preferencia("medio")
    jogo = Jogo()
    assert jogo.estatisticas["total"] == 1
    assert jogo.dificuldade == "medio"
    assert jogo.repor_estatisticas()
    assert jogo.estatisticas["total"] == 0
    assert dados.carregar_dados()["preferencias"]["dificuldade"] == "medio"
