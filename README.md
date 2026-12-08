# TicTacPy

**Jogo do Galo em Python — Fundamentos de Programação (2026/2027)**

## 1. Sobre o projeto

O TicTacPy é um Jogo do Galo desenvolvido em Python, no âmbito da unidade curricular de Fundamentos de Programação da ESTGL.

O jogador disputa partidas contra o computador num tabuleiro de 3 × 3. O projeto permite escolher a dificuldade, consultar as estatísticas e guardar resultados entre execuções.

O desenvolvimento está dividido em sprints. A versão **v0.2** introduziu o jogo funcional no terminal. Para a **v0.3 (Sprint 3)**, foi acrescentada uma interface gráfica com Pygame, mantendo os módulos de lógica já existentes.

## 2. Funcionalidades

- Tabuleiro de nove casas, com validação das jogadas.
- Deteção de vitória e empate.
- Partidas contra o computador em dois níveis de dificuldade.
- Interface no terminal, disponível através de `main.py`.
- Interface gráfica com Pygame, disponível através de `main_grafico.py`.
- Menus, botões, animações simples e indicação dos resultados.
- Estatísticas de vitórias, derrotas e empates.
- Histórico e preferências guardados em JSON.
- Reposição das estatísticas mediante confirmação.

Nesta versão, **o jogador começa sempre e utiliza X**; o computador utiliza O.

## 3. Dificuldades

| Nível | Funcionamento |
|---|---|
| Fácil | Escolhe aleatoriamente uma posição livre. |
| Médio | Procura ganhar, bloquear o adversário e escolher posições estratégicas. |

No nível médio, a ordem de decisão é:

1. Ganhar imediatamente, quando possível.
2. Bloquear uma possível vitória do jogador.
3. Ocupar o centro, se estiver livre.
4. Escolher uma casa lateral livre se o jogador ocupar dois cantos opostos e o computador ocupar o centro, para evitar uma ameaça dupla.
5. Escolher um canto oposto ao do jogador.
6. Escolher um canto livre.
7. Escolher outra posição disponível.

A versão do Sprint 3 **não inclui Minimax nem um nível difícil**.

## 4. Organização do projeto

```text
TicTacPy/
├── main.py
├── main_grafico.py
├── cli/
│   ├── __init__.py
│   └── cli.py
├── grafico/
│   ├── __init__.py
│   ├── botoes.py
│   ├── desenho.py
│   ├── interface.py
│   └── jogo.py
├── dificuldades/
│   ├── __init__.py
│   └── dificuldades.py
├── regras_e_tabuleiro/
│   ├── __init__.py
│   └── regras_e_tabuleiro.py
├── persistência_De_Dados/
│   ├── __init__.py
│   ├── persistencia_de_dados.py
│   └── tictacpy_dados.json
├── tests/
├── MANUAL_UTILIZADOR_SPRINT3.md
├── DOCUMENTACAO_TECNICA_SPRINT3.md
├── resultados_testes_sprint3.txt
└── README.md
```

### Responsabilidade dos principais ficheiros

| Ficheiro ou pasta | Função |
|---|---|
| `main.py` | Inicia o jogo original no terminal. |
| `main_grafico.py` | Inicia a versão gráfica. |
| `cli/` | Apresentação dos menus e leitura de jogadas no terminal. |
| `grafico/interface.py` | Janela, eventos do rato e ecrãs da versão Pygame. |
| `grafico/botoes.py` | Classes dos botões e herança. |
| `grafico/desenho.py` | Desenho do tabuleiro, símbolos e efeitos visuais. |
| `grafico/jogo.py` | Classe que gere as partidas e os turnos. |
| `regras_e_tabuleiro/` | Regras, jogadas válidas e resultados. |
| `dificuldades/` | Estratégias de escolha da jogada do computador. |
| `persistência_De_Dados/` | Leitura e escrita do histórico e preferências em JSON. |
| `tests/` | Testes automáticos do código. |

A interface gráfica reutiliza as funções de regras, dificuldades e persistência criadas no Sprint 2.

### Ligação entre os módulos

