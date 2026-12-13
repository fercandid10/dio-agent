# Relatório de Análise de Vulnerabilidade — GuardAI

## 1. Objetivo
Realizar testes controlados para identificar e compreender uma possível vulnerabilidade de SQL Injection.

## 2. Ambiente
- Sistema operacional: Windows 10
- Linguagem: Python
- Banco de dados: SQLite
- Projeto: Laboratório GuardAI

## 3. Vulnerabilidade estudada
SQL Injection é uma técnica que tenta manipular consultas SQL por meio de entradas fornecidas pelo usuário.

## 4. Testes realizados
- Login com credenciais válidas.
- Login com credenciais inválidas.
- Tentativa controlada de SQL Injection.

## 5. Correção aplicada
Utilização de consultas SQL parametrizadas para separar os dados fornecidos pelo usuário da instrução SQL.

## 6. Resultado
A tentativa de manipulação da consulta não conseguiu autenticar o usuário.

A aplicação retornou: "Usuário ou senha incorretos."

## 7. Conclusão
O laboratório demonstrou a importância da parametrização de consultas SQL como medida de prevenção contra SQL Injection.