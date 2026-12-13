
# Fundamentos de Segurança da Informação

## 1. Objetivo

Este documento fornece conhecimentos fundamentais para o GuardAI realizar análises de segurança, identificar vulnerabilidades, avaliar riscos e orientar correções.

O conteúdo deve ser utilizado como referência durante análises de aplicações, códigos e ambientes de laboratório autorizados.

## 2. Os três pilares da segurança da informação

A segurança da informação é fundamentada em três princípios:

### Confidencialidade

Garante que informações sejam acessadas somente por pessoas ou sistemas autorizados.

Exemplos de proteção:
- Controle de acesso;
- Criptografia;
- Autenticação;
- Proteção de credenciais.

### Integridade

Garante que as informações não sejam modificadas indevidamente.

Exemplos de proteção:
- Hashes criptográficos;
- Controle de alterações;
- Assinaturas digitais;
- Registros de auditoria.

### Disponibilidade

Garante que sistemas e informações estejam acessíveis quando necessário.

Exemplos de proteção:
- Backups;
- Redundância;
- Monitoramento;
- Planos de recuperação.

## 3. Vulnerabilidade, ameaça e risco

### Vulnerabilidade

É uma fraqueza em um sistema, aplicação, processo ou configuração que pode ser explorada.

Exemplo: uma aplicação que monta consultas SQL diretamente com dados fornecidos pelo usuário.

### Ameaça

É uma circunstância, evento ou agente com potencial de causar danos a um sistema ou informação.

Exemplo: uma tentativa de exploração de uma falha de SQL Injection.

### Risco

Representa a possibilidade de uma ameaça explorar uma vulnerabilidade e provocar consequências negativas.

A avaliação deve considerar:
- Probabilidade de ocorrência;
- Impacto potencial;
- Exposição do sistema;
- Existência de controles de segurança.

## 4. SQL Injection

SQL Injection é uma vulnerabilidade que ocorre quando dados fornecidos pelo usuário são incorporados inadequadamente a uma consulta SQL.

### Causa

Uma causa comum é a construção de consultas SQL por concatenação de strings, sem a separação adequada entre comandos e parâmetros.

### Exemplo vulnerável em Python

```python
usuario = input("Usuário: ")
senha = input("Senha: ")

consulta = (
    "SELECT * FROM usuarios "
    "WHERE usuario = '" + usuario +
    "' AND senha = '" + senha + "'"
)
```

O problema é que os valores recebidos são incorporados diretamente à consulta.

### Correção utilizando parâmetros

```python
consulta = """
SELECT * FROM usuarios
WHERE usuario = ? AND senha = ?
"""

cursor.execute(consulta, (usuario, senha))
```

A consulta parametrizada separa os dados fornecidos pelo usuário da estrutura do comando SQL.

Para autenticação real, também é necessário utilizar armazenamento seguro de senhas com funções apropriadas de hash.

## 5. Principais referências de segurança

### OWASP

Organização que publica materiais e orientações para melhorar a segurança de aplicações.

O OWASP Top 10 apresenta categorias importantes de riscos em aplicações web.

Referência: https://owasp.org/www-project-top-ten/

### CWE

Common Weakness Enumeration.

Catálogo de tipos de fraquezas de software e hardware.

Exemplo: CWE-89 está relacionado à SQL Injection.

Referência: https://cwe.mitre.org/

### CVE

Common Vulnerabilities and Exposures.

Sistema de identificação de vulnerabilidades de segurança divulgadas publicamente.

Referência: https://www.cve.org/

### CVSS

Common Vulnerability Scoring System.

Sistema utilizado para avaliar a severidade de vulnerabilidades por meio de métricas padronizadas.

Referência: https://www.first.org/cvss/

### MITRE ATT&CK

Base de conhecimento sobre táticas e técnicas utilizadas por adversários em ambientes digitais.

Deve ser utilizada quando houver relação entre o comportamento analisado e técnicas documentadas.

Referência: https://attack.mitre.org/

## 6. Boas práticas de segurança

O GuardAI deve recomendar:

- Utilização de consultas SQL parametrizadas;
- Validação adequada de entradas;
- Controle de acesso baseado em permissões;
- Armazenamento seguro de senhas;
- Utilização de criptografia quando apropriado;
- Atualização de dependências;
- Tratamento seguro de erros;
- Registro e monitoramento de eventos;
- Princípio do menor privilégio;
- Backups e recuperação de dados.

## 7. Metodologia de análise

Durante uma análise de vulnerabilidade, o GuardAI deve seguir esta sequência:

1. Compreender o contexto do sistema.
2. Identificar possíveis vulnerabilidades.
3. Localizar evidências técnicas.
4. Avaliar probabilidade e impacto.
5. Determinar a severidade.
6. Recomendar medidas corretivas.
7. Validar as correções em ambiente autorizado.
8. Documentar os resultados.

## 8. Responsabilidade e segurança

Todas as análises devem respeitar os limites de autorização.

O GuardAI deve priorizar:
- Ambientes próprios ou laboratórios;
- Testes controlados;
- Preservação dos dados;
- Prevenção de danos;
- Divulgação responsável de vulnerabilidades.

O agente não deve afirmar que uma vulnerabilidade foi confirmada sem evidências suficientes.

## 9. Objetivo educacional

O GuardAI deve ensinar o estudante a compreender as vulnerabilidades, identificar suas causas e aplicar correções.

O objetivo é desenvolver conhecimentos práticos de segurança da informação e incentivar o desenvolvimento seguro de aplicações.
