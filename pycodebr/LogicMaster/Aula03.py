# ==============================================================================
# Script Python: Operadores Aritméticos
# ==============================================================================

print("--- DEMONSTRAÇÃO DE OPERADORES ARITMÉTICOS ---\n")

# --- ENTRADA DE DADOS ---
# Solicitamos ao usuário dois números decimais (float).
num_1 = float(input('Informe o primeiro número: '))
num_2 = float(input('Informe o segundo número: '))

print("\n--- RESULTADOS ---")

# ==========================================
# OPERADOR: +
# NOME: Adição (Corrigido da imagem)
# FUNÇÃO (Refinada): Realiza a soma de ambos operandos.
# ==========================================
result_soma = num_1 + num_2
print(f"Soma (+): {result_soma}")

# ==========================================
# OPERADOR: -
# NOME: Subtração
# FUNÇÃO (Refinada): Realiza a subtração de ambos operandos.
# ==========================================
result_sub = num_1 - num_2
print(f"Subtração (-): {result_sub}")

# ==========================================
# OPERADOR: *
# NOME: Multiplicação (Corrigido da imagem)
# FUNÇÃO (Refinada): Realiza a multiplicação de ambos operandos.
# ==========================================
result_mult = num_1 * num_2
print(f"Multiplicação (*): {result_mult}")

# ==========================================
# OPERADOR: /
# NOME: Divisão (Corrigido da imagem)
# FUNÇÃO (Refinada): Realiza a Divisão de ambos operandos (retornando um valor flutuante).
# ==========================================
# OBSERVAÇÃO: se o segundo número for 0, a divisão por zero não existe.
# Em vez de deixar o programa quebrar com um erro (ZeroDivisionError),
# exibimos uma mensagem explicando o motivo.
if num_2 == 0:
    print("Divisão (/): impossível dividir por zero")
else:
    result_div = num_1 / num_2
    print(f"Divisão (/): {result_div}")

# ==========================================
# OPERADOR: //
# NOME: Divisão inteira (Corrigido da imagem)
# FUNÇÃO (CORRIGIDA DA IMAGEM): Realiza a divisão e retorna apenas a parte inteira (quociente),
# descartando a parte decimal do resultado.
#
# Exemplo: 7 / 2 = 3.5, mas 7 // 2 = 3.
# ==========================================
# Mesma proteção contra a divisão por zero do operador /.
if num_2 == 0:
    print("Divisão Inteira (//): impossível dividir por zero")
else:
    result_divint = num_1 // num_2
    # ERRO DE VARIÁVEL CORRIGIDO AQUI: A variável no print original era 'result_divit' (faltava o 'n').
    print(f"Divisão Inteira (//): {result_divint}")

# ==========================================
# OPERADOR: %
# NOME: Módulo
# FUNÇÃO (Refinada): Retorna o resto da divisão de ambos operandos.
# ==========================================
# O resto também não existe quando o divisor é 0.
if num_2 == 0:
    print("Módulo (%): impossível dividir por zero")
else:
    result_modulo = num_1 % num_2
    print(f"Módulo (%): {result_modulo}")

# ==========================================
# OPERADOR: **
# NOME: Exponenciação
# FUNÇÃO (Refinada): Retorna o resultado da elevação da potência pelo outro (num_1 elevado a num_2).
# ==========================================
result_expo = num_1 ** num_2
print(f"Exponenciação (**): {result_expo}")

print("\n--- FIM DO PROGRAMA ---")