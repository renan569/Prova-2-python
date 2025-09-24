# Criando um dicionário para armazenar informações de um contato
contato = {}

# Solicitando informações ao usuário
contato["nome"] = input("Digite o nome do contato: ")
contato["telefone"] = input("Digite o telefone do contato: ")
contato["email"] = input("Digite o email do contato: ")

# Exibindo o conteúdo do dicionário
print("\n📒 Informações do contato:")
print(f"Nome: {contato['nome']}")
print(f"Telefone: {contato['telefone']}")
print(f"Email: {contato['email']}")
