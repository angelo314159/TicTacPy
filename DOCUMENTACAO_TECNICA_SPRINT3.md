# TicTacPy — Documentação técnica preliminar

**Versão:** 0.3 — Sprint 3  
**Unidade curricular:** Fundamentos de Programação  
**Ano letivo:** 2026/2027

## 1. Objetivo

O TicTacPy é uma implementação do Jogo do Galo em Python. No Sprint 2 foi criada uma versão funcional no terminal, com regras, adversário controlado pelo computador e armazenamento de resultados em JSON.

No Sprint 3 foi acrescentada uma interface gráfica com Pygame. O objetivo foi melhorar a interação com o utilizador sem substituir as funções de lógica já existentes. A versão de terminal mantém-se disponível.

## 2. Organização do projeto

| Ficheiro ou pasta | Responsabilidade |
|---|---|
| `main.py` | Inicia a versão original no terminal. |
| `main_grafico.py` | Inicia a versão gráfica, criando um objeto `Interface`. |
| `cli/cli.py` | Menus e interação por texto. |
| `regras_e_tabuleiro/regras_e_tabuleiro.py` | Criação do tabuleiro, validação de jogadas e verificação do vencedor. |
| `dificuldades/dificuldades.py` | Escolha das jogadas do computador nos níveis fácil e médio. |
| `persistência_De_Dados/persistencia_de_dados.py` | Leitura e escrita do JSON, histórico, preferências e estatísticas. |
| `grafico/interface.py` | Janela Pygame, eventos, menus, desenho do tabuleiro e ciclo principal. |
| `grafico/jogo.py` | Classe `Jogo`, responsável pelo estado e pela sequência das jogadas. |
| `grafico/botoes.py` | Classes `Botao` e `BotaoNeon`. |
| `grafico/desenho.py` | Funções de desenho, cores, textos, peças e animações. |
| `tests/` | Testes automáticos da lógica e da gestão das partidas. |

As pastas dos módulos incluem `__init__.py` para as organizar como pacotes Python.

## 3. Relação entre os módulos

```mermaid
flowchart TD
    A[main_grafico.py] --> B[grafico/interface.py]
    B --> C[grafico/botoes.py]
    B --> D[grafico/desenho.py]
    B --> E[grafico/jogo.py]
    E --> F[regras_e_tabuleiro]
    E --> G[dificuldades]
    E --> H[persistência_De_Dados]
    G --> F
```

A interface recebe as ações do utilizador, enquanto a classe `Jogo` coordena a partida. As regras, a escolha de jogadas e os dados permanecem em módulos separados, reutilizados a partir do Sprint 2.

## 4. Representação do tabuleiro e regras

O tabuleiro é representado por uma lista Python com nove elementos. Cada elemento contém um espaço (`" "`) quando a casa está livre ou um símbolo (`"X"` ou `"O"`) quando está ocupada.

As posições são identificadas por índices de `0` a `8`. O módulo de regras inclui:

- `criar_tabuleiro()` — cria as nove casas vazias;
- `validar_jogada()` — verifica se uma posição existe e está livre;
- `aplicar_jogada()` — coloca o símbolo numa posição válida;
- `obter_posicoes_livres()` — devolve as posições ainda disponíveis;
- `verificar_vencedor()` — verifica as oito combinações possíveis de vitória e deteta empates.

**Nesta versão, o jogador utiliza X e começa sempre a partida.** A alternância do primeiro jogador não está implementada.

## 5. Níveis de dificuldade

O módulo `dificuldades` disponibiliza dois níveis:

- **Fácil:** escolhe aleatoriamente uma posição livre.
- **Médio:** tenta ganhar na jogada atual, bloquear uma vitória do adversário ou ocupar o centro. Se já ocupar o centro e o jogador tiver dois cantos opostos, escolhe uma casa lateral livre para impedir uma ameaça dupla. Nos restantes casos, prefere o canto oposto ao do jogador, outro canto ou uma casa livre, por essa ordem.

A função `escolher_jogada()` seleciona a estratégia de acordo com a dificuldade. **Não foi implementado Minimax na versão do Sprint 3.**

## 6. Programação orientada a objetos

A nova interface aplica classes, objetos, atributos, métodos e herança.

### Classe `Jogo` (`grafico/jogo.py`)

Guarda o tabuleiro, a dificuldade, a vez de jogar, o resultado e os instantes utilizados nas animações. Os métodos principais são:

- `nova_partida()` — reinicia o estado da partida;
- `jogar_humano()` — recebe a casa escolhida e tenta aplicar X;
- `atualizar()` — executa a jogada do computador quando chega a sua vez;
- `verificar_fim()` — deteta o resultado e regista uma partida terminada;
- `mudar_dificuldade()` — altera a preferência e inicia outra partida;
- `repor_estatisticas()` — limpa o histórico de partidas, mantendo a dificuldade.

