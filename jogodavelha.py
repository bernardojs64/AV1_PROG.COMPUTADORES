# Jogo da Velha, Vetor
tabuleiro = [" ", " ", " ", " ", " ", " ", " ", " ", " "]


#FUNÇÃO
def exibir_tabuleiro(tab):
    print("\n┌───┬───┬───┐")
    print(f"│ {tab[0]} │ {tab[1]} │ {tab[2]} │")
    print("├───┼───┼───┤")
    print(f"│ {tab[3]} │ {tab[4]} │ {tab[5]} │")
    print("├───┼───┼───┤")
    print(f"│ {tab[6]} │ {tab[7]} │ {tab[8]} │")
    print("└───┴───┴───┘\n")

def exibir_guia():
    print("\n  Guia de posições:")
    print("┌───┬───┬───┐")
    print("│ 1 │ 2 │ 3 │")
    print("├───┼───┼───┤")
    print("│ 4 │ 5 │ 6 │")
    print("├───┼───┼───┤")
    print("│ 7 │ 8 │ 9 │")
    print("└───┴───┴───┘\n")

def verificar_vitoria(tab, simbolo):
    """
    Verifica se o símbolo fornecido venceu o jogo.
    Checa todas as 8 combinações possíveis
    """
    combinacoes_vitoria = [
        [0, 1, 2], 
        [3, 4, 5],  
        [6, 7, 8],  
        [0, 3, 6],  
        [1, 4, 7],  
        [2, 5, 8],  
        [0, 4, 8],  
        [2, 4, 6],  
    ]

    for combo in combinacoes_vitoria:
        a, b, c = combo  
        if tab[a] == tab[b] == tab[c] == simbolo:
            return True  # Encontrou 3 em linha!

    return False  # Nenhuma combinação vencedora

def verificar_empate(tab):
    """
    Retorna True se o tabuleiro estiver cheio sem vencedor.
    Se não houver nenhum espaço vazio (" "), é empate.
    """
    return " " not in tab

def obter_jogada(numero_jogador, simbolo, tab):
    """
    Solicita e valida a jogada do jogador.
    """
    while True:
        try:
            # entrada de dados via input()
            entrada = input(f"  Jogador {numero_jogador} ({simbolo}), escolha uma posição (1-9): ")
            posicao = int(entrada)  # Converte para inteiro 

            # validar se está entre 1 e 9
            if posicao < 1 or posicao > 9:
                print("  ❌ Posição inválida! Digite um número entre 1 e 9.\n")
                continue

            indice = posicao - 1  # Converte de 1-9 para índice 0-8

            # impedir jogada em posição já ocupada
            if tab[indice] != " ":
                print("  ❌ Posição já ocupada! Escolha outra.\n")
                continue

            return indice  # Jogada válida = retorna o índice

        except ValueError:
            # entrada não numérica
            print("  ❌ Entrada inválida! Digite apenas um número.\n")


# PRINCIPAL
def jogar():
   
    # Reinicia o tabuleiro pra uma nova partida
    tab = [" ", " ", " ", " ", " ", " ", " ", " ", " "]

    # Configuração
    jogadores = [
        {"numero": 1, "simbolo": "X"},
        {"numero": 2, "simbolo": "O"},
    ]

    print("\n" + "=" * 40)
    print("      BEM-VINDO AO JOGO DA VELHA!")
    print("=" * 40)
    exibir_guia()

    turno = 0  # Contador de turnos (máximo 9 jogadas)

    # LOOP
    while turno < 9:

        # Determina qual jogador é a vez 
        jogador_atual = jogadores[turno % 2]
        numero = jogador_atual["numero"]
        simbolo = jogador_atual["simbolo"]

        # Exibe o estado atual do tabuleiro 
        print(f"  Vez do Jogador {numero} ({simbolo}):")
        exibir_tabuleiro(tab)

        # Obtém uma jogada válida 
        indice = obter_jogada(numero, simbolo, tab)

        # Registra a jogada
        tab[indice] = simbolo

        turno += 1  

        # VITÓRIA 
        if verificar_vitoria(tab, simbolo):
            # tabuleiro + vencedor
            print("\n" + "=" * 40)
            exibir_tabuleiro(tab)
            print(f"  Jogador {numero} ({simbolo}) venceu!\n")
            print("=" * 40 + "\n")
            return  # fim do jogo

        # EMPATE 
        if verificar_empate(tab):
            print("\n" + "=" * 40)
            exibir_tabuleiro(tab)
            print("  Velha! Nenhum jogador venceu.\n")
            print("=" * 40 + "\n")
            return

# loop pra jogar dnv
if __name__ == "__main__":
    while True:
        jogar()
        resposta = input("  Deseja jogar novamente? (s/n): ").strip().lower()
        if resposta != "s":
            print("\n  Obrigado por jogar! Até a próxima. \n")
            break