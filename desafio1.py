usuarios = []


try:

    def usuario():  

        nome = str(input("Nome do jogador: "))
        partidas_jogadas = int(input(f"Quantas partidas o {nome} jogou? "))
        gols = []

        
        c = 0

        for i in range(partidas_jogadas):

            c += 1
            g1 = int(input(f"Quantos gols na partida {c}: "))

            gols.append(g1)

        golosTotal = sum(gols)


        usuario = {
            "nome": nome,
            "gols": gols,
            "Golos tota": golosTotal
            
        }

        usuarios.append(usuario)

        print("=-"*50)
        print(usuarios)
        print("=-"*50)
        print("\n")

        print("Nome do jogador: ", nome)
        print("O campo gols tem o valor: ", gols)
        print("O campo total tem o valor: ", golosTotal)

        print("\n")

        print("=-"*50)

        c = 0
        for g in gols:
            c += 1
            print(f"Na partida {c} marcou {g} gols")

        print("=-"*50)



        

except:
    print("Erro!!!")

usuario()
