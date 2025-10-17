import random
board = [0, 1, 2, 3, 4, 5, 6, 7, 8]

def intialize_board():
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
    board[index] = player

def check_winner(board):
    # Down winning conditions for the player
    if (board[0] == "X" and board[3] == "X" and board[6] == "X" or
        board[1] == "X" and board[4] == "X" and board[7] == "X" or
        board[2] == "X" and board[5] == "X" and board[8] == "X" or

    # Across winning conditions for the player
        board[0] == "X" and board[1] == "X" and board[2] == "X" or
        board[3] == "X" and board[4] == "X" and board[5] == "X" or
        board[6] == "X" and board[7] == "X" and board[8] == "X" or

    # Diagonal winning conditions for the player
        board[0] == "X" and board[4] == "X" and board[8] == "X" or
        board[2] == "X" and board[4] == "X" and board[7] == "X"):
        print("Player won.")
        return True

    """
    Computer winning conditions --------------------------------------
    """
    # Down winning conditions for the player
    if (board[0] == "O" and board[3] == "O" and board[6] == "O" or
        board[1] == "O" and board[4] == "O" and board[7] == "O" or
        board[2] == "O" and board[5] == "O" and board[8] == "O" or

    # Across winning conditions for the computer
        board[0] == "O" and board[1] == "O" and board[2] == "O" or
        board[3] == "O" and board[4] == "O" and board[5] == "O" or
        board[6] == "O" and board[7] == "O" and board[8] == "O" or

    # Diagonal winning conditions for the computer
        board[0] == "O" and board[4] == "O" and board[8] == "O" or
        board[2] == "O" and board[4] == "O" and board[6] == "O"):
        print("Computer won.")
        return True

def check_draw(board):
    if all(isinstance(x, str) for x in board):
        print("All spots are filled!")
    else:
        print("There are still empty spots.")

def player_move(board):
    available = [cell for cell in board if isinstance(cell, int)]
    while True:
        try:
            choice = int(input("Enter index (0-8): "))
            if choice < 0 and choice > 8:
                print("Enter a valid index")
            elif choice not in available:
                print("You cannot place there.")
            else:
                return choice
        except ValueError:
            print("Invalid input.")

def computer_move(board, comp):
    for j in range(9):
        if board[j] == comp:
            board[j] = 'O'

def play_again():
    board = intialize_board()
    while True:
        available = [cell for cell in board if isinstance(cell, int)]
        comp = random.choice(available)
        
        choice = player_move(board)

        make_move(board, choice, "X")

        computer_move(board, comp)

        print(f"Computer placed \"O\" at the index of {comp}.")

        print_board(board)

        check_draw(board)

        if check_winner(board):
            break

if __name__ == "__main__":
    play_again()