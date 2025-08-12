frutas = ["Banana, Maçã e Laranja"]

frutas.append("Uva e Abacaxi")

with open("frutas.txt", "r") as arquivo:
    print(arquivo.read())
print(frutas)
