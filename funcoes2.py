# 1. Defina uma função chamada “loginUsuario”.
# A variável 'perfil' dentro dos parênteses é o PARÂMETRO da função.
def loginUsuario(perfil):
    # 2. No escopo da função, verifique se o valor do parâmetro é igual a ‘admin’.
    # Usamos .lower() para garantir que a comparação não diferencie maiúsculas e minúsculas.
    if perfil.lower() == 'admin':
        # 3. Caso o valor seja 'admin', imprima a mensagem para o Administrador.
        print('Bem-vindo, Administrador')
    else:
        # 4. Do contrário, imprima a mensagem padrão para Usuário.
        print('Bem-vindo, Usuário')

# 5. Fora do escopo da função, faça a chamada da mesma passando
# diferentes valores como ARGUMENTO.

print("--- Início dos Testes ---")

print("\nTestando com o argumento 'Admin':")
loginUsuario('Admin')  # A saída deve ser de Administrador

print("\nTestando com o argumento 'admin':")
loginUsuario('admin')  # A saída deve ser de Administrador

print("\nTestando com o argumento 'User':")
loginUsuario('User')   # A saída deve ser de Usuário

print("\nTestando com o argumento 'usuário':")
loginUsuario('usuário') # A saída deve ser de Usuário

print("\n--- Fim dos Testes ---")