#step 1:display a 3 by 3 game board
gamelist = [' ',' ',' ',' ',' ',' ',' ',' ',' ']
X = "X"
O = "O"
TIE = "TIE"
def display_board(gamelist):
    
    print('        |           |        ')
    print('  {}     |    {}      |   {}   '.format(gamelist[0], gamelist[1], gamelist[2]))
    print('________|___________|________')
    print('        |           |        ')
    print('  {}     |    {}      |   {}   '.format(gamelist[3], gamelist[4], gamelist[5]))
    print('________|___________|________')
    print('        |           |        ')
    print('  {}     |    {}      |   {}   '.format(gamelist[6], gamelist[7], gamelist[8]))
    
    
    
    
            


def pieces():
    #Determine if player or computer goes first
    go_first = input("do you require the first move?  (y/n): ")
    if go_first == 'y':
        print('then take the first move, you will need it')
        human = X
        computer = O
    else:
        print('your bravery will be your undoing.... i will go first')
        computer = X
        human = O

    return computer, human



def legal_moves(gamelist):
    #Create list of legal moves
    moves = []
    for element in range(len(gamelist)):
        if gamelist[element] == " ":
            moves.append(element)
    return moves



def check_winner(g):
    # All 8 possible winning combinations
    winning_combos = [
        [0,1,2], [3,4,5], [6,7,8],  # rows
        [0,3,6], [1,4,7], [2,5,8],  # columns
        [0,4,8], [2,4,6]            # diagonals
    ]
    
    for row in winning_combos:
        
        if g[row[0]] == g[row[1]] == g[row[2]] != ' ':
            winner = g[row[0]]
            
            return winner
    if " " not in gamelist:
        return TIE
    
    return None

 
# Get human move
def human_move(gamelist, human):
    legal = legal_moves(gamelist)
    move = None
    while move not in legal:
        move = int(input('where will you move (0-8) ? '))
        if move not in legal:
            print("That square is already occupied")
    print("fine...")

    return move


def computer_move(gamelist, computer, human):
    gamelist = gamelist[:]
    best_moves = (4, 0, 2, 6, 8, 1, 3, 5, 7)

    print("i shall take suqare number", end = " ")
    
    #if computer can win take the move
    for move in legal_moves(gamelist):
        gamelist[move] = computer
        if check_winner(gamelist) == computer:
            print(move)
            return move
        #done checking move, undo it
        gamelist[move] = " "
        #if human can win, block the move
        for move in legal_moves(gamelist):
            gamelist[move] = human
            if check_winner(gamelist) == human:
                print(move)
                return move
            #done checking move, undo it
            gamelist[move] = " "

        for move in best_moves:
            if move in legal_moves(gamelist):
                print(move)
                return move
            


#switch turn between computer and human
def switch_player(turn):
    if turn == X:
        return O
    else:
        return X



#this function congratulates the winner
def congrat_winner(the_winner,computer,human):
    if the_winner != TIE:
        print(the_winner, "won!\n")
    else:
        print("its a tie")

    if the_winner == computer:
        print("I am triumphant human. \n" \
              "proof that computers are superior")
    elif the_winner == human:
        print("No no! It cannot be, you tricked me human \n" \
              "But Never again i swear!!!!")

    elif the_winner == TIE:
        print("you were lucky to get a draw human")



def instructions():
    print('Welcome to my TicTacToe Game')
    print('INSTRUCTIONS')
    print('This are the positions of the board')
    print([0,1,2])
    print([3,4,5])
    print([6,7,8])
    print("You will be playing against the computer, Be READY!!!!")




            

    

def play_game():
    instructions()
    computer, human = pieces()
    mylist = gamelist
    display_board(mylist)
    turn = X
    
    while not check_winner(mylist):
        if turn == human:
            move = human_move(mylist, human)
            mylist[move] = human
        else:
            move = computer_move(mylist, computer, human)
            mylist[move] = computer
        display_board(mylist)
        turn = switch_player(turn)
    
    the_winner = check_winner(mylist)
    congrat_winner(the_winner, computer, human)
        

play_game()


input("\n\nPress enter key to quit.")


    
    



#step 6: check if theres a tie and ask to start a new game

