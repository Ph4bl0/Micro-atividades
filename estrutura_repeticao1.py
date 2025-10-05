# 1. Crie uma variável chamada entrada_idade e atribua a ela o valor ''.
# Este valor inicial garante que o laço execute pelo menos uma vez.
entrada_idade = ''

# 2. Crie uma instrução while que verifique se o valor atribuído à variável
# entrada_idade é diferente de '0'.
# A função input() retorna uma string, então comparamos com a string '0'.
while entrada_idade != '0':

    # 3. No escopo da instrução while, atribua à variável entrada_idade um input
    # de entrada de dados com o texto ‘Digite um número qualquer ou 0 para sair: ‘
    entrada_idade = input('Digite um número qualquer ou 0 para sair: ')

    # 4. Imprima, na tela, o número digitado pelo usuário.
    # Adicionamos uma condição para não imprimir a mensagem quando o usuário digita '0' para sair.
    if entrada_idade != '0':
        print(f'Número digitado: {entrada_idade}')

# Mensagem final para indicar que o programa saiu do laço com sucesso.
print("\nPrograma encerrado.")