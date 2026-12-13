# 🛡️ Análise de Vulnerabilidades — GuardAI

## 1. Introdução

Esta documentação apresenta a análise de vulnerabilidades
realizada no laboratório educacional GuardAI.

## 2. SQL Injection

SQL Injection é uma vulnerabilidade que ocorre quando
entradas fornecidas pelo usuário são incorporadas
inadequadamente em consultas SQL.

## 3. Possíveis riscos

- Manipulação de consultas SQL.
- Bypass de mecanismos de autenticação.
- Acesso indevido a informações.
- Comprometimento da integridade dos dados.

## 4. Cenário experimental

Foi desenvolvido um laboratório utilizando Python e SQLite
para demonstrar o comportamento de uma autenticação
vulnerável e sua versão protegida.

## 5. Medidas de proteção

Foram utilizadas consultas parametrizadas para separar
os dados fornecidos pelo usuário da estrutura da consulta SQL.

Outras boas práticas:

- Validar entradas.
- Utilizar tratamento adequado de erros.
- Evitar exposição de informações sensíveis.
- Aplicar o princípio do menor privilégio.

## 6. Resultado

O laboratório demonstrou a importância das consultas
parametrizadas como medida de prevenção contra SQL Injection.

## 7. Escopo e autorização

Os testes foram realizados exclusivamente em ambiente
local e controlado, com finalidade educacional.