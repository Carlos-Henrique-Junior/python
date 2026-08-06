# Python, `pip` e `venv`

Carlos Henrique, antes de sair só “arrumando o texto”, pensa numa coisa: **esse material está ensinando ferramenta ou está ensinando organização de projeto?**  
No Django Master, o mais importante aqui é o aluno entender **por que** usar `pip`, `requirements.txt` e ambiente virtual. O conteúdo abaixo melhora justamente isso.

---

## O que é o `pip`?

> O `pip` é o gerenciador de pacotes do Python.

O `pip` é uma ferramenta usada para **instalar, remover e atualizar pacotes** em projetos Python.

Esses pacotes podem ser:

- bibliotecas criadas por outras pessoas;
- utilitários da comunidade;
- dependências que o seu projeto precisa para funcionar.

## Comandos importantes do `pip`

- `pip install`: instala um pacote.
- `pip uninstall`: remove um pacote.
- `pip freeze`: mostra as dependências instaladas no ambiente.
- `pip freeze > requirements.txt`: salva a lista de dependências em um arquivo `requirements.txt`.

## Para que serve o `requirements.txt`?

O arquivo `requirements.txt` é usado para **registrar as dependências do projeto**.

Ele facilita:

- compartilhar o projeto com outras pessoas;
- recriar o mesmo ambiente em outra máquina;
- instalar tudo de uma vez com um único comando.

---

## Ambiente virtual (`venv` / `virtualenv`)

> Um ambiente virtual é um espaço isolado para cada projeto Python.

Ele permite que cada projeto tenha suas próprias dependências, sem misturar bibliotecas de um projeto com outro.

Aqui é vida real: é o tipo de coisa que evita uma bagunça generalizada no computador. Sem ambiente virtual, seu Python vira um **Fiat Marea 1999** com peças de vários carros misturadas.

## Por que usar ambiente virtual?

- isola as dependências de cada projeto;
- evita conflitos entre versões de pacotes;
- ajuda a manter o ambiente de desenvolvimento organizado;
- facilita a reprodução do projeto em outra máquina.

## Criando um ambiente virtual

```bash
python -m venv nome_do_projeto
source nome_do_projeto/bin/activate
deactivate
```

## Explicando os comandos

- `python -m venv nome_do_projeto`: cria o ambiente virtual.
- `source nome_do_projeto/bin/activate`: ativa o ambiente virtual no Linux ou macOS.
- `deactivate`: desativa o ambiente virtual.

> No Windows, o comando de ativação pode mudar.

---

## Fluxo básico de uso

1. criar o ambiente virtual;
2. ativar o ambiente;
3. instalar os pacotes com `pip`;
4. registrar as dependências em `requirements.txt`;
5. recriar o ambiente quando necessário.

---

## Resumo

O `pip` cuida da instalação dos pacotes Python, e o ambiente virtual garante que cada projeto fique isolado e organizado.

Juntos, eles ajudam a manter o desenvolvimento mais limpo, previsível e profissional.