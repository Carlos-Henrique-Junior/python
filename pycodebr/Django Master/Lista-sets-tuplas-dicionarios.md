# Resumo de Listas, Sets, Tuplas e Dicionários

> **Listas, sets, tuplas e dicionários** são estruturas de dados muito usadas em Python para organizar informações de forma prática e eficiente.

## Introdução

Essas estruturas servem para guardar, organizar e acessar dados dentro dos programas.  
No contexto do Django e do Python do dia a dia, elas aparecem o tempo todo: em cadastros, respostas de API, formulários, manipulação de dados e organização de objetos.

A ideia central é simples: **cada estrutura resolve um tipo de problema diferente**.  
Aqui é vida real: escolher a estrutura certa evita código confuso, repetição desnecessária e dor de cabeça depois.

## Conceitos principais

### Listas

As listas são usadas para guardar vários valores em uma única variável.

- Mantêm **ordem**;
- Aceitam **itens repetidos**;
- Permitem adicionar, remover e acessar elementos facilmente;
- São muito úteis quando você precisa trabalhar com uma sequência de dados.

> Se você quer uma coleção ordenada e flexível, a **lista** costuma ser a primeira opção.

### Sets

Os sets são coleções de elementos **sem repetição**.

- Não permitem valores duplicados;
- São úteis quando você precisa garantir **unicidade**;
- Não trabalham com ordem da mesma forma que listas;
- São bons para eliminar itens repetidos rapidamente.

> O set é uma boa escolha quando o foco é **não repetir dados**.

### Tuplas

As tuplas armazenam valores de forma parecida com listas, mas com uma diferença importante: elas são **imutáveis**.

- Mantêm ordem;
- Podem armazenar vários tipos de dados;
- Não podem ser alteradas depois de criadas;
- São úteis quando os dados não devem mudar.

> Use tupla quando os valores forem **fixos** e não precisarem de alteração.

### Dicionários

Os dicionários organizam dados em pares de **chave e valor**.

- Cada item tem uma **chave** para acesso;
- São ótimos para representar **cadastros**, **objetos** e informações estruturadas;
- Permitem acessar dados de forma rápida e clara;
- Podem guardar outros dicionários, listas e objetos dentro deles.

> O dicionário é muito poderoso para organizar dados de forma clara, porque você consegue acessar informações pelo nome da chave.

## Exemplo prático

```python
# Lista
alunos = ["Carlos", "Ana", "João"]

# Set
numeros_unicos = {1, 2, 3, 3, 4}

# Tupla
coordenadas = (10, 20)

# Dicionário
pessoa = {
    "nome": "Carlos",
    "idade": 30,
    "pets": [
        {
            "nome": "Block",
            "idade": 1,
            "peso": 2
        }
    ],
    "mae": {
        "nome": "Maria",
        "idade": 55
    }
}
```

No exemplo acima:

- A **lista** guarda vários alunos;
- O **set** remove automaticamente valores repetidos;
- A **tupla** representa dados que não devem mudar;
- O **dicionário** organiza informações da pessoa de forma estruturada.

Isso é muito usado quando você precisa trabalhar com dados aninhados, como uma pessoa com pets, mãe, endereço e outras informações.

## Pontos de atenção

- **Listas**: boas para sequências ordenadas e mutáveis;
- **Sets**: bons para garantir que não haja repetição;
- **Tuplas**: boas para dados fixos que não devem mudar;
- **Dicionários**: ideais para organizar dados por chave e valor;
- Dicionários podem conter **listas, outros dicionários e objetos**, o que os torna muito poderosos para estruturar dados.

## Resumo

- **Lista**: coleção ordenada e mutável;
- **Set**: coleção sem itens repetidos;
- **Tupla**: coleção ordenada e imutável;
- **Dicionário**: coleção de pares **chave: valor**.

Essas estruturas são base para quase tudo em Python e aparecem com muita frequência no desenvolvimento com Django. Se você entende bem isso, fica muito mais fácil trabalhar com dados, cadastros, APIs e objetos. Pense nelas como peças diferentes de um carro: cada uma tem sua função. Misturar tudo sem entender é tipo tentar consertar um Fiat Marea 1999 no escuro — até anda, mas ninguém confia no resultado.