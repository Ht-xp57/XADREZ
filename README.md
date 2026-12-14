# Controle de Partidas de Xadrez com SQLite

Programa em Python para registrar partidas de xadrez em banco de dados SQLite e acompanhar o desempenho com relatórios simples.

## O que o projeto faz

- Adiciona partidas com data, oponente, resultado e abertura
- Lista todas as partidas registradas
- Edita o resultado de uma partida
- Exclui partidas com confirmação
- Relatório com total de vitórias, empates, derrotas, aproveitamento e aberturas mais jogadas

## Tecnologias

- Python 3
- SQLite, usando a biblioteca padrão `sqlite3`

## Como rodar

1. Tenha o Python 3 instalado
2. Baixe ou clone este repositório
3. No terminal, dentro da pasta do projeto, rode:

```bash
python main.py
```

4. O banco `xadrez.db` é criado automaticamente na primeira execução

## O que aprendi

- Criar tabela e modelar dados simples em SQL
- Operações de CRUD: INSERT, SELECT, UPDATE e DELETE
- Consultas com `GROUP BY` e `COUNT(*)` para gerar relatórios
- Usar parâmetros `?` nas consultas para evitar SQL injection

## Como usei IA

Desenvolvi este projeto com ajuda de IA generativa: pedi ajuda para modelar a tabela, escrever as consultas SQL e revisar o código. Testei cada operação no meu computador, conferi os relatórios com partidas de exemplo e ajustei as mensagens antes de publicar.

## Próximos passos

- Registrar rating e cor das peças
- Filtrar partidas por abertura ou período
- Exportar relatório para CSV
