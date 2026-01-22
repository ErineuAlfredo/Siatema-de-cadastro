par = []

impar = []

while True:
    numero = int(input("Numero: "))

    if numero % 2 == 0:
        par.append(numero)

    else:
        impar.append(numero)

    if numero == 00:
        break

print("Numeros Pares digitados")

for i in par:
    print(i, end=" - ")

print("\n")
print("=-"*30)
print("\nNumeros Impares digitados")

for i in impar:
    print(i, end=" - ")