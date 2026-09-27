# Estruturas Condicionais ELSE

idade = int(input('Informe a sua idade '))

if idade >= 18:
    print('é maior de idade, já pode consumir bebida alcoólica e tirar CNH')
else:
    print('é menor de idade, filhinho(a) da mamãe e do papai')


# if: verifica a primeira condição.
# elif: verifica uma NOVA condição caso o if anterior seja falso.
# else: não possui condição; é executado quando nenhuma das condições anteriores é verdadeira.