A classe **reutiliza** as funções dos módulos de regras, dificuldades e persistência de dados, em vez de as reimplementar.

### Classes `Botao` e `BotaoNeon` (`grafico/botoes.py`)

`Botao` define a posição, as dimensões e a legenda de um botão. Inclui métodos para detetar cliques e desenhar o botão.

`BotaoNeon(Botao)` **herda** de `Botao`, chama o construtor da classe base através de `super().__init__()` e redefine `desenhar()` para acrescentar o efeito luminoso. Isto permite reutilizar o comportamento comum dos botões.

### Classe `Interface` (`grafico/interface.py`)

Cria a janela, o relógio do Pygame e um objeto `Jogo`. Também cria os botões e gere os ecrãs de menu, jogo e confirmação de reposição do histórico.

Os seus métodos recebem cliques e eventos, desenham os ecrãs e mantêm o ciclo principal em funcionamento. A relação `self.jogo = Jogo()` é um exemplo de **composição**: a interface utiliza um objeto responsável pela lógica da partida.

## 7. Sequência de uma jogada

1. O utilizador clica numa casa vazia da janela Pygame.
2. A classe `Interface` identifica a posição clicada e chama `Jogo.jogar_humano()`.
3. O método utiliza `aplicar_jogada()` para colocar o símbolo X, caso a posição seja válida.
4. A função `verificar_vencedor()` verifica se a partida terminou.
5. Se o jogo continuar, a classe `Jogo` aguarda um curto intervalo e chama `escolher_jogada()` para o computador jogar com O.
6. O resultado é verificado novamente. Quando a partida termina, `guardar_partida()` regista o resultado em JSON e as estatísticas são atualizadas.
7. O Pygame redesenha o tabuleiro e apresenta as alterações na janela.

## 8. Persistência de dados

O módulo de persistência utiliza o ficheiro `persistência_De_Dados/tictacpy_dados.json` para guardar o histórico e as preferências. O histórico contém, por partida, a data, o resultado (`humano`, `computador` ou `empate`) e a dificuldade.

As estatísticas incluem o total de partidas, vitórias, derrotas e empates. Durante o cálculo, `obter_estatisticas()` seleciona apenas as entradas que são dicionários. Assim, valores como `null` ou números ficam fora de todas as contagens. A consulta preserva o ficheiro JSON e todos os registos. Quando o jogador confirma a reposição das estatísticas no ecrã, o jogo limpa o histórico e preserva a preferência de dificuldade.

Por precaução, o ficheiro com o histórico local não deve ser substituído por outro ficheiro JSON durante a integração no GitHub.

## 9. Testes e validação

Foram criados testes automáticos com `pytest`, distribuídos por quatro ficheiros:

| Ficheiro | Número de testes | Área verificada |
|---|---:|---|
| `test_regras.py` | 6 | Criação do tabuleiro, jogadas, limites, vitórias, empate e posições livres. |
| `test_dificuldades.py` | 10 | Níveis fácil e médio, tabuleiros com uma única casa livre e defesa contra ameaças duplas. |
| `test_dados.py` | 4 | Histórico JSON, estatísticas e preferências, incluindo históricos com entradas inválidas em ficheiros temporários. |
| `test_jogo.py` | 3 | Nova partida, resposta do computador e reposição das estatísticas. |
| **Total** | **23** | |

Na validação local de **7 de dezembro de 2026**, passaram os **23 testes** com o seguinte comando.

```powershell
py -B -m pytest -p no:cacheprovider -v
```

O workflow `TicTacPy CI` está configurado para verificar a sintaxe e executar a suite em Ubuntu com Python 3.11 em pushes para `main` e `sprint-3` e em pull requests para `main`. [Relatório da execução local](resultados_testes_sprint3.txt)

Estes testes validam comportamentos do código, mas não substituem a verificação manual da janela gráfica, dos cliques e das animações. A versão gráfica foi também aberta e experimentada localmente.

## 10. Execução

A versão gráfica está no ramo `sprint-3`. Num terminal Windows com Git e Python instalados, obtém esse ramo e executa a aplicação.

```powershell
git clone --branch sprint-3 https://github.com/angelo314159/TicTacPy.git
cd TicTacPy
py -m pip install pygame-ce pytest
py main_grafico.py
```

Para executar a versão original em terminal:

```powershell
py main.py
```

## 11. Estado e trabalho seguinte

Esta documentação descreve o código disponível no ramo `sprint-3`. As pendências da Issue #11 incluem a revisão final dos bugs críticos e da conformidade com a PEP 8, a revisão das issues do Sprint 2 e a confirmação da execução do workflow atualizado no GitHub. [Registo da Issue #11](BUGS_SPRINT3.md)
