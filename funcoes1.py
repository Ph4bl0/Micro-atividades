# 1. Defina uma função chamada “imprimir_variavel”.
# Os parênteses vazios () indicam que ela não recebe parâmetros.
def imprimir_variavel():
    # 2. No escopo da função, crie uma variável chamada texto.
    # Esta variável só existe dentro desta função.
    texto = 'Olá, funções em Python'
    
    # 3. Imprima na tela o valor da variável texto.
    print(texto)

# 4. Fora do escopo da função, faça a chamada da mesma.
# Esta linha é que efetivamente executa o código dentro da função.
print("O programa vai chamar a função agora...")
imprimir_variavel()
print("A função já foi executada.")