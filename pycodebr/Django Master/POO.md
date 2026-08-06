# Resumo de POO

> **POO (Programação Orientada a Objetos)** é um paradigma de programação que organiza o código a partir de **objetos** que representam coisas do mundo real ou elementos do sistema.

## Introdução

Carlos Henrique, esse assunto entra na parte de Python do curso, antes de aplicações mais avançadas com Django e APIs.

A ideia da POO é **tirar um pouco o foco de funções soltas e organizar o código em estruturas mais próximas da realidade**.  
Em vez de pensar só em ações, você passa a pensar em **objetos**, que têm:

- **dados**;
- **comportamentos**.

Aqui é vida real: em vez de tratar tudo como uma planilha bagunçada, você organiza como se estivesse separando peças de um carro, cada uma com sua função. Até um Marea 1999 sofre menos quando a lógica está organizada.

## Conceitos principais

### O que é um objeto

Um **objeto** é uma representação de algo do mundo real ou do sistema.

Ele costuma ter:

- **atributos**: características;
- **métodos**: ações ou comportamentos.

Exemplo de objeto:

- `Filme`
- `Carro`
- `Cliente`
- `Usuário`

### O que é uma classe

A **classe** é o molde que define como os objetos serão criados.

> A classe é como um projeto; o objeto é a materialização desse projeto.

Se você tem uma classe `Carro`, dela podem surgir vários objetos:

- carro 1;
- carro 2;
- carro 3.

Cada um pode ter valores diferentes, mas todos seguem a mesma estrutura.

### Atributos

Os **atributos** são as características do objeto.

Exemplo em um objeto `Filme`:

- título;
- resumo;
- gênero;
- atores.

### Métodos

Os **métodos** representam as ações que o objeto pode realizar.

Exemplo:

- cadastrar;
- exibir;
- calcular;
- validar.

### Instanciação

Criar um objeto a partir de uma classe é chamado de **instanciar**.

Ou seja:

- você define a classe;
- depois cria uma instância dela.

## Exemplo prático

Imagine uma classe `Filme`:

- atributo: `titulo`
- atributo: `resumo`
- método: `exibir_dados()`

```python
class Filme:
    def __init__(self, titulo, resumo):
        self.titulo = titulo
        self.resumo = resumo

    def exibir_dados(self):
        print(self.titulo, self.resumo)
```

Criando um objeto:

```python
filme1 = Filme("Rocky", "Um boxeador luta para provar seu valor")
filme1.exibir_dados()
```

## Pontos de atenção

- **Classe** é o molde;
- **Objeto** é a instância criada a partir da classe;
- **Atributos** são características;
- **Métodos** são comportamentos;
- POO ajuda a deixar o código mais organizado, reaproveitável e próximo da realidade;
- Em Django, esse conceito aparece bastante em **models**, **views** e outras partes da estrutura do projeto.

## Resumo

- **POO** organiza o código em torno de objetos;
- **Objetos** têm atributos e métodos;
- **Classes** são os moldes que criam os objetos;
- A POO facilita organização, manutenção e reutilização de código;
- No curso Django Master, esse conceito é base para entender melhor Python e a estrutura do Django.