# ==============================================================================
# CURSO PRÁTICO DE OPERADORES LÓGICOS EM PYTHON
# Do Básico ao Intermediário
# ==============================================================================

print("=" * 70)
print("OPERADORES LÓGICOS EM PYTHON")
print("=" * 70)

# ==============================================================================
# NÍVEL 1 - O QUE É TRUE E FALSE
# ==============================================================================

print("\n[NÍVEL 1] BOOLEANOS\n")

print("True significa Verdadeiro")
print("False significa Falso\n")

print(f"Valor True  = {True}")
print(f"Valor False = {False}")

# ==============================================================================
# NÍVEL 2 - OPERADOR AND
# ==============================================================================

print("\n" + "=" * 70)
print("[NÍVEL 2] OPERADOR AND")
print("=" * 70)

print("""
TABELA VERDADE DO AND

| A     | B     | A and B |
|-------|-------|----------|
| True  | True  | True     |
| True  | False | False    |
| False | True  | False    |
| False | False | False    |
""")

print("Testes:")

print(f"True and True   = {True and True}")
print(f"True and False  = {True and False}")
print(f"False and True  = {False and True}")
print(f"False and False = {False and False}")

# ==============================================================================
# NÍVEL 3 - OPERADOR OR
# ==============================================================================

print("\n" + "=" * 70)
print("[NÍVEL 3] OPERADOR OR")
print("=" * 70)

print("""
TABELA VERDADE DO OR

| A     | B     | A or B |
|-------|-------|---------|
| True  | True  | True    |
| True  | False | True    |
| False | True  | True    |
| False | False | False   |
""")

print("Testes:")

print(f"True or True   = {True or True}")
print(f"True or False  = {True or False}")
print(f"False or True  = {False or True}")
print(f"False or False = {False or False}")

# ==============================================================================
# NÍVEL 4 - OPERADOR NOT
# ==============================================================================

print("\n" + "=" * 70)
print("[NÍVEL 4] OPERADOR NOT")
print("=" * 70)

print("""
TABELA VERDADE DO NOT

| A     | not A |
|-------|-------|
| True  | False |
| False | True  |
""")

print("Testes:")

print(f"not True  = {not True}")
print(f"not False = {not False}")

# ==============================================================================
# NÍVEL 5 - COMPARAÇÕES
# ==============================================================================

print("\n" + "=" * 70)
print("[NÍVEL 5] OPERADORES DE COMPARAÇÃO")
print("=" * 70)

a = 10
b = 20

print(f"a = {a}")
print(f"b = {b}\n")

print(f"a == b  -> {a == b}")
print(f"a != b  -> {a != b}")
print(f"a > b   -> {a > b}")
print(f"a < b   -> {a < b}")
print(f"a >= b  -> {a >= b}")
print(f"a <= b  -> {a <= b}")

# ==============================================================================
# NÍVEL 6 - COMPARAÇÃO + LÓGICA
# ==============================================================================

print("\n" + "=" * 70)
print("[NÍVEL 6] JUNTANDO COMPARAÇÃO E LÓGICA")
print("=" * 70)

idade = 22
tem_carteira = True

pode_dirigir = (idade >= 18) and tem_carteira

print(f"Idade: {idade}")
print(f"Tem carteira? {tem_carteira}")
print(f"Pode dirigir? {pode_dirigir}")

# ==============================================================================
# NÍVEL 7 - ARITMÉTICO + COMPARAÇÃO + AND
# ==============================================================================

print("\n" + "=" * 70)
print("[NÍVEL 7] NÚMERO PAR E MAIOR QUE 10")
print("=" * 70)

numero = 14

eh_par = (numero % 2 == 0)
maior_que_10 = (numero > 10)

resultado = eh_par and maior_que_10

print(f"Número: {numero}")
print(f"É par? {eh_par}")
print(f"É maior que 10? {maior_que_10}")
print(f"Resultado final: {resultado}")

# ==============================================================================
# NÍVEL 8 - APROVAÇÃO DE EMPRÉSTIMO
# ==============================================================================

print("\n" + "=" * 70)
print("[NÍVEL 8] EMPRÉSTIMO")
print("=" * 70)

salario = 3000
despesas = 2500
score_bom = True

sobra = salario - despesas

aprovado = (sobra >= 800) or score_bom

print(f"Salário: R$ {salario}")
print(f"Despesas: R$ {despesas}")
print(f"Sobra: R$ {sobra}")
print(f"Score bom? {score_bom}")
print(f"Empréstimo aprovado? {aprovado}")

# ==============================================================================
# NÍVEL 9 - E-COMMERCE
# ==============================================================================

print("\n" + "=" * 70)
print("[NÍVEL 9] FRETE GRÁTIS")
print("=" * 70)

quantidade = 3
preco = 50

cliente_premium = False

total = quantidade * preco

frete_gratis = cliente_premium or (total >= 200)

print(f"Total da compra: R$ {total}")
print(f"Cliente premium? {cliente_premium}")
print(f"Frete grátis? {frete_gratis}")
print(f"Vai pagar frete? {not frete_gratis}")

# ==============================================================================
# NÍVEL 10 - LOGIN DE SISTEMA
# ==============================================================================

print("\n" + "=" * 70)
print("[NÍVEL 10] CONTROLE DE ACESSO")
print("=" * 70)

usuario = "Carlos"
senha_correta = True
conta_bloqueada = False

acesso = senha_correta and not conta_bloqueada

print(f"Usuário: {usuario}")
print(f"Senha correta? {senha_correta}")
print(f"Conta bloqueada? {conta_bloqueada}")
print(f"Acesso permitido? {acesso}")

# ==============================================================================
# NÍVEL 11 - EXPRESSÕES COMPLEXAS
# ==============================================================================

print("\n" + "=" * 70)
print("[NÍVEL 11] EXPRESSÕES COMPLEXAS")
print("=" * 70)

idade = 17
acompanhado_responsavel = True

entrada_show = (idade >= 18) or acompanhado_responsavel

print(f"Idade: {idade}")
print(f"Acompanhado? {acompanhado_responsavel}")
print(f"Pode entrar no show? {entrada_show}")

# ==============================================================================
# NÍVEL 12 - DESAFIO FINAL
# ==============================================================================

print("\n" + "=" * 70)
print("[NÍVEL 12] DESAFIO FINAL")
print("=" * 70)

nota = 8
frequencia = 90
pendencia_financeira = False

aprovado = (
    (nota >= 7)
    and
    (frequencia >= 75)
    and
    (not pendencia_financeira)
)

print(f"Nota: {nota}")
print(f"Frequência: {frequencia}%")
print(f"Possui pendência? {pendencia_financeira}")
print(f"Aluno aprovado? {aprovado}")

# ==============================================================================
# RESUMO FINAL
# ==============================================================================

print("\n" + "=" * 70)
print("RESUMO")
print("=" * 70)

print("""
AND -> Todas as condições precisam ser verdadeiras.

OR  -> Pelo menos uma condição precisa ser verdadeira.

NOT -> Inverte o resultado.

Ordem comum:
1. Aritmética
2. Comparação
3. Operadores Lógicos

Exemplo:

(10 % 2 == 0) and (10 > 5)

1. 10 % 2 = 0
2. 0 == 0 -> True
3. 10 > 5 -> True
4. True and True -> True
""")

print("\nFIM DO CURSO PRÁTICO!")