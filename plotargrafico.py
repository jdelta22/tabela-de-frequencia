import matplotlib.pyplot as plt


with open("numeros.txt", "r") as arquivo:
        numeros = [int(linha.strip()) for linha in arquivo]

plt.plot(numeros)
plt.title("Gráfico dos Números")
plt.xlabel("Índice")
plt.ylabel("Valor")
plt.savefig("grafico.png", dpi=300, bbox_inches="tight")
plt.close()