from player_cls import Player
from die import Die

class DiceGame:

    def __init__(self, player, computer):
        self._player = player
        self._computer = computer


    def play(self):
        print("--------------------------------------------------")
        print(" Welcome to Roll the Dice!")
        print("--------------------------------------------------")
        while True:
            self.play_round()
            game_over = self.check_game_over()
            if game_over:
                break
            # TODO: Implement game over
    
    def play_round(self):
        # welcome the user
        self.print_round_welcome()
    

        # Roll the dice
        player_value = self._player.roll_die()
        computer_value = self._computer.roll_die()
        
        self.show_dice(player_value, computer_value)

        # Determine winner and loser
        if player_value > computer_value:
            print("You won the round")
            self.update_counters(winner=self._player,loser= self._computer)
        elif computer_value > player_value:
            print("Computer won the round")
            self.update_counters(winner=self._computer,loser=self._player)
        else:
            print("It's a tie")
        
        # show counters
        self.show_counters()
        

    def print_round_welcome(self):
        print('\n----------- New Round -----------')
        input("Press any key to roll the dice")

    def show_dice(self,player_value,computer_value ):
        print(f"You die:{player_value}")
        print(f"Computer die: {computer_value} \n")
    
    def update_counters(self,winner,loser):
        winner.decrement_counter() # winnwer
        loser.increment_counter() # loser
    
    def show_counters(self):
        print(f'\nYour counter is: {self._player.counter}')
        print(f"computer counter is: {self._computer.counter}")

    def check_game_over(self):
        if self._player.counter ==0:
            self.show_game_over(self._player)
            return True
        elif self._computer.counter == 0:
            self.show_game_over(self._computer)
            return True
        else:
            return False
    
    def show_game_over(self,winner):
        if winner.is_computer:
            print("\n--------------------")
            print("G A M E   O V E R ")
            print("--------------------")
            print("The computer won the game. ")
            print("--------------------")
        else:
            print("\n--------------------")
            print("G A M E   O V E R ")
            print("--------------------")
            print("You won the game. ")
            print("--------------------")



my_die = Die()

my_player = Player(my_die, is_computer=False)
computer_player = Player(my_die, is_computer=True)

game = DiceGame(my_player, computer_player)

# start the game
game.play()