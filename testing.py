import random
# board is initially defined globally but is immediately overwritten by intialize_board()
board = [0, 1, 2, 3, 4, 5, 6, 7, 8]

def intialize_board():
    # It's good practice to re-create the board inside the function
    board = [0, 1, 2, 3, 4, 5, 6, 7, 8]
    return board

def print_board(board):
    print(f"{board[0]} | {board[1]} | {board[2]}")
    print("---------")
    print(f"{board[3]} | {board[4]} | {board[5]}")
    print("---------")
    print(f"{board[6]} | {board[7]} | {board[8]}")
    print()

def make_move(board, index, player):
    # This function was incorrect. It should only check the given index.
    # The game loop now ensures the index is available before calling this.
    if isinstance(board[index], int): # Check if the spot is an integer (available)
        board[index] = player
    # Else: an error state should technically not be reached if validation is correct

def check_winner(board):
    # The winning logic is already in the main loop, but it's better to move it here
    pass

def check_draw(board):
    if all(isinstance(x, str) for x in board):
        print("All spots are filled! It's a draw.")
        return True
    else:
        # No need to print this every time unless debugging
        # print("There are still empty spots.")
        return False


board = intialize_board()

# Print the initial board
print_board(board)

while True:
    available = [cell for cell in board if isinstance(cell, int)]
    
    # Check for draw before the computer makes a move if it's player's turn first
    # This check is moved later, but it's important to have it if the loop continues

    # --- Player's Turn ---

    while True:
        try:
            choice = int(input("Enter index (0-8): "))
            
            if choice < 0 or choice > 8:
                print("Enter an index within the valid range (0-8).")
            elif choice not in available:
                # This is the **crucial fix**: check if the choice is in the list of available,
                # which contains all indices that haven't been taken by 'X' or 'O'.
                print("That spot is already taken! Choose an empty spot.")
            else:
                # Valid and available spot chosen
                break
        except ValueError:
            print("Invalid input. Please enter a number.")
            
    # Make the player's move
    make_move(board, choice, "X")
    print_board(board)

    # Check for player win after their move
    # (Your winning conditions logic goes here, I'll use a placeholder function for brevity)
    # The full win checks from your original code should be here
    
    # --- Check Win/Draw after Player's Move ---
    
    # Define a helper function to check for a winner to keep the main loop clean
    def check_win_for_player(board, player):
        win_conditions = [
            (0, 1, 2), (3, 4, 5), (6, 7, 8), # Across
            (0, 3, 6), (1, 4, 7), (2, 5, 8), # Down
            (0, 4, 8), (2, 4, 6)             # Diagonal
        ]
        for combo in win_conditions:
            if board[combo[0]] == player and board[combo[1]] == player and board[combo[2]] == player:
                return True
        return False

    if check_win_for_player(board, "X"):
        print("Player won!")
        break
        
    if check_draw(board):
        break


    # --- Computer's Turn ---
    
    # Update available spots for the computer's choice
    available = [cell for cell in board if isinstance(cell, int)]
    
    if not available:
        # Should be caught by check_draw above, but good to have a safeguard
        break

    comp = random.choice(available)
    print(f"Computer placed \"O\" at the index of {comp}.")

    # Make the computer's move
    make_move(board, comp, 'O')

    print_board(board)

    # --- Check Win/Draw after Computer's Move ---
    
    if check_win_for_player(board, "O"):
        print("Computer won!")
        break

    if check_draw(board):
        break