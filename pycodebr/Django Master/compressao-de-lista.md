# Compressão de Lista

> **Compressão de lista** é uma forma mais curta e elegante de criar listas em Python aplicando uma expressão a cada elemento de uma sequência.

## Introdução

Carlos Henrique, esse assunto entra direto na parte de **listas em Python**.  
A compressão de lista serve para resolver um problema muito comum: **percorrer uma lista, aplicar uma transformação em cada item e guardar o resultado em uma nova lista**.

No contexto do curso Django Master, isso ajuda muito quando você está manipulando dados no Python antes de enviar para templates, views, APIs ou qualquer outra parte do sistema. Aqui é vida real: a compressão de lista existe justamente para deixar esse tipo de tarefa mais limpa e direta.

## Conceitos principais

### O problema que ela resolve

Suponha que você tenha uma lista de números:

- `1`
- `2`
- `3`
- `4`
- `5`

E queira criar uma nova lista com esses números **dobrados**.

Sem compressão de lista, você faz isso de forma mais manual:

- cria uma lista vazia;
- percorre os itens da lista original;
- aplica a transformação;
- adiciona o resultado na nova lista.

### A ideia da compressão de lista

Em vez de escrever várias linhas, você consegue fazer isso em uma única estrutura.

A lógica é:

> **pegar cada elemento de uma lista, aplicar uma expressão nele e gerar uma nova lista**

### Sintaxe

A sintaxe básica é:

```python
[expressao for item in iteravel]
```

Na aula, o professor destaca dois pontos importantes:

- primeiro vem **a expressão** que será aplicada em cada elemento;
- depois vem o **`for`**.

Ou seja, você precisa decorar essa ordem:

1. **expressão**
2. **for**

### Exemplo simples

Se a lista original for:

```python
numeros = [1, 2, 3, 4, 5]
```

E você quiser dobrar cada número:

```python
numeros_dobrados = [numero * 2 for numero in numeros]
```

Resultado:

```python
[2, 4, 6, 8, 10]
```

## Exemplo prático

### Sem compressão de lista

```python
numeros = [1, 2, 3, 4, 5]
numeros_dobrados = []

for numero in numeros:
    numeros_dobrados.append(numero * 2)

print(numeros_dobrados)
```

### Com compressão de lista

```python
numeros = [1, 2, 3, 4, 5]
numeros_dobrados = [numero * 2 for numero in numeros]

print(numeros_dobrados)
```

## Pontos de atenção

- A compressão de lista **cria uma nova lista**;
- Ela é usada quando você quer **transformar os elementos** de uma sequência;
- A ordem da sintaxe importa: **expressão antes do `for`**;
- No começo, ela pode parecer estranha, mas com prática vira algo muito natural;
- É uma forma mais curta do que escrever `for` com `append()`.

## Resumo

- **Compressão de lista** é uma forma compacta de criar listas;
- Ela aplica uma **expressão para cada elemento** de uma sequência;
- A sintaxe básica é: `[expressao for item in iteravel]`;
- Ela substitui, em muitos casos, um `for` tradicional com `append()`;
- É muito útil para deixar o código mais limpo e objetivo.

# Compressão de Lista com Condicional

> **Compressão de lista com condicional** é quando você cria uma nova lista, aplicando uma expressão nos itens e filtrando quais elementos devem entrar nela usando um `if`.

## Introdução

Carlos Henrique, agora você está entrando na parte em que a compressão de lista fica mais útil.  
Aqui não é só transformar os elementos — você também quer **escolher quais elementos entram na nova lista**.

No contexto do Django Master, isso aparece bastante quando você quer tratar listas, filtrar dados de formulários, preparar resultados para templates ou montar respostas mais limpas.

A lógica é simples:

- primeiro você percorre a lista com o `for`;
- depois você coloca uma **condição** com `if`;
- só os itens que satisfazem essa condição entram no resultado.

Aqui é vida real: isso é muito comum quando você quer filtrar nomes, números, textos ou qualquer conjunto de dados.

## Conceitos principais

### O que muda na compressão de lista

Na forma básica, você tinha algo assim:

```python
[expressao for item in iteravel]
```

Com condicional, a estrutura ganha um `if` no final:

```python
[expressao for item in iteravel if condicao]
```

Ou seja:

- **expressão**: o que será colocado na nova lista;
- **for**: percorre os itens;
- **if**: filtra quais itens passam.

> Na aula, a condicional aparece no final da compressão de lista.

### Exemplo com nomes que começam com A

Se você tem uma lista de nomes e quer apenas os que começam com **A**, a lógica é verificar a primeira letra:

- `nome[0]` pega a primeira letra do nome;
- se essa letra for `A`, o nome entra na nova lista.

A expressão fica assim:

```python
[nome for nome in nomes if nome[0] == "A"]
```

### Entendendo a ordem

A sintaxe segue esta ordem:

1. **expressão**
2. **for**
3. **condição com if**

Isso é importante porque muita gente tenta colocar o `if` antes do `for`, mas na compressão de lista ele vai **depois**.

## Exemplo prático

```python
nomes = ["Ana", "Bruno", "Arlindo", "Carlos", "Amanda"]

nomes_com_a = [nome for nome in nomes if nome[0] == "A"]

print(nomes_com_a)
```

Resultado:

```python
['Ana', 'Arlindo', 'Amanda']
```

## Pontos de atenção

- O `if` na compressão de lista serve para **filtrar elementos**;
- A condição vem **depois do `for`**;
- `nome[0]` acessa a **primeira letra** da string;
- Você pode usar isso para filtrar qualquer tipo de dado compatível com a condição;
- A estrutura correta é: **`[expressao for item in iteravel if condicao]`**.

## Resumo

- A compressão de lista com condicional permite **filtrar e transformar dados ao mesmo tempo**;
- A sintaxe básica é: **`[expressao for item in iteravel if condicao]`**;
- O `if` vem **no final**, depois do `for`;
- Um exemplo comum é pegar apenas nomes que começam com uma letra específica.