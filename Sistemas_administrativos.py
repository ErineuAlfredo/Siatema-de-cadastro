usuarios = []


def cadastra_usuario():

        nome = input("Nome👨: ")
        idade = input("Idade📅: ")
        imail = input("Imail📱: ")

        for user in usuarios:

            if imail == user["imail"]:

                print("Imail repetido!!")

                while imail == user["imail"]:

                    imail = input("Insira outro imail: ")      

        novos_usuario = {

                 "nome": nome,
                 "idade": idade,
                 "imail": imail
             }

        usuarios.append(novos_usuario)

    




def listar_user():

    print("="*50)
    print("TODOS USUÁRIOS\n\n")

    c = 0

    for user in usuarios:

        c += 1

        

        print(f"\033[32mUsuario {c}\033[0m")
        print("_"*30)
        print("\n")
        print(f"Nome: {user["nome"]}")
        print(f"Idade: {user["idade"]}")
        print(f"Contacto: {user["imail"]}")
        print("\n")

    print("\n\n")

    print("="*50)

def remover_user():
    
    remove = input("Digite o imail do usuário: ")
    global usuarios
    usuarios = [u for u in usuarios if u["imail"] != remove]

    print("="*30)
    print(f"Usuário '{remove}' removido com sucesso!.")
    print("="*30)




while True:

    print("="*40)
    print("1 - Cadastrar usuário")
    print("2 - Ver usuário")
    print("3 - Remover usuário")
    print("="*40)
    print("\nEscolha uma opção ou digete S para sair")
    menu = input(">>>")

    print("-"*40)
    print("-"*40)


    if menu == "sair":

        break

    elif int(menu) == 1:

        cadastra_usuario()

    elif int(menu) == 2:

        listar_user()

    elif int(menu) == 3:

        remover_user()








    
        
             


