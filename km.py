usuarios = []

def adicionar_usuario():
    nome = input("Digite o nome: ")
    idade = int(input("Digite a idade: "))

    usuario = {
        "nome": nome,
        "idade": idade
    }

    usuarios.append(usuario)

adicionar_usuario()
print(usuarios)
