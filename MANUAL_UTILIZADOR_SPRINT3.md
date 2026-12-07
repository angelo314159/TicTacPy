# TicTacPy — Manual de Utilização

**Versão 0.3 — Sprint 3 (manual preliminar)**  
**Unidade curricular:** Fundamentos de Programação · 2026/2027

## 1. Sobre o jogo

O TicTacPy é uma versão do Jogo do Galo desenvolvida em Python. O objetivo é conseguir três símbolos iguais em linha, coluna ou diagonal antes do computador.

A versão 0.3 acrescenta uma interface gráfica com Pygame, mantendo as regras, a inteligência artificial e a gravação dos resultados desenvolvidas anteriormente para a versão de terminal.

## 2. Requisitos

- Computador com Python e Git instalados.
- Biblioteca `pygame-ce` para executar a versão gráfica.
- Terminal do VS Code ou do Windows aberto na pasta principal do projeto.

## 3. Instalação e execução

A versão gráfica está no ramo `sprint-3`. Para obter o projeto, executa estes comandos num terminal:

```powershell
git clone --branch sprint-3 https://github.com/angelo314159/TicTacPy.git
cd TicTacPy
```

1. Abrir a pasta do TicTacPy no VS Code.
2. Abrir o terminal na pasta que contém os ficheiros `main.py` e `main_grafico.py`.
3. Instalar a biblioteca necessária, se ainda não estiver instalada:

   ```powershell
   py -m pip install pygame-ce
   ```

4. Iniciar a versão gráfica:

   ```powershell
   py main_grafico.py
   ```

A versão anterior, em modo de texto, continua disponível através de:

```powershell
py main.py
```

## 4. Menu principal

Ao iniciar o jogo, surge a janela principal com duas opções:

- **COMEÇAR A JOGAR:** abre o tabuleiro e inicia uma partida nova.
- **SAIR:** fecha a aplicação.

## 5. Como jogar

1. Selecionar **COMEÇAR A JOGAR**.
2. Escolher a dificuldade **FÁCIL** ou **MÉDIO** no painel direito.
3. Clicar numa casa vazia do tabuleiro para jogar.
4. Aguardar pela jogada do computador.
5. Repetir até existir um vencedor ou ocorrer um empate.

Nesta versão, **o jogador utiliza X e começa a partida**. O computador utiliza O.

Não é possível jogar numa casa ocupada nem fazer uma segunda jogada enquanto o computador está a jogar.

## 6. Níveis de dificuldade

- **Fácil:** o computador escolhe uma das casas livres de forma aleatória.
- **Médio:** o computador utiliza regras de prioridade, por exemplo, procurar uma vitória, bloquear o jogador e ocupar posições estratégicas.

Ao mudar de dificuldade, o programa inicia uma nova partida. Uma partida abandonada não é acrescentada às estatísticas.

## 7. Resultados e estatísticas

A área da direita apresenta:

- Número de **vitórias** do jogador.
- Número de **empates**.
- Número de **derrotas** do jogador.
- **Total de partidas** concluídas.

No fim da partida, o jogo apresenta o resultado. Quando há uma vitória, a combinação vencedora é destacada no tabuleiro.

Os resultados são guardados num ficheiro JSON, permitindo conservar as estatísticas depois de fechar o programa.

## 8. Botões durante a partida

- **NOVA PARTIDA:** limpa o tabuleiro e inicia outro jogo.
- **MENU PRINCIPAL:** regressa ao menu inicial.
- **FÁCIL / MÉDIO:** altera a dificuldade e inicia uma nova partida.
- **REPOR ESTATÍSTICAS:** abre uma janela de confirmação para eliminar o histórico guardado.

A tecla **Esc** permite regressar ao menu durante uma partida; no menu principal, fecha o programa. Quando a confirmação de reposição está aberta, Esc cancela-a.

## 9. Repor estatísticas

1. Clicar em **REPOR ESTATÍSTICAS**.
2. Ler a mensagem de confirmação.
3. Escolher **CANCELAR** para manter os resultados ou **APAGAR HISTÓRICO** para limpar as estatísticas.

**Atenção:** apagar o histórico elimina os registos de partidas guardados no ficheiro JSON. A dificuldade selecionada mantém-se e o jogo inicia uma nova partida.

## 10. Problemas frequentes

**A janela não abre e surge `No module named pygame`.**  
Instalar a biblioteca com `py -m pip install pygame-ce`.

**Aparece `can't open file 'main_grafico.py'`.**  
Confirmar que o terminal está aberto na pasta principal do TicTacPy e que o ramo ativo é `sprint-3`.

**Os módulos do projeto não são encontrados.**  
Confirmar que as pastas `grafico`, `dificuldades`, `regras_e_tabuleiro` e `persistência_De_Dados` estão na mesma pasta principal do projeto.

## 11. Estado do projeto

Este manual descreve a **versão gráfica 0.3 em desenvolvimento para o Sprint 3**. A versão oficial do Sprint 2 em terminal continua disponível. A versão experimental com Minimax não faz parte deste projeto.

**Repositório:** https://github.com/angelo314159/TicTacPy
