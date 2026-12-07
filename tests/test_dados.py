"""
Testes JSON num ficheiro temporário (sem apagar dados verdadeiros).
"""

import json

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
    assert resultado == {
        "total": 3,
        "vitorias": 1,
        "derrotas": 1,
        "empates": 1,
    }
    assert ficheiro_teste.exists()


def test_estatisticas_ignoram_entradas_invalidas(tmp_path, monkeypatch):
    """Conta as partidas válidas sem modificar o ficheiro."""
    ficheiro_teste = tmp_path / "dados.json"
    monkeypatch.setattr(dados, "FICHEIRO_DADOS", ficheiro_teste)
    historico = [
        {"vencedor": "humano", "dificuldade": "facil"},
        None,
        {"vencedor": "computador", "dificuldade": "medio"},
        42,
        {"vencedor": "empate", "dificuldade": "facil"},
    ]
    conteudo = json.dumps({"historico": historico})
    ficheiro_teste.write_text(conteudo, encoding="utf-8")

    assert dados.obter_estatisticas() == {
        "total": 3,
        "vitorias": 1,
        "derrotas": 1,
        "empates": 1,
    }
    assert ficheiro_teste.read_text(encoding="utf-8") == conteudo


def test_estatisticas_com_historico_so_com_entradas_invalidas(
    tmp_path, monkeypatch
):
    """Devolve estatísticas a zero quando não há partidas válidas."""
    ficheiro_teste = tmp_path / "dados.json"
    monkeypatch.setattr(dados, "FICHEIRO_DADOS", ficheiro_teste)
    ficheiro_teste.write_text('{"historico": [null, 42]}', encoding="utf-8")

    assert dados.obter_estatisticas() == {
        "total": 0,
        "vitorias": 0,
        "derrotas": 0,
        "empates": 0,
    }


def test_guardar_preferencia(tmp_path, monkeypatch):
    """Verifica que a dificuldade escolhida fica guardada."""
    monkeypatch.setattr(dados, "FICHEIRO_DADOS", tmp_path / "dados.json")
    dados.guardar_preferencia("medio")
    assert dados.carregar_dados()["preferencias"]["dificuldade"] == "medio"
