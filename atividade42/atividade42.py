# Validação de Login com While
# Permita que o usuário tente fazer login até digitar a senha correta ("1234"). Mostre uma mensagem de erro a cada tentativa incorreta.
senha= 1234
usuario= int(input("Digite a senha:"))
while usuario!=senha:
    usuario= int(input("Senha incorreta. Tente novamente."))
else:
    print("Senha correta.")