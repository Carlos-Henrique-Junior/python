# Pede as três notas do aluno para o usuário.
# O comando float() garante que as notas possam ter números quebrados (como 7.5 ou 8.2).
nota_1 = float(input('Informe a primeira nota: '))
nota_2 = float(input('Informe a segunda nota: '))
nota_3 = float(input('Informe a terceira nota: '))

# Soma as três notas e divide o total por 3 para encontrar a média.
# Os parênteses são fundamentais aqui para forçar o Python a somar tudo antes de fazer a divisão.
media = (nota_1 + nota_2 + nota_3) / 3

# A função round() pega a média e arredonda o valor para ter no máximo 2 casas decimais.
media = round(media, 2)

# Exibe o resultado final na tela.
# O str() é necessário para converter o valor matemático em texto e juntá-lo com a frase anterior.
print ('Média final: ' + str(media))

# O bloco abaixo avalia a situação do aluno com base na nota final.
if media >= 7:
    # Se a nota for 7 ou superior, a condição é atendida e o aluno passa direto.
    print ('Aprovado')
elif media >= 5:
    # Se o código chegou aqui, significa que a nota é menor que 7. 
    # O "elif" verifica se, mesmo sendo menor que 7, ela ainda é igual ou maior que 5.
    print ('Recuperação')
else:
    # O "else" captura qualquer nota que tenha sobrado, ou seja, tudo que for estritamente menor que 5.
    print ('Reprovado')