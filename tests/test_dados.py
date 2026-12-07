"""Testes JSON num ficheiro temporário (sem apagar dados verdadeiros)."""

from persistência_De_Dados import persistencia_de_dados as dados


def test_historico_e_estatisticas(tmp_path, monkeypatch):
    """Verifica o registo de partidas e o cálculo das estatísticas."""
    ficheiro_teste = tmp_path / "dados_teste.json"
    monkeypatch.setattr(dados, "FICHEIRO_DADOS", ficheiro_teste)

    assert dados.obter_estatisticas()["total"] == 0
    dados.guardar_partida("humano", "facil")
    dados.guardar_partida("computador", "medio")
    dados.guardar_partida("empate", "facil")

    resultado = dados.obter_estatisticas()
    assert resultado == {"total": 3, "vitorias": 1, "derrotas": 1, "empates": 1}
    assert ficheiro_teste.exists()


def test_guardar_preferencia(tmp_path, monkeypatch):
    """Verifica que a dificuldade escolhida fica guardada."""
    monkeypatch.setattr(dados, "FICHEIRO_DADOS", tmp_path / "dados.json")
    dados.guardar_preferencia("medio")
    assert dados.carregar_dados()["preferencias"]["dificuldade"] == "medio"
