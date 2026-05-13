import chess_board

def print_board(board):
    counter = 0
    row_counter = 8
    print(row_counter, end="") # prints indicator for row 8 

    for board_piece in board.values():
        if counter == 7:
            print(f'[{board_piece} ]')
            counter = 0
            row_counter -= 1

            if row_counter != 0:
                print(row_counter, end="")

        else:
            print(f'[{board_piece} ]', end="")
            counter += 1
    print("  A   B   C   D   E   F   G   H") # prints collom letter for better visuals 

board = chess_board.ChessBoard().state

print_board(board)

chess_board.ChessBoard.move_piece(board, "a8", "b5")

print_board(board)


