# Importa funções matemáticas prontas:
# sqrt -> raiz quadrada
# pow  -> potência (a elevado a b)
from math import sqrt
from math import pow

# Importa unicodedata para "normalizar" texto
# Ex: "adição" -> "adicao" (remove acentos)
import unicodedata


# ---------------------------------------------------------
# Função para converter input em número (float)
# - Troca vírgula por ponto (muito comum no Brasil)
# - Converte para float
# Ex: "3,5" -> 3.5
def formatar_numero(numero):
    numero = numero.replace(',', '.')
    return float(numero)


# ---------------------------------------------------------
# Funções das operações (cada uma recebe a e b)
# e retorna o resultado da conta.
def somar(a, b):
    return a + b

def subtrair(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    return a / b

def potencia(a, b):
    return pow(a, b)


# Raiz quadrada usa apenas 1 número (a)
def raiz_quadrada(a):
    return sqrt(a)


# ---------------------------------------------------------
# Função para padronizar o texto da operação digitada
# Ela faz:
# 1) remove acentos (adição -> adicao)
# 2) remove espaços extras do começo/fim
# 3) coloca tudo minúsculo
def formatar_operacao(texto):
    return (
        unicodedata.normalize('NFD', texto)   # separa acento da letra (á -> a + ´)
        .encode('ascii', 'ignore')            # ignora o acento, fica só a letra
        .decode('utf-8')                      # volta para string normal
        .strip()                              # remove espaços no começo/fim
        .lower()                              # tudo minúsculo
    )


# ---------------------------------------------------------
# DICIONÁRIO DE OPERAÇÕES
# Aqui você mapeia:
# chave (nome da operação) -> dados da operação
#
# Para as operações com 2 números:
# - 'funcao': referência da função que calcula
# - 'simbolo': texto/símbolo para imprimir o resultado mais bonito
#
# OBS: você colocou 'raiz' aqui também, mas seu fluxo principal
# trata raiz separadamente (if escolha == 'raiz'), então esse item
# não é usado no código atual (está "sobrando").
operacoes = {
    'adicao': {
        'funcao': somar,
        'simbolo': '+'
    },
    'subtracao': {
        'funcao': subtrair,
        'simbolo': '-'
    },
    'multiplicacao': {
        'funcao': multiplicar,
        'simbolo': 'x'
    },
    'divisao': {
        'funcao': dividir,
        'simbolo': '/'
    },
    'potencia': {
        'funcao': potencia,
        'simbolo': 'ao quadrado'  # Obs: isso é texto, não símbolo matemático (poderia ser '^')
    },

    'raiz': raiz_quadrada  # OBS: não usado no fluxo principal atual
}


# ===================== FLUXO PRINCIPAL =====================

# Exibe o menu da calculadora
print('\n╔════════════════════════════╗')
print('║        CALCULADORA         ║')
print('╠════════════════════════════╣')
print('║     → Adição               ║')
print('║     → Subtração            ║')
print('║     → Multiplicação        ║')
print('║     → Divisão              ║')
print('║     → Potência             ║')
print('║     → Raiz                 ║')
print('╚════════════════════════════╝\n')


# Lê a operação digitada pelo usuário e formata
# Ex: "Adição", "adição", "  adição  " -> "adicao"
escolha = formatar_operacao(input('Insira a operação desejada (EX: adição): '))


# Validação:
# Enquanto a operação digitada NÃO estiver na lista de opções válidas,
# o programa pede novamente.
while escolha not in ['adicao', 'subtracao', 'multiplicacao', 'divisao', 'potencia', 'raiz']:
    print('Operação inválida !')
    escolha = formatar_operacao(input('Insira a operação desejada (EX: adição): '))


# ---------------------------------------------------------
# CASO 1: RAIZ QUADRADA (usa 1 número)
if escolha == 'raiz':
    number1 = formatar_numero(input('Insira o número para calcular sua raiz quadrada: '))

    # Aqui você decidiu não permitir raiz de 0 ou negativos
    # (matematicamente raiz de 0 existe e é 0, mas você restringiu,
    # então está ok se for uma regra do seu programa)
    if number1 <= 0:
        print('Não é possível calcular a raiz de números menores ou iguais a zero !')

    else:
        resultado = raiz_quadrada(number1)
        print(f'O raiz quadrada de {number1} é = {resultado:.2f}')


# ---------------------------------------------------------
# CASO 2: Todas as outras operações (usam 2 números)
else:
    number1 = formatar_numero(input('Insira o 1° número: '))
    number2 = formatar_numero(input('Insira o 2° número: '))

    # Tratamento especial para divisão por zero
    if escolha == 'divisao' and number2 == 0:
        print('Não é possível dividir por zero')

    else:
        # Aqui acontece a "mágica" do dicionário:
        # - operacoes[escolha] busca o "pacote" da operação escolhida
        # Ex: escolha = 'adicao' -> consulta = {'funcao': somar, 'simbolo': '+'}
        consulta = operacoes[escolha]

        # Pega a função do pacote (somar, subtrair, etc.)
        funcao = consulta['funcao']

        # Pega o símbolo/texto para imprimir bonito
        simbolo_operacao = consulta['simbolo']

        # Executa a função com os dois números e guarda o resultado
        resultado = funcao(number1, number2)

        # Exibe a conta formatada
        print(f'o resultado de {number1} {simbolo_operacao} {number2} é = {resultado}')
