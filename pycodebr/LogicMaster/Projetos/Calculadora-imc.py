# ==============================================================================
# CALCULADORA DE IMC (ÍNDICE DE MASSA CORPORAL)
# ==============================================================================
# Este programa solicita o peso e a altura do usuário, calcula o IMC
# e informa em qual faixa de classificação ele se encontra.
# ==============================================================================

# Solicita o peso do usuário em quilogramas.
peso = float(input('Informe o seu peso em KG: '))

# Solicita a altura do usuário em metros.
altura = float(input('Informe a sua altura: '))

# ==============================================================================
# VALIDAÇÃO DA ALTURA
#
# Uma altura igual a zero (ou negativa) é inválida e faria o cálculo
# quebrar com um erro de divisão por zero (ZeroDivisionError).
# Por isso, o cálculo e a classificação só acontecem com uma altura válida.
# ==============================================================================

if altura <= 0:
    print('Altura inválida: informe um valor maior que zero.')

else:
    # Calcula o IMC utilizando a fórmula:
    # IMC = peso / (altura²)
    imc = peso / (altura ** 2)

    # Arredonda o resultado para duas casas decimais.
    imc = round(imc, 2)

    # Exibe o valor do IMC para o usuário.
    print('Seu IMC é: ' + str(imc))

    # ==============================================================================
    # CLASSIFICAÇÃO DO IMC
    #
    # O Python verifica as condições de cima para baixo.
    # Assim que encontra uma condição verdadeira, executa aquele bloco
    # e ignora todas as demais condições.
    # ==============================================================================

    # Se o IMC for menor que 18.5.
    if imc < 18.5:
        print('Abaixo do peso')

    # Se o IMC não for menor que 18.5, mas for menor que 25.
    elif imc < 25:
        print('Peso normal')

    # Se o IMC não atender às condições anteriores, mas for menor que 30.
    elif imc < 30:
        print('Sobrepeso')

    # Se o IMC não atender às condições anteriores, mas for menor que 35.
    elif imc < 35:
        print('Obesidade Grau 1')

    # Se o IMC não atender às condições anteriores, mas for menor que 40.
    elif imc < 40:
        print('Obesidade Grau 2')

    # Caso nenhuma das condições anteriores seja verdadeira,
    # significa que o IMC é igual ou superior a 40.
    else:
        print('Obesidade Mórbida')
