# torneio_xadrez_poo
# Sistema de Torneio e Ranking de Xadrez

Trabalho Prático da disciplina de **Tecnologia Orientada a Objetos (TOO)** — Bacharelado em Ciência da Computação (IFSul — Campus Passo Fundo).  
**Professor:** Mateus de Freitas Invernisi  
**Autor:** Lucas Rogério Borges Corrêa  

---

## 1. Descrição do Tema e Objetivo do Projeto

O sistema modela o gerenciamento completo de um **torneio de xadrez com cálculo dinâmico de rating e ranking**, abrangendo desde a inscrição dos participantes até o encerramento da competição.

O objetivo é aplicar na prática os quatro pilares da Programação Orientada a Objetos (Abstração, Encapsulamento, Herança e Polimorfismo) aliados a padrões de projeto clássicos (Design Patterns), mantendo o código modular, extensível e coberto por testes automatizados.

---

## 2. Estrutura do Projeto

```text
torneio_xadrez_poo/
├── src/
│   ├── __init__.py
│   ├── jogador.py          # Entidade Jogador e regras de encapsulamento
│   ├── partida.py          # Hierarquia abstrata Partida e modalidades
│   ├── fabrica_partida.py  # Padrão Factory para criação de partidas
│   ├── estrategia.py       # Padrão Strategy para cálculo de rating
│   ├── estado_torneio.py   # Padrão State para o ciclo de vida do torneio
│   └── torneio.py          # Orquestração de participantes, partidas e ranking
├── tests/
│   └── test_torneio.py     # Testes unitários automatizados (unittest)
├── main.py                 # Demonstração funcional completa
└── README.md
