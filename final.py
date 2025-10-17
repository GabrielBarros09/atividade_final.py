from random import randrange

def mostrar_tabuleiro(tab):
    print("+-------" * 3, "+", sep="")
    for i in range(3):
        print("|       " * 3, "|", sep="")
        for j in range(3):
            print("|   " + str(tab[i][j]) + "   ", end="")
        print("|")
        print("|       " * 3, "|", sep="")
        print("+-------" * 3, "+", sep="")

def venceu(tab, simb):
    for i in range(3):
        if all(tab[i][j] == simb for j in range(3)):
            return True
        if all(tab[j][i] == simb for j in range(3)):
            return True
    if all(tab[k][k] == simb for k in range(3)) or all(tab[k][2 - k] == simb for k in range(3)):
        return True
    return False

def jogada_pc(tab):
    while True:
        n = randrange(1, 10)
        lin = (n - 1) // 3
        col = (n - 1) % 3
        if tab[lin][col] not in ['X', 'O']:
            tab[lin][col] = 'X'
            break

def jogada_user(tab):
    while True:
        n = input("Sua jogada (1-9): ")
        if not n.isdigit():
            print("Digite um número válido!")
            continue
        n = int(n)
        if n < 1 or n > 9:
            print("Número fora do intervalo!")
            continue
        lin = (n - 1) // 3
        col = (n - 1) % 3
        if tab[lin][col] in ['X', 'O']:
            print("Espaço ocupado!")
            continue
        tab[lin][col] = 'O'
        break

def campos_vazios(tab):
    livres = []
    for i in range(3):
        for j in range(3):
            if tab[i][j] not in ['X', 'O']:
                livres.append((i, j))
    return livres

tabuleiro = [
    [1, 2, 3],
    [4, 'X', 6],
    [7, 8, 9]
]

while True:
    mostrar_tabuleiro(tabuleiro)
    if not campos_vazios(tabuleiro):
        print("Empate!")
        break

    jogada_user(tabuleiro)
    if venceu(tabuleiro, 'O'):
        mostrar_tabuleiro(tabuleiro)
        print("Você venceu!")
        break

    if not campos_vazios(tabuleiro):
        mostrar_tabuleiro(tabuleiro)
        print("Empate!")
        break

    jogada_pc(tabuleiro)
    if venceu(tabuleiro, 'X'):
        mostrar_tabuleiro(tabuleiro)
        print("O computador venceu!")
        break
