# Operadores Lógicos em Python

Os computadores trabalham com lógica binária, ou seja, lidam com apenas dois estados: **False** e **True**.

Em Python, os **operadores lógicos** são usados dentro das condições para combinar comparações e decidir se um bloco de código deve ou não ser executado.

Isso é muito importante porque, no final das contas, toda condição em um `if` precisa resultar em **verdadeiro** ou **falso**.

## Operador `and`

O operador `and` só retorna `True` quando **todas** as condições forem verdadeiras.

Ele é usado quando você quer que **mais de uma exigência seja atendida ao mesmo tempo**.

### Exemplo prático

Em um sistema de login, o usuário só entra se **o email e a senha** estiverem corretos.

### Tabela verdade

| A | B | A and B |
|---|---|---|
| False | False | False |
| False | True | False |
| True | False | False |
| True | True | True |

## Operador `or`

O operador `or` retorna `True` quando **pelo menos uma** das condições for verdadeira.

Ele é usado quando basta **uma das opções acontecer**.

### Exemplo prático

Para validar identidade, a pessoa pode apresentar **RG ou CNH**.

### Tabela verdade

| A | B | A or B |
|---|---|---|
| False | False | False |
| False | True | True |
| True | False | True |
| True | True | True |

## Operador `not`

O operador `not` inverte o valor lógico da condição.

- Se a condição for `True`, ela vira `False`
- Se a condição for `False`, ela vira `True`

Ele é útil quando queremos verificar se algo **não aconteceu** ou se uma condição **não é verdadeira**.

### Tabela verdade

| A | not A |
|---|---|
| False | True |
| True | False |

## Resumo final

- `and` só é `True` se **todas** as condições forem verdadeiras
- `or` é `True` se **pelo menos uma** condição for verdadeira
- `not` **inverte** o valor lógico da condição