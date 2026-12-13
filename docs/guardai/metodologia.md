# 🔬 Metodologia de Testes — GuardAI

## 1. Objetivo

Documentar a metodologia utilizada nos testes de
segurança realizados no laboratório GuardAI.

## 2. Ambiente de testes

Os testes foram realizados em ambiente local e controlado.

Tecnologias utilizadas:

- Python 3
- SQLite
- PowerShell
- Git e GitHub

## 3. Procedimentos realizados

### 3.1 Análise de autenticação

Foi realizada uma análise do mecanismo de autenticação
da aplicação, verificando o comportamento diante de
credenciais válidas e inválidas.

### 3.2 Teste de SQL Injection

Foi desenvolvido um cenário educacional para demonstrar
como entradas maliciosas podem comprometer consultas SQL.

### 3.3 Consultas parametrizadas

Foi implementada uma abordagem utilizando consultas
parametrizadas para reduzir os riscos de SQL Injection.

### 3.4 Validação dos resultados

Foram realizados testes para verificar:

- Autenticação com credenciais válidas.
- Rejeição de credenciais inválidas.
- Execução de consultas parametrizadas.
- Comportamento da aplicação durante os testes.

## 4. Registro de evidências

As evidências foram organizadas na pasta:

`assets/evidencias/`

Os registros incluem testes de autenticação bem-sucedidos
e tentativas com credenciais inválidas.

## 5. Resultado esperado

Demonstrar a importância da validação de entradas,
do uso de consultas parametrizadas e da adoção de
boas práticas de desenvolvimento seguro.

## 6. Considerações de segurança

Todos os testes possuem finalidade educacional e são
realizados exclusivamente em ambiente local e autorizado.