""" 
São mutáveis: você pode adicionar, remover e alterar itens.

Sintaxe: [item1, item2, item3]

"""

frutas = ["maçã", "banana", "laranja"]
print(frutas)  # mostra a lista completa

# Acessando itens pelo índice (começa em 0)
print(frutas[0])  # maçã
print(frutas[1])  # banana

# Adicionando um item
frutas.append("uva")
print(frutas)

# Removendo um item
frutas.remove("banana")
print(frutas)
