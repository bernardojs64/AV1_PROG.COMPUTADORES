opcoes = ["pedra", "papel", "tesoura"]

placar = [0, 0]  # jogador 1, jogador 2
rodada = 1

while rodada <= 5 and placar[0] < 3 and placar[1] < 3:
    print(f"\nRodada {rodada}")

    # Jogador 1
    while True:
        j1 = input("Jogador 1: ").lower()
        if j1 in opcoes:
            break
        print("Entrada inválida!")

    # Jogador 2
    while True:
        j2 = input("Jogador 2: ").lower()
        if j2 in opcoes:
            break
        print("Entrada inválida!")

    i1 = opcoes.index(j1)
    i2 = opcoes.index(j2)

    if i1 == i2:
        print("Empate!")
    elif (i1 - i2) % 3 == 1:
        print("Jogador 1 venceu!")
        placar[0] += 1
    else:
        print("Jogador 2 venceu!")
        placar[1] += 1

    print(f"Placar: J1 = {placar[0]} | J2 = {placar[1]}")

    rodada += 1

# Resultado final
if placar[0] > placar[1]:
    print("\nVencedor final: Jogador 1")
elif placar[1] > placar[0]:
    print("\nVencedor final: Jogador 2")
else:
    print("\nEmpate geral!")