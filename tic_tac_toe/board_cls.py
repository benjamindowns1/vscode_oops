from move_cls import Move
from player_cls import Player

class Board:

    EMPTY_CELL =0

    def __init__(self):
        self.game_board = [ [0,0,0],
                            [0,0,0],
                            [0,0,0]]
        
    def print_board(self):
        print("\nPositions")
        self.print_board_with_prescision()

        print("Board: ")
        for row in self.game_board:
            print(" |",end="")
            for col in row:
                if col == Board.EMPTY_CELL:
                    print("   |", end="")
                else:
                    print(f" {col} ",end="|")   
            print()
        print(end="")

    def print_board_with_prescision(self):
        print(" | 1 | 2 | 3 | \n | 4 | 5 | 6 | \n | 7 | 8 | 9 | ")

    def get_row(self):
        return self.game_board

    def submit_move(self,player,move):
        row = move.get_row()
        col = move.get_column()
        val = self.game_board[row][col]

        if val == Board.EMPTY_CELL:
            self.game_board[row][col] = player.marker
        else:
            print("This position is already taken. Please enter another one.")


    def check_is_game_over(self,player,last_move):
        return ((self.check_row(player,last_move)) or 
                (self.check_column(player,last_move)) or
                (self.check_diagonal(player)) or
                (self.check_anitdiagonal(player))
        )
    
    def check_row(self,player,last_move):
        row_idx = last_move.get_row()
        board_row = self.game_board[row_idx]

        return board_row.count(player.marker) == 3
    
    def check_column(self,player,last_move):
        markers_count = 0
        col_idx = last_move.get_column()

        for i in range(3):
            if self.game_board[i][col_idx] == player.marker:
                markers_count+=1
        return markers_count == 3
    
    def check_diagonal(self,player):
        marker_count = 0
        for i in range(3):
            if self.game_board[i][i] == player.marker:
                marker_count+=1
        
        return marker_count == 3
    
    def check_anitdiagonal(self,player):
        marker_count =0
        for i in range(3):
            if self.game_board[i][2-i] == player.marker:
                marker_count+=1
        return marker_count == 3
    
    def check_tie(self):
        empty_count = 0
        for row in self.game_board:
            empty_count += row.count(Board.EMPTY_CELL)
        
        return empty_count == 0
    
    def reset_board(self):
        self.game_board = [ [0,0,0],
                            [0,0,0],
                            [0,0,0]]
        


# board = Board()
# player = Player()
# computer = Player(False)


# board.print_board()

# while not board.check_tie():
#     human_move = player.get_move()
#     board.submit_move(player,human_move)
#     computer_move = computer.get_move()
#     board.submit_move(computer,computer_move)

#     board.print_board()
# print("It's a tie")










# board = Board()
# player = Player()
# move1 = player.get_move()
# move2 = player.get_move()
# move3 = player.get_move()

# board.print_board()
# board.submit_move(player,move1)
# board.submit_move(player,move2)
# board.submit_move(player,move3)

# board.print_board()

# print(board.check_is_game_over(player, move3))



# # board = Board()
# # player = Player()
# # move = Move(8)

# # board.print_board()
# # board.submit_move(player,move)
# # board.print_board()


# # board = Board()
# # # print(board)
# # board.print_board()