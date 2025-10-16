nome = str(input("Insira o nome: "))
idade = int(input("insira sua idade"))

if idade <= 17:
    print(f"\nOlá {nome}, você é menor de idade ainda!\n")
elif idade <= 65:
    print(f"\nOlá {nome}, você é um adulto!\n")
else:
    print(f"\nOlá {nome}, você é um idoso!\n")
    