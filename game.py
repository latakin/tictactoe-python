#step 1:display a 3 by 3 game board
gamelist = [' ', ' ',' ',' ',' ',' ',' ',' ',' ']
def display_board(gamelist):
    
    
    print([gamelist[0], gamelist[1],gamelist[2]])
    print([gamelist[3], gamelist[4],gamelist[5]])
    print([gamelist[6], gamelist[7],gamelist[8]])
            
#display_board(gamelist)
#step 2: allow users to select either 'X' or 'O'
def user_choice():
    done = False
    
    while  not done :
        choice = input("Do you want to choose 'X' or 'O' ? ")
        choice = choice.upper()
        if choice == 'X' or choice == 'O':
            done = True
        else:
            print('You did not entere either X or O')
    return choice
#print(user_choice())

#step 3: ask user to select position between 1 and 9
def select_position(gamelist, choice):
    
    done = False
    while not done:
        position = input('select a position between 0-9? ')
        if position.isdigit():
            position = int(position)
            if position <= 9:
                done = True
            else:
                print('your number is out of range')  
        else:
            print('you didnt enter a number')
    gamelist[position] = choice
    return 'done'
        
print(select_position(gamelist,user_choice()))
display_board(gamelist)

#step 4: update the gameboard with the input value of the user
#step 5: switch player
#step 5: check if their is a winner
#step 6: continue to the other player
#step 7: check if theres a tie and ask to start a new game

