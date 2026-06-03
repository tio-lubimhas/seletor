import random

nomes_originais = [
    "Lucas", "Joao", "Cauan", "Ágatha", "Breno", "Renan", "Pietro",
    "thiago", "jose", "enzo", "eduardA", "eduardO", "Carlos",
    "Kemilly", "Vitor", "Victor", "Elisangela", "Daymison"
]
print(len(nomes_originais))
nomes = nomes_originais.copy()
ultimo = None

while True:
    comando = input("Digite 'continuar' para sortear ou 'sair': ")

    if comando.lower() == "continuar":

        # Reinicia a lista quando todos já foram sorteados
        if len(nomes) == 0:
            nomes = nomes_originais.copy()
            print("\n--- Todos já foram sorteados! Reiniciando lista. ---\n")

        # Evita repetir a última pessoa sorteada
        disponiveis = [n for n in nomes if n != ultimo]

        # Caso sobre apenas a última pessoa na lista
        if not disponiveis:
            nomes = nomes_originais.copy()
            disponiveis = [n for n in nomes if n != ultimo]

        honrado = random.choice(disponiveis)

        ultimo = honrado

        print("================================================")
        print("O Honrado É:", honrado)
        print("================================================")

        nomes.remove(honrado)

    elif comando.lower() == "sair":
        break