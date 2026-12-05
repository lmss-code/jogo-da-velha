tabuleiro = [" "] * 9

def mostrar_tabuleiro():
    print()
    print(" " + tabuleiro[0] + " | " + tabuleiro[1] + " | " + tabuleiro[2])
    print("---+---+---")
    print(" " + tabuleiro[3] + "| " + tabuleiro[4] + "| " + tabuleiro[5])
    print("---+---+---")
    print(" " + tabuleiro[6] + " | " + tabuleiro[7] + "| " + tabuleiro[8])
    print()
def jogada_valida(posicao):
    if posicao < 1 or posicao > 9:
        return False
    return tabuleiro[posicao - 1] == " "

def verificar_vitoria(jogador):
    combinacoes = [
        (0,1,2), (3,4,5), (6,7,8), # 3 linhas
        (0,3,6), (1,4,7), (2,5,8), # 3 colunas
        (0,4,8), (2,4,6)  # 2 diagonais         
    ]
    for a,b,c in combinacoes:
        if tabuleiro[a] == tabuleiro[b] == tabuleiro[c] == jogador:
            return True
    return False
jogador_atual = "X"
rodadas = 0
print("=== JOGO DA VELHA ===")
print("posicoes: 1 a 9 (da esquerda para a direita, de cima para baixo)")
while True:
    mostrar_tabuleiro()
    try:
        posicao = int(input(f"Jogador {jogador_atual}, escolha uma posição (1-9): "))
    except ValueError:
        print("Digite apenas números de 1 a 9!")
        continue
    if not jogada_valida(posicao):
        print("Posicao inválida ou já ocupada! Tente novamente.")
        continue
    tabuleiro[posicao - 1] = jogador_atual
    rodadas += 1
    if verificar_vitoria(jogador_atual):
        mostrar_tabuleiro()
        print(f"Parabéns! Jogador {jogador_atual} venceu!")
        break
    if rodadas == 9:
        mostrar_tabuleiro()
        print("Deu velha! O jogo terminou empatado.")
        break
    if jogador_atual == "X":
        jogador_atual = "O"
    else:
        jogador_atual = "X"
