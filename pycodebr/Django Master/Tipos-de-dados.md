# Tipos de Dados em Python

Carlos Henrique, aqui vale uma pergunta antes de “embelezar” o Markdown: **o aluno precisa decorar os tipos ou entender como o Python organiza os valores?**  
A resposta certa, no contexto do curso, é a segunda. Então a melhoria principal é deixar o conteúdo mais claro, mais escaneável e mais útil para revisão.

---

## Tipos de dados em Python

Em Python, os **tipos de dados** definem a natureza dos valores armazenados em variáveis.

O Python identifica o tipo automaticamente quando um valor é atribuído a uma variável. Isso faz parte da lógica da linguagem e ajuda bastante no dia a dia.

---

## Tipos básicos

### `str` — String

Representa **texto** ou sequência de caracteres.

- Exemplo: `"Django"`

### `int` — Inteiro

Representa um **número inteiro**, sem casas decimais.

- Exemplo: `42`

### `float` — Float

Representa um **número decimal**.  
No Python, os decimais são separados por **ponto (`.`)**.

- Exemplo: `3.14`

### `bool` — Booleano

Representa um tipo lógico que pode assumir apenas dois valores:

- `True`
- `False`

---

## Coleções e estruturas de dados

### `list` — Lista

Representa uma coleção **ordenada** e **mutável** de itens.

- Exemplo: `[1, 2, 3]`

### `tuple` — Tupla

Representa uma coleção **ordenada** e **imutável** de itens.

- Exemplo: `(1, 2, 3)`

### `dict` — Dicionário

Representa uma coleção de pares **chave e valor**.

- Exemplo: `{"nome": "Ana"}`

### `set` — Conjunto

Representa uma coleção de itens **únicos**, sem ordem fixa.

- Exemplo: `{1, 2, 3}`

---

## Outros tipos

### `NoneType`

Representa a **ausência de valor**.

- Exemplo: `None`

---

## Como descobrir o tipo de um valor

Você pode verificar o tipo de qualquer variável usando a função `type()`.

```python
type("Django")
type(42)
type(3.14)
type(True)
```

---

## Resumo

Os tipos de dados ajudam o Python a entender como tratar cada valor armazenado em uma variável.

Entender isso é base para avançar em **listas, dicionários, tuplas, conjuntos e estruturas mais complexas** no curso.

---