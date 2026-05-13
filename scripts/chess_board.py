class ChessBoard:
    # dict that holds all the pieces and their unicode symbols
    pieces = {
        "king_w": "\u2654",
        "king_b": "\u265A",
        "queen_w": "\u2655",
        "queen_b": "\u265B",
        "rook_w": "\u2656",
        "rook_b": "\u265C",
        "bishop_w": "\u2657",
        "bishop_b": "\u265D",
        "knight_w": "\u2658",
        "knight_b": "\u265E",
        "pawn_w": "\u2659",
        "pawn_b": "\u265F"
    }

    def __init__(self):
        # dict that keeps a hold of the state of the board
        self.state = {
        # Rank 8 - Black pieces
        "a8": self.pieces["rook_b"], "b8": self.pieces["knight_b"], "c8": self.pieces["bishop_b"], "d8": self.pieces["queen_b"], "e8": self.pieces["king_b"], "f8": self.pieces["bishop_b"], "g8": self.pieces["knight_b"], "h8": self.pieces["rook_b"],
        # Rank 7 - Black pawns
        "a7": self.pieces["pawn_b"], "b7": self.pieces["pawn_b"], "c7": self.pieces["pawn_b"], "d7": self.pieces["pawn_b"], "e7": self.pieces["pawn_b"], "f7": self.pieces["pawn_b"], "g7": self.pieces["pawn_b"], "h7": self.pieces["pawn_b"],
        # Rank 6 - Empty
        "a6": " ", "b6": " ", "c6": " ", "d6": " ", "e6": " ", "f6": " ", "g6": " ", "h6": " ",
        # Rank 5 - Empty
        "a5": " ", "b5": " ", "c5": " ", "d5": " ", "e5": " ", "f5": " ", "g5": " ", "h5": " ",
        # Rank 4 - Empty
        "a4": " ", "b4": " ", "c4": " ", "d4": " ", "e4": " ", "f4": " ", "g4": " ", "h4": " ",
        # Rank 3 - Empty
        "a3": " ", "b3": " ", "c3": " ", "d3": " ", "e3": " ", "f3": " ", "g3": " ", "h3": " ",
        # Rank 2 - White pawns
        "a2": self.pieces["pawn_w"], "b2": self.pieces["pawn_w"], "c2": self.pieces["pawn_w"], "d2": self.pieces["pawn_w"], "e2": self.pieces["pawn_w"], "f2": self.pieces["pawn_w"], "g2": self.pieces["pawn_w"], "h2": self.pieces["pawn_w"],
        # Rank 1 - White pieces
        "a1": self.pieces["rook_w"], "b1": self.pieces["knight_w"], "c1": self.pieces["bishop_w"], "d1": self.pieces["queen_w"], "e1": self.pieces["king_w"], "f1": self.pieces["bishop_w"], "g1": self.pieces["knight_w"], "h1": self.pieces["rook_w"],
    }
   
    def move_piece(self, pos, new_pos):
        piece = self[pos]

        self[new_pos] = piece

        self[pos] = " "

        return self