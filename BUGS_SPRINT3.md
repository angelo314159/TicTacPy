# TicTacPy — Erros e correções do Sprint 3

Este registo reúne os problemas identificados no ramo `sprint-3` e as pendências da revisão após a demonstração do Sprint 2. [Issue #11](https://github.com/angelo314159/TicTacPy/issues/11)

| Problema identificado | Correção e validação |
|---|---|
| No nível médio, o computador podia deixar o jogador preparar uma ameaça dupla quando este ocupava dois cantos opostos e o computador tinha o centro. | O computador dá prioridade a uma casa lateral livre nessa situação. Dois casos parametrizados verificam os dois pares de cantos opostos (`b8b7a4f`). |
| Um histórico JSON com valores como `null` ou números podia provocar um `AttributeError` quando `obter_estatisticas()` chamava `.get()`. | As estatísticas contam apenas entradas que sejam dicionários. Dois testes com ficheiros temporários verificam históricos mistos e históricos compostos só por entradas inválidas. O teste do histórico misto verifica também que a consulta preserva o conteúdo do ficheiro (`e6b8aa3`). |
| O workflow só iniciava testes em pushes para `main`. | O filtro de push inclui agora `sprint-3` e `main`. A configuração de pull requests para `main` mantém-se. |
| As instruções do README podiam obter o ramo predefinido, e a documentação ainda indicava 17 testes. | As instruções de instalação selecionam `sprint-3`. O README, a documentação técnica e a página HTML refletem os 23 testes aprovados na execução local de 7 de dezembro de 2026. [Relatório de testes](resultados_testes_sprint3.txt) |

## Pendências

- Confirmar, na revisão da equipa, que todos os bugs críticos identificados na demonstração foram tratados.
- Rever a conformidade do código com a PEP 8.
- Rever as issues do Sprint 2 e fechar as que estiverem resolvidas.
- Confirmar a primeira execução do workflow atualizado no GitHub após um push para `sprint-3`.
