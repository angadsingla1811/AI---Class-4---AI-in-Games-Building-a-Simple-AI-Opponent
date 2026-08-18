#Tic Tac Toe
import random

def show_board(board):
    print()
    print(board[0], "|", board[1], "|", board[2])
    print("--+---+--")
    print(board[3], "|", board[4], "|", board[5])
    print("--+---+--")
    print(board[6], "|", board[7], "|", board[8])

def player_move(board):
    while True:
        move = input("Enter your move (1-9): ")
        if move.isdigit():
            move = int(move) - 1
            if 0 <= move <=8 and board[move] not in ['X', 'O']:
                board[move] = 'X'
                break
        else:
            print("Invalid input. Please enter a number between 1 and 9.")

def check_winner(board, symbol):
    winning_combinations = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),  # rows
        (0, 3, 6), (1, 4, 7), (2, 5, 8),  # columns
        (0, 4, 8), (2, 4, 6)              # diagonals
    ]
    for combo in winning_combinations:
        if board[combo[0]] == board[combo[1]] == board[combo[2]] == symbol:
            return True
    return False

def is_full(board): 
    return all(space in ['X', 'O'] for space in board)

def computer_move(board):
    available_moves = [i for i in range(9) if board[i] not in ['X', 'O']]
    move = random.choice(available_moves)
    board[move] = 'O'   

def play_game():
    print("Welcome to Tic Tac Toe!")
    board = [str(i+1) for i in range(9)]
    while True:
        show_board(board)
        player_move(board)
        if check_winner(board, 'X'):
            show_board(board)
            print("You win!🎉")
            break
        if is_full(board):
            show_board(board)
            print("It's a tie!🤝")
            break

        computer_move(board)
        if check_winner(board, 'O'):   
            show_board(board)
            print("Computer wins!💻")
            break
        if is_full(board):
            show_board(board)
            print("It's a tie!🤝")
            break

play_game()