# Captura os dados financeiros inseridos pelo usuário.
# A função float() converte o texto para um número decimal, permitindo o cálculo de valores com centavos.
valor_pago = float(input('Informe o valor pago: '))
valor_investido = float(input('Informe o valor investido: '))
valor_venda = float(input('Informe o valor da venda : '))

# Calcula as despesas da operação somando o valor pago inicialmente com os investimentos feitos.
custo_total = valor_pago + valor_investido

# Encontra o resultado financeiro subtraindo os custos totais do valor arrecadado na venda.
lucro = valor_venda - custo_total

# Exibe o resumo financeiro na tela. 
# A função str() converte os números calculados de volta para texto para que possam ser combinados com a frase "R$ ".
print ('Custo total: R$ ' + str(custo_total))
print ('Lucro obtido: R$ ' + str(lucro))

# Avalia o valor final do lucro para determinar o desfecho do negócio.
if lucro > 0:
    # Se o número for positivo (maior que zero), significa que sobrou dinheiro.
    print ('Resultado: Lucro na venda!')
elif lucro < 0:
    # Se o número for negativo (menor que zero), os custos foram maiores que a venda.
    print ('Resultado: Prejuízo na venda!')
else:
    # O "else" cobre o único cenário restante (lucro igual a zero), onde não se ganha nem se perde.
    print ('Resultado: Empate!')