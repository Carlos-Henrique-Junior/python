# Funções nativas e funções personalizadas em Python

> O Python já traz **funções nativas** prontas, mas também permite criar **funções personalizadas** quando a lógica do script fica mais específica.

## Introdução

Nesta aula, o ponto principal é entender que nem toda função precisa ser criada por você.

O Python já vem com várias funções prontas na instalação padrão. Essas são as **funções nativas**. Mas, quando essas funções deixam de ser suficientes para o que o seu script precisa, você cria **funções personalizadas**.

## Conceitos principais

### Funções nativas

São funções que **já vêm com o Python**, sem precisar instalar nada extra.

O professor cita exemplos como:

- `print`
- `input`
- `len`

Essas funções já estão disponíveis assim que você instala o Python.

> Funções nativas são recursos que já fazem parte da linguagem.

### Funções personalizadas

Quando as funções nativas não resolvem mais a necessidade do script, você pode criar suas próprias funções.

Isso acontece quando:

- o código fica mais avançado;
- a lógica começa a se repetir;
- você quer organizar melhor o programa;
- precisa de uma regra específica do seu sistema.

## Exemplo prático

A estrutura mostrada no material é esta:

```python
def nome_da_funcao(parametro1, parametro2):
    resultado = parametro1 + parametro2
    return resultado
```

### O que esse exemplo mostra?

- `def` é a palavra usada para **declarar uma função** em Python;
- `nome_da_funcao` é o nome da função;
- `parametro1` e `parametro2` são os dados que a função recebe;
- `resultado` guarda o valor calculado;
- `return` devolve o resultado da função.

### Como pensar nessa lógica?

Antes de decorar, tente pensar assim:

- a função **recebe algo**;
- faz um processamento;
- **retorna** um resultado.

Aqui é vida real: é como montar uma peça sob medida num Fiat Marea 1999 — o carro já vem com várias peças prontas, mas em algum momento você precisa fabricar ou adaptar algo para atender uma necessidade específica.

## Pontos de atenção

- **Funções nativas** já vêm com o Python;
- **Funções personalizadas** são criadas por você;
- `print`, `input` e `len` são exemplos de funções nativas;
- `def` é usado para criar funções;
- `return` serve para devolver um valor.

## Resumo

O Python possui:

- **funções nativas**, que já vêm prontas na linguagem;
- **funções personalizadas**, que você cria quando precisa de uma lógica específica.

A estrutura básica de uma função personalizada é:

- `def nome_da_funcao(...):`
- processamento interno
- `return resultado`

Se você entender essa ideia, você já deu um passo importante para escrever códigos mais organizados e reaproveitáveis.