import os
import subprocess
#   X|O|X
#   O|X|O
#   X|O|X

#["0","1","2","3","4","5","6","7","8"]  
# #array com 9 casas tem 8 numeros, pois o primeiro valor é zero.
#["X","O","X","O","X","O","X","O","X"]
import os
import subprocess

def limparTela():
    subprocess.run(['cls' if os.name == 'nt' else 'clear'], shell=True)

def main():
    game = [' '] * 9
    char = ['X', 'O']
    turno = True

    while True:
        limparTela()
        draw(game)
        print("Jogador:", getPlayer(turno))
        
        check = input('Digite uma posição disponível [1-9]: ')
        
        if not check.isdigit() or not (1 <= int(check) <= 9):
            continue
            
        posicao = int(check) - 1
        
        # Evita sobrescrever uma jogada já feita
        if game[posicao] != ' ':
            continue

        game[posicao] = char[getPlayer(turno) - 1]
        
        if win(game):
            limparTela()
            draw(game)
            print(f'Jogador {getPlayer(turno)} Venceu!')
            break
            
        # Trata o caso de empate (Velha)
        if ' ' not in game:
            limparTela()
            draw(game)
            print('Deu Velha!')
            break

        turno = not turno

def win(game):
    # Horizontal
    if game[0] != ' ' and game[0] == game[1] == game[2]: return True
    if game[3] != ' ' and game[3] == game[4] == game[5]: return True
    if game[6] != ' ' and game[6] == game[7] == game[8]: return True
    
    # Vertical
    if game[0] != ' ' and game[0] == game[3] == game[6]: return True
    if game[1] != ' ' and game[1] == game[4] == game[7]: return True
    if game[2] != ' ' and game[2] == game[5] == game[8]: return True
    
    # Diagonal
    if game[0] != ' ' and game[0] == game[4] == game[8]: return True
    if game[2] != ' ' and game[2] == game[4] == game[6]: return True

    return False

def getPlayer(turno):
    return 1 if turno else 2

def draw(game):
    print(' | '.join(game[0:3]))
    print('-----------')
    print(' | '.join(game[3:6]))
    print('-----------')
    print(' | '.join(game[6:9]))


if __name__ == "__main__":
    main()
#implementos futuros (programa ainda não funcional!)