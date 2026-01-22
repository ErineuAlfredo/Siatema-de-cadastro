lista = []

c = 0
for i in range(10):

    c += 1

    b = int(input(f"Digete o {c}º numero: "))

    lista.append(b)

n1, n2, *outros = lista

print(f"""O primeiro valor digitado foi {n1}\n
      O segundo valor digitado foi {n2}\n
      Esses sao os que ficaram no meio\n
      ==============================\n{outros}
""")
