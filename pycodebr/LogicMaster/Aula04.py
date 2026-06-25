# ==============================================================================
# Script Python: Operadores de Comparação
# ==============================================================================
# Este script demonstra o uso dos operadores de comparação.
# O resultado de qualquer comparação sempre retorna um valor Booleano (True or false )
# ==============================================================================

print("INÍCIO DO TESTE DE COMPARAÇÕES\n")

# Solicitamos dois números para podermos compará-los
num_1 = float(input('Informe o primeiro número: '))
num_2 = float(input('Informe o segundo número: '))

print("\nRESULTADOS DAS COMPARAÇÕES")

# ==========================================
# OPERADOR: ==
# NOME: Igual a
# FUNÇÃO: Verifica se um valor é igual ao outro
# ==========================================
result_igual = num_1 == num_2
print(f"Igual a (==): {result_igual}")

# ==========================================
# OPERADOR: !=
# NOME: Diferente de
# FUNÇÃO: Verifica se um valor é diferente ao outro
# ==========================================
result_diferente = num_1 != num_2
print(f"Diferente de (!=): {result_diferente}")

# ==========================================
# OPERADOR: >
# NOME: Maior que
# FUNÇÃO: Verifica se um valor é maior que outro
# ==========================================
result_maior = num_1 > num_2
print(f"Maior que (>): {result_maior}")

# ==========================================
# OPERADOR: >=
# NOME: Maior ou igual
# FUNÇÃO: Verifica se um valor é maior ou igual ao outro
# ==========================================
result_maior_igual = num_1 >= num_2
print(f"Maior ou igual (>=): {result_maior_igual}")

# ==========================================
# OPERADOR: <
# NOME: Menor que
# FUNÇÃO: Verifica se um valor é menor que outro
# ==========================================
result_menor = num_1 < num_2
print(f"Menor que (<): {result_menor}")

# ==========================================
# OPERADOR: <=
# NOME: Menor ou igual
# FUNÇÃO: Verifica se um valor é menor ou igual ao outro
# ==========================================
result_menor_igual = num_1 <= num_2
print(f"Menor ou igual (<=): {result_menor_igual}")

print("\nFIM DO PROGRAMA")