# Variáveis de Ambiente no Django

> **Variáveis de ambiente** são valores configurados fora do código, no sistema operacional ou no ambiente da aplicação, para deixar o projeto mais seguro e flexível.

## Introdução

Carlos Henrique, com base no material do curso, esse tema aparece para resolver um problema muito prático: **não deixar dados sensíveis expostos no código**.

Na aula, a ideia é mostrar que:

- o código não deve carregar senha, URL secreta ou chave importante diretamente;
- essas informações devem ficar em um **arquivo `.env`** ou no ambiente do sistema;
- a aplicação lê esses valores quando precisa.

Aqui é vida real: isso evita que seu projeto fique com informações sensíveis expostas, como se fosse deixar a chave da casa embaixo do tapete do Marea 1999 e torcer para ninguém achar.

## Conceitos principais

### O que são variáveis de ambiente

Pelo conteúdo da aula:

- são variáveis configuradas no **sistema operacional** ou no **ambiente onde a aplicação roda**;
- elas guardam valores como **URL, senha, chave secreta e configurações**;
- ajudam a manter o código mais limpo e seguro.

### Arquivo `.env`

Na prática, o curso mostra que geralmente se cria um arquivo chamado **`.env`** na raiz do projeto.

> Esse arquivo serve para armazenar as variáveis de ambiente da aplicação.

Ele começa com ponto para ficar como arquivo oculto em muitos sistemas.

### Por que usar

O uso de variáveis de ambiente serve para:

- **proteger dados sensíveis**;
- **evitar expor valores diretamente no código**;
- **facilitar mudanças entre ambientes**;
- **organizar melhor a configuração da aplicação**.

## Como criar variáveis de ambiente

### No Linux

No Linux, o comando usado na aula é:

```bash
export NOME_DA_VARIAVEL=valor
```

Exemplo:

```bash
export DEBUG=True
```

### No Windows

No Windows, o comando citado no material é:

```bash
set NOME_DA_VARIAVEL valor
```

Exemplo:

```bash
set DEBUG True
```

### No macOS

No macOS, o processo segue a mesma lógica do Linux, usando `export` no terminal:

```bash
export DEBUG=True
```

## Exemplo prático

### Criando um arquivo `.env`

Na raiz do projeto, crie um arquivo chamado `.env`:

```env
SECRET_KEY=abc123
DEBUG=True
```

### Lendo a variável no Python

```python
import os

secret_key = os.getenv("SECRET_KEY")
debug = os.getenv("DEBUG")
```

Nesse exemplo:

- `os.getenv()` tenta buscar o valor da variável no ambiente;
- se a variável existir, o valor é retornado;
- se não existir, o resultado pode ser `None`.

## Pontos de atenção

- **Não deixe dados sensíveis no código**;
- O arquivo `.env` normalmente fica na **raiz do projeto**;
- No Linux e no macOS, usa-se `export`;
- No Windows, o material cita `set`;
- As variáveis de ambiente ajudam na **segurança e na organização** do projeto.

## Resumo

- Variáveis de ambiente guardam dados fora do código;
- No curso, elas são colocadas em um arquivo `.env`;
- No Linux e no macOS, usa-se `export`;
- No Windows, o material mostra o comando `set`;
- Isso evita expor valores sensíveis e melhora a estrutura do projeto.