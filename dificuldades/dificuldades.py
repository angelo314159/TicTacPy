import random

from regras_e_tabuleiro.regras_e_tabuleiro import (
    obter_posicoes_livres,
    verificar_vencedor,
)


def jogada_aleatoria(tabuleiro):
    """Devolve uma jogada aleatória entre as casas livres."""
    livres = obter_posicoes_livres(tabuleiro)
    if livres:
        return random.choice(livres)
    return None


def procurar_jogada_vencedora(tabuleiro, simbolo):
    """Devolve uma casa onde o símbolo faz três em linha, se existir."""
    for posicao in obter_posicoes_livres(tabuleiro):
        tabuleiro[posicao] = simbolo  # Experimenta a jogada
        venceu = verificar_vencedor(tabuleiro) == simbolo
        tabuleiro[posicao] = " "  # Desfaz a experiência
        if venceu:
            return posicao
    return None


def jogada_estrategica(tabuleiro, simbolo_pc="O", simbolo_humano="X"):
    """
    Escolhe a jogada média por prioridades, evitando ameaças de garfo.
    """
    livres = obter_posicoes_livres(tabuleiro)
    if not livres:
        return None

    # Ganha imediatamente antes de considerar qualquer outra prioridade.
    posicao = procurar_jogada_vencedora(tabuleiro, simbolo_pc)
    if posicao is not None:
        return posicao

    # Se não puder ganhar, impede uma vitória imediata do adversário.
    posicao = procurar_jogada_vencedora(tabuleiro, simbolo_humano)
    if posicao is not None:
        return posicao

    # O centro pertence a mais linhas de vitória do que qualquer outra
    # casa.
    if 4 in livres:
        return 4

    # Contra dois cantos opostos, jogar num lado impede o garfo do
    # adversário.
    cantos_opostos_jogador = ((0, 8), (2, 6))
    tem_cantos_opostos = False
    for a, b in cantos_opostos_jogador:
        if tabuleiro[a] == tabuleiro[b] == simbolo_humano:
            tem_cantos_opostos = True
            break
    if tabuleiro[4] == simbolo_pc and tem_cantos_opostos:
        lados_livres = []
        for posicao in (1, 3, 5, 7):
            if posicao in livres:
                lados_livres.append(posicao)
        if lados_livres:
            return random.choice(lados_livres)

    # Depois de defender o garfo, procura o canto oposto ao do
    # adversário.
    cantos_opostos = [(0, 8), (2, 6), (6, 2), (8, 0)]
    for canto_jogador, canto_oposto in cantos_opostos:
        if (
            tabuleiro[canto_jogador] == simbolo_humano
            and canto_oposto in livres
        ):
            return canto_oposto

    # Sem ameaças imediatas, prefere um canto; por fim, escolhe outra
    # casa livre.
    cantos_livres = []
    for posicao in (0, 2, 6, 8):
        if posicao in livres:
            cantos_livres.append(posicao)
    if cantos_livres:
        return random.choice(cantos_livres)

    return random.choice(livres)


def escolher_jogada(
    tabuleiro, dificuldade, simbolo_pc="O", simbolo_humano="X"
):
    """Escolhe a jogada do computador com base na dificuldade."""
    if dificuldade == "facil":
        return jogada_aleatoria(tabuleiro)
    return jogada_estrategica(tabuleiro, simbolo_pc, simbolo_humano)
