# TicTacPy

**Aplicação do Jogo do Galo desenvolvida em Python**

## 1. Descrição do Projeto

O TicTacPy consiste no desenvolvimento de uma aplicação baseada no tradicional Jogo do Galo, utilizando a linguagem de programação Python.

A aplicação permite ao utilizador disputar partidas contra um adversário controlado pelo computador, num tabuleiro de dimensões 3 × 3, com possibilidade de selecionar diferentes níveis de dificuldade e consultar informações relativas ao seu desempenho.

O desenvolvimento do projeto tem como principais objetivos a aplicação de conceitos de programação modular, estruturas de dados, algoritmos de decisão, validação de dados e persistência de informação.

O projeto é desenvolvido no âmbito da unidade curricular de **Fundamentos de Programação**, correspondente ao ano letivo 2026/2027.

## 2. Objetivos

Os principais objetivos do projeto são:

- Implementar as regras e a lógica de funcionamento do Jogo do Galo.
- Desenvolver um sistema de interação entre o utilizador e o computador.
- Implementar diferentes níveis de dificuldade.
- Desenvolver uma estratégia de decisão baseada em regras de prioridade.
- Implementar mecanismos de validação e tratamento de entradas inválidas.
- Registar e consultar o histórico de partidas.
- Implementar um sistema de persistência de dados.
- Desenvolver uma aplicação modular, organizada e de fácil manutenção.

## 3. Funcionalidades

As funcionalidades previstas para a aplicação encontram-se organizadas de acordo com a respetiva prioridade de desenvolvimento.

### 3.1. Funcionalidades essenciais

- Inicialização e reinicialização de partidas.
- Representação de um tabuleiro 3 × 3.
- Validação das jogadas efetuadas pelo utilizador.
- Execução automática das jogadas do computador.
- Deteção das condições de vitória, derrota e empate.
- Apresentação dos resultados de cada partida.

### 3.2. Funcionalidades planeadas

- Seleção de níveis de dificuldade.
- Implementação de estratégia de decisão baseada em regras de prioridade.
- Registo e consulta do histórico de partidas.
- Apresentação de estatísticas de desempenho.
- Configuração das opções da aplicação.
- Persistência de preferências e resultados entre execuções.

### 3.3. Funcionalidades opcionais

- Geração de comentários sobre as jogadas efetuadas, através de mecanismos de análise baseados em regras.

**Nota:** As funcionalidades apresentadas constituem os objetivos de desenvolvimento e não representam necessariamente funcionalidades já implementadas.

## 4. Inteligência do Jogo

O adversário controlado pelo computador utiliza um algoritmo de **decisão baseado em regras de prioridade**, correspondente ao nível de dificuldade selecionado.

| Nível | Estratégia |
|---|---|
| Fácil | Seleção aleatória de posições disponíveis. |
| Médio | Decisão baseada em regras de prioridade (vencer → bloquear → centro → canto → aleatório). |
| Difícil | Estratégia baseada em regras (vencer, bloquear, centro e cantos). |

### Regras de prioridade (nível médio)

1. **Vencer** — se existir uma jogada que complete três em linha, jogar nessa posição.
2. **Bloquear** — se o adversário puder completar três em linha, bloquear essa posição.
3. **Centro** — ocupar o centro do tabuleiro, se disponível.
4. **Canto oposto** — ocupar o canto oposto ao do adversário, para evitar armadilhas.
5. **Canto livre** — ocupar qualquer canto disponível.
6. **Aleatório** — jogada aleatória entre as posições restantes.

## 5. Arquitetura do Projeto

A aplicação é desenvolvida segundo uma arquitetura modular, separando a lógica do jogo, a interface, os mecanismos de decisão e a gestão de dados.

### 5.1. Estrutura atual

```text
TicTacPy/
│
├── main.py
├── cli/
│   └── cli.py
├── dificuldades/
│   └── dificuldades.py
├── regras_e_tabuleiro/
│   └── regras_e_tabuleiro.py
├── persistência_De_Dados/
│   ├── persistencia_de_dados.py
│   └── tictacpy_dados.json
└── README.md
```

### 5.2. Descrição dos módulos

