#step 1:display a 3 by 3 game board
gamelist = [' ', ' ',' ',' ',' ',' ',' ',' ',' ']
choice = ''
def display_board(gamelist):
    
    
    print([gamelist[0], gamelist[1],gamelist[2]])
    print([gamelist[3], gamelist[4],gamelist[5]])
    print([gamelist[6], gamelist[7],gamelist[8]])
            

#step 2: allow users to select either 'X' or 'O'
def user_choice():
    done = False
    
    while  not done :
        userInput = input("Do you want to choose 'X' or 'O' ? ")
        userInput = userInput.upper()
        if userInput == 'X' or userInput == 'O':
            print(f'Player 1 chooses {userInput}')
            choice = userInput
            done = True
        else:
            print('You did not entere either X or O')
    return choice

#step 3: ask user to select position between 1 and 9
def select_position(gamelist, choice):
    
    done = False
    while not done:
        position = input('select a position between 0-8? ')
        if position.isdigit():
            position = int(position)
            if position <= len(gamelist) - 1:
                if gamelist[position] == ' ':
                    gamelist[position] = choice
                    done = True
                else:
                    print('Position is taken')
            else:
                print('your number is out of range')  
        else:
            print('you didnt enter a number')
    
    return 'done'
        
#step 4: switch player
def switch_player(choice):
    if choice == 'X':
        choice = 'O'
        print('Next Players turn')
    elif choice == 'O':
        choice = 'X'
        print('Next players turn')
    
    return choice


#Step 5: instructions Function

def instructions():
    print('Welcome to my TicTacToe Game')
    print('INSTRUCTIONS')
    print('This are the positions of the board')
    print([0,1,2])
    print([3,4,5])
    print([6,7,8])
    

def play_game():
    instructions()
    list = gamelist
    display_board(list)
    x = user_choice()
    
    selection = x
    
    filled = False
   
    
    while not filled:
        if ' ' in list:
          
            print(select_position(list, selection))
            print(selection)
            display_board(list)
            selection = switch_player(selection)
            
        else:
            display_board(list)
            print('Game Over') 
            filled = True   
        

play_game()


    
    


#step 5: check if their is a winner
#step 6: check if theres a tie and ask to start a new game

