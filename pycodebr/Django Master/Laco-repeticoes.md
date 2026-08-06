# Laço de repetição em Python

> **Laços de repetição** servem para executar um bloco de código várias vezes, de forma automática, sem precisar repetir o mesmo trecho manualmente.

## Introdução

Nesta aula, o foco é entender os **laços de repetição** em Python.

Eles são fundamentais para qualquer linguagem de programação, não só para Python. Na prática, você usa laços para repetir ações, percorrer listas e controlar o fluxo do programa de forma organizada.

Os dois laços mais comuns são:

- `for`
- `while`

## Conceitos principais

### O que é um laço de repetição

Um laço de repetição permite executar um bloco de código várias vezes, seja:

- enquanto uma condição for verdadeira;
- ou enquanto houver elementos para percorrer.

Ele é útil quando você:

- precisa processar uma lista;
- quer repetir uma ação várias vezes;
- não quer escrever o mesmo código manualmente;
- precisa automatizar um comportamento do sistema.

### Laço `for`

O `for` é usado quando você quer **percorrer uma sequência** ou repetir algo quando já sabe, de antemão, a quantidade de repetições que vai fazer.

O professor destaca que o `for` é muito útil para blocos de código em que a quantidade de voltas já é conhecida.

> O `for` é ideal para percorrer listas e sequências de forma organizada.

### Laço `while`

O `while` repete um bloco de código **enquanto uma condição for verdadeira**.

Ele é muito útil quando você **não sabe exatamente quantas vezes** a repetição vai acontecer.

> O `while` continua executando até a condição deixar de ser verdadeira.

## Exemplo prático

### Percorrendo uma lista com `for`

Se você tem uma lista de clientes, o `for` permite passar por cada item sem precisar escrever um código para cada nome.

```python
clientes = ["Ana", "Jonas", "Felipe", "Claudio", "Renato"]

for cliente in clientes:
    print(cliente)
```

Nesse caso, o `for` percorre cada item da lista e executa o bloco para cada cliente.

### Usando `enumerate`

O `enumerate` é uma função muito útil dentro do `for`.

Ela retorna:

- o **índice** do item;
- o **valor** do item.

```python
clientes = ["Ana", "Jonas", "Felipe", "Claudio", "Renato"]

for indice, cliente in enumerate(clientes):
    print(indice, cliente)
```

Isso permite saber não só qual item está sendo percorrido, mas também sua posição.

### `break`

O `break` interrompe o laço completamente.

Quando ele é executado, o loop para na hora.

### `continue`

O `continue` não interrompe o laço inteiro. Ele apenas **pula a iteração atual** e segue para o próximo item.

Exemplo:

```python
clientes = ["Ana", "Jonas", "Felipe", "Claudio", "Renato"]

for indice, cliente in enumerate(clientes):
    if cliente == "Felipe":
        continue
    print(cliente)
```

Nesse caso, o nome **Felipe** é pulado, mas os outros continuam sendo exibidos.

### Exemplo com `while`

O `while` encerra o laço quando a condição deixa de ser verdadeira.

```python
contador = 0

while contador < 5:
    print(contador)
    contador += 1
```

Aqui, o código imprime `0, 1, 2, 3, 4`. Quando o contador chega em `5`, a condição `contador < 5` deixa de ser verdadeira e o laço termina.

## Pontos de atenção

- `for` é usado para percorrer sequências e repetir blocos de código;
- `while` é usado quando a repetição depende de uma condição;
- `enumerate` retorna **índice** e **valor**;
- `break` interrompe o laço;
- `continue` pula apenas a iteração atual;
- no `while`, é importante alterar a condição para evitar **loop infinito**;
- laços ajudam a evitar repetição manual de código;
- a escolha entre `for` e `while` depende do problema.

## Resumo

Os **laços de repetição** são estruturas fundamentais em Python para automatizar execuções repetidas.

### Estrutura do `for`

```python
for item in sequencia:
    # bloco de código
```

### Estrutura do `while`

```python
while condicao:
    # bloco de código
```

### Estrutura com `enumerate`

```python
for indice, item in enumerate(sequencia):
    # bloco de código
```

### Estrutura com `break`

```python
for item in sequencia:
    if condicao:
        break
```

### Estrutura com `continue`

```python
for item in sequencia:
    if condicao:
        continue
```

Resumo da ideia:

- use `for` para percorrer itens de uma sequência;
- use `while` para repetir enquanto uma condição for verdadeira;
- use `enumerate` quando quiser índice e valor;
- use `break` para encerrar o laço;
- use `continue` para pular a iteração atual.

Dominar isso é essencial para trabalhar com listas, validações e fluxos de execução no dia a dia do desenvolvimento.