| Módulo | Responsabilidade |
|---|---|
| `main.py` | Inicialização da aplicação e gestão do ciclo principal. |
| `cli/cli.py` | Gestão dos menus, apresentação do tabuleiro e comunicação com o utilizador. |
| `regras_e_tabuleiro/` | Implementação das regras, gestão do estado do tabuleiro e validação das jogadas. |
| `dificuldades/` | Implementação das estratégias de decisão do computador (regras de prioridade). |
| `persistência_De_Dados/` | Gestão da leitura e escrita de dados, histórico e configurações em JSON. |

### 5.3. Fluxo de execução

```mermaid
flowchart TD
    A["main.py (Ciclo Principal)"] --> B["cli/cli.py (Interface)"]
    B --> C["regras_e_tabuleiro/ (Lógica e Validação)"]
    C --> D["dificuldades/ (Algoritmo de Regras)"]
    A --> E["persistência_De_Dados/ (JSON)"]
    C --> E
```
## 6. Tecnologias e Ferramentas

| Tecnologia | Aplicação |
|---|---|
| Python | Desenvolvimento da aplicação. |
| JSON | Persistência de dados. |
| Git | Controlo de versões. |
| GitHub | Gestão do repositório e acompanhamento do desenvolvimento. |

## 7. Planeamento do Desenvolvimento

O desenvolvimento encontra-se organizado em quatro sprints.

| Sprint | Período previsto | Objetivos |
|---|---|---|
| Sprint 1 | Até 15/11/2026 | Análise de requisitos, arquitetura e planeamento. |
| Sprint 2 | 26–27/11/2026 | Desenvolvimento do primeiro protótipo funcional. |
| Sprint 3 | 07–11/12/2026 | Migração de CLI para aplicação web, testes e documentação. |
| Sprint 4 | Até 08/01/2027 | Finalização, documentação e preparação da apresentação. |

### 7.1. Identificação das versões

- `v0.1` — Proposta e planeamento.
- `v0.2` — Primeiro protótipo funcional.
- `v0.3` — Implementação de melhorias e validação.
- `v1.0` — Versão final da aplicação.

## 8. Requisitos Técnicos

O desenvolvimento deverá respeitar os seguintes requisitos:

- Utilização da linguagem Python.
- Implementação de programação modular.
- Desenvolvimento de, pelo menos, cinco funções próprias.
- Implementação de, pelo menos, dois módulos próprios.
- Utilização de estruturas de dados adequadas.
- Validação de dados e tratamento de exceções.
- Implementação de mecanismos de persistência em ficheiro.
- Disponibilização de documentação técnica e manual de utilização.
- Utilização do GitHub durante o processo de desenvolvimento.

## 9. Instalação e Execução

```bash
# Clonar o repositório
git clone https://github.com/angelo314159/TicTacPy.git
cd TicTacPy

# Executar a aplicação
python main.py
```

## 10. Estado do Desenvolvimento — Sprint 2 (v0.2)

O projeto TicTacPy evoluiu da versão inicial v0.1 para um protótipo funcional em Python, executado através do terminal (CLI).

### Funcionalidades implementadas

- Tabuleiro de 3×3 com validação de jogadas.
- Deteção de vitória, derrota e empate.
- Modo fácil com jogadas aleatórias.
- Modo médio com estratégia de decisão baseada em regras de prioridade.
- Menu interativo no terminal.
- Registo de partidas, estatísticas e preferências em JSON.
- Organização do código em módulos e pacotes Python.
- Tratamento de entradas inválidas.

### Testes realizados

Foram realizadas partidas completas nos modos fácil e médio, verificando o funcionamento das jogadas, a deteção dos resultados e a atualização das estatísticas.

Foi também confirmada a persistência dos dados após fechar e reiniciar a aplicação.

### Próximas etapas

Na Sprint 3 está prevista a migração da interface de CLI para aplicação web, testes adicionais e documentação preliminar. Na Sprint 4 será concluída a aplicação, documentação final e release.

## 11. Contexto Académico

| Informação | Descrição |
|---|---|
| Projeto | TicTacPy |
| Unidade curricular | Fundamentos de Programação |
| Curso | Engenharia Informática e Telecomunicações |
| Ano letivo | 2026/2027 |
| Instituição | ESTGL |
| Repositório | [angelo314159/TicTacPy](https://github.com/angelo314159/TicTacPy) |

---

**TicTacPy — Projeto académico de desenvolvimento de software em Python.**
