from board_cls import Board
from player_cls import Player

class TicTacToeGame:

    def start(self):
        print("***************************************")
        print("Welcome to tic tac toe")
        print("***************************************")

        board = Board()
        player = Player()
        computer = Player(False)

        # Ask if the use would like to play other round
        while True:
            # get move, check tie, check game over
            while True:

                player_move = player.get_move()
                board.submit_move(player,player_move)
                board.print_board()

                if board.check_tie():
                    print('It is a tie! Try again')
                    break
                elif board.check_is_game_over(player,player_move):
                    print("You won the game")
                    break
                else:
                    computer_move = computer.get_move()
                    board.submit_move(computer,computer_move)
                    board.print_board()

                    if board.check_is_game_over(computer,computer_move):
                        print("OOps Computer Won")
                        break
            print("Hello")
            play_again = input("Would you like to play again? Enter X for Yes or O for No: ").upper()

            if play_again == "O":
                print("Bye! Come Back Soon")
                break
            elif play_again == "X":
                self.start_new_round(board)
            else:
                print("Your input was not valid, but I will assume you want to play again")
    
    def start_new_round(self,board):
        print("***********")
        print(" New Round ")
        print("***********")
        
        board.reset_board()
        board.print_board()

game = TicTacToeGame()
game.start()
