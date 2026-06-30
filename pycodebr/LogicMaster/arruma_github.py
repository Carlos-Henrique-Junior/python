import os
import shutil

def arrumar_e_enviar():
    print("1. Organizando as pastas e arquivos...")
    
    os.makedirs('Projetos', exist_ok=True)
    
    projetos = ['Calculadora-imc.py', 'Vendas-carros.py', 'media-escolar.py']
    for projeto in projetos:
        if os.path.exists(projeto):
            shutil.move(projeto, os.path.join('Projetos', projeto))
            
    if os.path.exists('Variaveis.py'):
        os.rename('Variaveis.py', 'Aula02.py')
        
    for aula in ['Aula09.py', 'Aula10.py']:
        if not os.path.exists(aula):
            with open(aula, 'w', encoding='utf-8') as f:
                pass
                
    print("2. Criando o README...")
    readme_conteudo = """# 🐍 Python - Estudos e Projetos

Bem-vindo ao meu repositório de estudos em Python!

Neste repositório documento minha evolução na linguagem Python por meio de aulas, exercícios e projetos práticos. O objetivo é consolidar os conhecimentos fundamentais da linguagem e construir uma base sólida para atuar nas áreas de Desenvolvimento de Software, Ciência de Dados, Engenharia de Dados e Automação.

---

# 📚 Conteúdo do Repositório

## 📖 Aulas

- ✅ Aula 01 - Introdução ao Mundo da Programação
- ✅ Aula 02 - Variáveis
- ✅ Aula 03 - Primeiros Passos Práticos
- ✅ Aula 04 - Operadores
- ✅ Aula 05 - Operadores Lógicos
- ✅ Aula 06 - Estruturas Condicionais
- ✅ Aula 07 - Exercícios com Estruturas Condicionais
- ✅ Aula 08 - Exercícios Práticos
- ✅ Aula 09 - Estruturas de Repetição
- ✅ Aula 10 - Exercícios com Estruturas de Repetição

---

# 💻 Projetos Desenvolvidos

## 📊 Projeto 01 - Calculadora de IMC

Calcula o Índice de Massa Corporal (IMC) utilizando peso e altura informados pelo usuário.

**Conceitos aplicados:**

- Entrada de dados
- Conversão de tipos
- Operadores matemáticos
- Estruturas condicionais
- Boas práticas de programação

---

## 🚗 Projeto 02 - Calculadora de Venda de Carros

Projeto para praticar cálculos, operadores e estruturas condicionais em um cenário de venda de veículos.

**Conceitos aplicados:**

- Variáveis
- Operadores
- Entrada de dados
- Estruturas condicionais
- Cálculos matemáticos

---

## 🎓 Projeto 03 - Calculadora de Média Escolar

Sistema simples que calcula a média do aluno e informa sua situação.

**Funcionalidades:**

- Recebe as notas
- Calcula a média
- Exibe a situação do aluno
- Aprovado
- Recuperação
- Reprovado

---

# 📂 Estrutura do Projeto

```text
python/
└── pycodebr/
    └── LogicMaster/
        ├── Aula01.py
        ├── Aula02.py         
        ├── Aula03.py
        ├── Aula04.py
        ├── Aula05.py
        ├── Aula06.py
        ├── Aula07.py
        ├── Aula08.py
        ├── Aula09.py
        ├── Aula10.py
        │
        ├── Projetos/
        │   ├── Calculadora-imc.py
        │   ├── Vendas-carros.py
        │   └── media-escolar.py
        │
        └── README.md