# TicTacPy — Casos de teste documentados

**Versão:** v0.3 — Sprint 3  
**Unidade curricular:** Fundamentos de Programação · 2026/2027  
**Data da execução:** 6 de dezembro de 2026  
**Ambiente observado:** Windows, Python 3.14.8, pytest 9.2.0

## 1. Objetivo

Verificar automaticamente funções essenciais do Jogo do Galo: regras, escolha de jogadas pelo computador, persistência de dados e gestão da partida. Estes testes não substituem a validação manual da interface Pygame.

## 2. Como executar

Abrir o terminal na pasta principal do TicTacPy e executar:

```powershell
py -m pip install pytest pytest-cov
py -m pytest -v
```

Para medir a cobertura dos módulos utilizados pela versão gráfica:

```powershell
py -m pytest -v --cov=regras_e_tabuleiro --cov=dificuldades --cov=persistência_De_Dados --cov=grafico --cov-report=term-missing
```

Os testes estão nos ficheiros `tests/test_regras.py`, `tests/test_dificuldades.py`, `tests/test_dados.py` e `tests/test_jogo.py`. Em cada caso, a função `assert` compara o resultado obtido com o resultado esperado.

## 3. Casos de teste

### 3.1. Regras e tabuleiro — 6 testes

| ID | Função de teste | Situação / ação | Resultado esperado | Execução |
|---|---|---|---|---|
| R01 | `test_tabuleiro_inicial` | Criar um novo tabuleiro | Lista com nove casas vazias | Passou |
| R02 | `test_jogada_valida_e_casa_ocupada` | Colocar X na casa 4 e tentar colocar O na mesma casa | Primeira jogada aceite; segunda rejeitada; X permanece | Passou |
| R03 | `test_limites_do_tabuleiro` | Tentar jogar nas posições -1 e 9 | Ambas as posições são inválidas | Passou |
| R04 | `test_vitoria_horizontal_e_diagonal` | Preparar tabuleiros com três X na horizontal e três O na diagonal | `verificar_vencedor` devolve X e O, respetivamente | Passou |
| R05 | `test_empate` | Preparar um tabuleiro completo sem vencedor | Resultado `empate` | Passou |
| R06 | `test_posicoes_livres` | Consultar as casas livres de um tabuleiro parcialmente preenchido | Lista `[1, 3, 4, 8]` | Passou |

### 3.2. Dificuldades — 6 testes

| ID | Função de teste | Situação / ação | Resultado esperado | Execução |
|---|---|---|---|---|
| D01 | `test_facil_escolhe_casa_livre` | Pedir uma jogada no nível fácil com duas casas disponíveis | Escolha da posição 5 ou 8 | Passou |
| D02 | `test_medio_joga_para_ganhar` | Computador O com dois O seguidos na primeira linha | Escolher a posição 2 e poder vencer | Passou |
| D03 | `test_medio_bloqueia_adversario` | Jogador X com dois X seguidos na primeira linha | Computador escolhe a posição 2 para bloquear | Passou |
| D04 | `test_medio_ocupa_centro` | Centro livre, sem jogada imediata de vitória ou bloqueio | Computador escolhe a posição 4 | Passou |
| D05 | `test_tabuleiro_sem_espaco` | Pedir jogada em tabuleiro sem casas livres | Ambos os níveis devolvem `None` | Passou |
| D06 | `test_procura_vitoria_nao_altera_tabuleiro` | Procurar uma posição de vitória simulando uma jogada | Devolve 2, sem modificar o tabuleiro original | Passou |

### 3.3. Persistência de dados — 2 testes

| ID | Função de teste | Situação / ação | Resultado esperado | Execução |
|---|---|---|---|---|
| P01 | `test_historico_e_estatisticas` | Gravar uma vitória, uma derrota e um empate num JSON temporário | Total 3; 1 vitória, 1 derrota, 1 empate; ficheiro criado | Passou |
| P02 | `test_guardar_preferencia` | Gravar a dificuldade `medio` num JSON temporário e voltar a ler | Preferência recuperada como `medio` | Passou |

Estes testes utilizam `tmp_path` e `monkeypatch` do pytest para **não escrever no histórico real do jogador**.

### 3.4. Gestão da partida — 3 testes

| ID | Função de teste | Situação / ação | Resultado esperado | Execução |
|---|---|---|---|---|
| J01 | `test_nova_partida_e_jogada_do_humano` | Criar partida, jogar X na casa 4 e tentar jogar novamente antes do computador | X colocado na casa 4; segunda jogada impedida | Passou |
| J02 | `test_computador_responde_na_altura_certa` | Simular instantes 100, 500 e 560 ms após o início da sequência | Sem jogada de O antes do prazo; uma jogada de O ao atingir o prazo | Passou |
| J03 | `test_repor_estatisticas_preserva_dificuldade` | Gravar uma partida e preferência `medio`; repor histórico | Total volta a 0 e a dificuldade continua `medio` | Passou |

## 4. Resultado da execução automática

**17 testes executados; 17 aprovados; 0 falhas.**

Os resultados completos constam do ficheiro `resultados_testes_sprint3.txt`, guardado no ramo `sprint-3`.

## 5. Cobertura de código

Na medição local indicada para o Sprint 3, o relatório apresentou:

| Módulo | Cobertura |
|---|---:|
| `regras_e_tabuleiro/regras_e_tabuleiro.py` | 100% |
| `dificuldades/dificuldades.py` | 74% |
| `persistência_De_Dados/persistencia_de_dados.py` | 70% |
| `grafico/jogo.py` | 81% |
| `grafico/botoes.py` | 0% |
| `grafico/desenho.py` | 0% |
| `grafico/interface.py` | 0% |
| **Total dos módulos selecionados** | **31%** |

O relatório indicou **431 instruções, das quais 298 não foram executadas** pelos testes. A cobertura baixa deve-se sobretudo à ausência de testes automáticos para os componentes de desenho e interação do Pygame.

A cobertura não é uma percentagem de funcionalidades corretas e não permite concluir, por si só, que o programa está livre de erros.

O resultado detalhado encontra-se no ficheiro local `cobertura_testes_sprint3.txt`; deve ser adicionado ao repositório como evidência após revisão.

## 6. Verificações manuais

Foi aberta a interface Pygame e o seu funcionamento geral foi experimentado localmente em 6 de dezembro de 2026. **Não existe ainda um registo sistemático de casos manuais com capturas e resultados por funcionalidade**. Esse registo pode ser acrescentado antes da apresentação, nomeadamente para os botões, navegação, alteração de dificuldade, estatísticas e confirmação de reposição do histórico.

## 7. Limitações e próximos passos

- Acrescentar testes automáticos para partes da interface, sempre que apropriado.
- Registar testes manuais de forma reproduzível, incluindo as condições iniciais e os resultados observados.
- Repetir os testes sempre que forem alteradas regras, classes ou persistência.
- Confirmar as funcionalidades e documentação na revisão final da equipa.

**Nota:** Este documento descreve os testes efetivamente presentes no ramo `sprint-3` e os resultados apresentados pela execução local. Não foram acrescentados testes ao programa durante a criação deste documento.