```mermaid
flowchart TD
    A["main_grafico.py"] --> B["grafico/interface.py"]
    B --> C["grafico/jogo.py"]
    B --> D["grafico/botoes.py"]
    B --> E["grafico/desenho.py"]
    C --> F["regras_e_tabuleiro/"]
    C --> G["dificuldades/"]
    C --> H["persistência_De_Dados/"]
    G --> F
```

## 5. Programação orientada a objetos

Na interface gráfica são utilizados conceitos de programação orientada a objetos:

- **`Jogo`** — guarda o estado da partida e coordena as jogadas.
- **`Interface`** — gere os ecrãs, os eventos e o ciclo principal do Pygame.
- **`Botao`** — representa um botão gráfico.
- **`BotaoNeon`** — herda de `Botao` e acrescenta efeitos visuais.

A herança permite reutilizar o código dos botões. A interface também utiliza composição, ao criar um objeto da classe `Jogo`.

## 6. Instalação e execução

É necessário ter o Python instalado no computador.

### Obter o projeto

A versão gráfica está no ramo `sprint-3`. Com o Git instalado, obtém esse ramo diretamente:

```powershell
git clone --branch sprint-3 https://github.com/angelo314159/TicTacPy.git
cd TicTacPy
```

### Instalar a biblioteca gráfica

```powershell
py -m pip install pygame-ce
```

### Executar a versão gráfica

```powershell
py main_grafico.py
```

### Executar a versão de terminal

```powershell
py main.py
```

Os comandos apresentados utilizam o lançador `py` do Windows.

## 7. Testes e validação

Os testes automáticos foram desenvolvidos com `pytest`. Para os executar:

```powershell
py -m pip install pytest
py -m pytest -v
```

Os testes estão distribuídos por quatro áreas:

| Área | Testes |
|---|---:|
| Regras e tabuleiro | 6 |
| Dificuldades | 10 |
| Persistência de dados | 4 |
| Gestão das partidas | 3 |
| **Total** | **23** |

Na execução local de **7 de dezembro de 2026**, os **23 testes passaram**. A suite inclui casos de ameaças duplas no nível médio e de históricos JSON com entradas inválidas. O cálculo das estatísticas ignora entradas que não sejam dicionários e preserva o histórico guardado. [Relatório da execução](resultados_testes_sprint3.txt)

O workflow de GitHub Actions está configurado para executar os testes em pushes para `main` e `sprint-3` e em pull requests para `main`.

Também foi realizada uma verificação manual da interface Pygame. Os testes automáticos não substituem a validação visual dos ecrãs, cliques e animações.

## 8. Documentação

O [site oficial no GitHub Pages](https://angelo314159.github.io/TicTacPy/) apresenta a documentação do projeto. O jogo é executado localmente em Python, conforme a secção de instalação e execução.

- [Manual de utilização preliminar](MANUAL_UTILIZADOR_SPRINT3.md)
- [Documentação técnica preliminar](DOCUMENTACAO_TECNICA_SPRINT3.md)
- [Resultados dos testes](resultados_testes_sprint3.txt)
- [Erros, correções e pendências da Issue #11](BUGS_SPRINT3.md)

## 9. Planeamento

| Sprint | Período | Objetivo |
|---|---|---|
| Sprint 1 | Até 13/11/2026 | Proposta e planeamento. |
| Sprint 2 | 26–27/11/2026 | Protótipo funcional em terminal (`v0.2`). |
| Sprint 3 | 07–11/12/2026 | Interface Pygame, testes e documentação (`v0.3`). |
| Sprint 4 | Até 08/01/2027 | Finalização e preparação da apresentação (`v1.0`). |

### Estado do Sprint 3

O ramo `sprint-3` inclui a interface Pygame e as correções do nível médio e das estatísticas. A revisão final da equipa está pendente. [Registo da Issue #11](BUGS_SPRINT3.md)

## 10. Contexto académico

| Informação | Descrição |
|---|---|
| Unidade curricular | Fundamentos de Programação |
| Curso | Engenharia Informática e Telecomunicações |
| Instituição | ESTGL — Instituto Politécnico de Viseu |
| Ano letivo | 2026/2027 |
| Repositório | [angelo314159/TicTacPy](https://github.com/angelo314159/TicTacPy) |
