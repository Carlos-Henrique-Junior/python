# Resumo de Herança, Polimorfismo de Classe e Polimorfismo de Interface

> **Herança** e **polimorfismo** são conceitos de POO usados para reaproveitar código e permitir que classes diferentes se comportem de formas diferentes a partir de uma mesma base.

## Introdução

Carlos Henrique, esse é um tema importante da parte de **POO em Python** dentro da trilha do curso Django Master.

A lógica aqui é bem importante de entender antes de avançar:

- **herança** permite que uma classe receba características de outra;
- **polimorfismo de classe** é o caso mais básico, em que classes filhas sobrescrevem métodos da classe base;
- **polimorfismo de interface** é um passo além, quando diferentes classes expõem a mesma “interface” de uso, mas com implementações próprias.

Aqui é vida real: é como ter vários carros da mesma família, mas cada um com comportamento diferente no detalhe. A base é a mesma, mas a execução muda.

## Conceitos principais

### Herança

A **herança** permite que uma classe filha herde atributos e métodos de uma classe pai.

Isso evita repetir código e ajuda a organizar melhor a estrutura do sistema.

No contexto da aula, a herança aparece como a base para entender os tipos de polimorfismo.

### Polimorfismo de classe

O **polimorfismo de classe** é o tipo mais básico citado na aula.

Ele acontece quando:

- você tem uma **classe base**;
- cria **classes específicas** que herdam dessa base;
- sobrescreve métodos e propriedades em cada classe filha;
- faz a mesma função se comportar de forma diferente em cada classe.

O professor comenta que esse é o polimorfismo mais simples de entender.

> A mesma estrutura base pode executar ações diferentes dependendo da classe filha.

### Polimorfismo de interface

O **polimorfismo de interface** é apresentado como uma evolução do conceito anterior.

A ideia é que diferentes classes tenham a mesma forma de uso, ou seja, a mesma “interface”, mas com implementação própria.

Na fala da aula, isso é mostrado como algo mais avançado e também mais eficiente, porque evita duplicação desnecessária de código.

O ponto principal é:

- a chamada da função pode ser a mesma;
- mas o comportamento interno muda conforme a classe.

## Exemplo prático

Pelo material da referência, o professor destaca que:

- há uma **classe base**;
- existem classes específicas que herdam dela;
- os métodos e propriedades são sobrescritos conforme a necessidade;
- o `__init__` é o **método construtor**, usado para passar os dados necessários ao criar o objeto.

Exemplo conceitual:

```python
class Animal:
    def falar(self):
        print("Som genérico")

class Cachorro(Animal):
    def falar(self):
        print("Latindo")

class Gato(Animal):
    def falar(self):
        print("Miando")
```

Nesse exemplo:

- `Animal` é a classe base;
- `Cachorro` e `Gato` herdam de `Animal`;
- cada uma sobrescreve `falar()`;
- a mesma chamada executa comportamentos diferentes.

## Pontos de atenção

- **Herança** é a base para reaproveitar código;
- **Polimorfismo de classe** acontece quando classes filhas sobrescrevem métodos da classe pai;
- **Polimorfismo de interface** foca em classes diferentes com a mesma forma de uso;
- O `__init__` é o construtor da classe;
- A aula destaca que o polimorfismo de interface é mais avançado e pode evitar duplicação de código;
- Esse tema é importante para entender POO com mais profundidade no curso.

## Resumo

- **Herança**: uma classe recebe características de outra;
- **Polimorfismo de classe**: classes filhas sobrescrevem métodos da classe base;
- **Polimorfismo de interface**: diferentes classes têm a mesma interface, mas implementações próprias;
- O `__init__` é o construtor usado para inicializar objetos;
- Esses conceitos ajudam a organizar o código e deixar a estrutura mais reutilizável.