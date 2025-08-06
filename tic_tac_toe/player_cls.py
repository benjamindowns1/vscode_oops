import random



from move_cls import Move


class Player:

    PLAYER_MARKER = "X"
    COMPUTER_MAKER = "O"


    def __init__(self, is_human=True):
        self._is_human = is_human

        if self._is_human:
            self._marker = Player.PLAYER_MARKER
        else:
            self._marker = Player.COMPUTER_MAKER


    @property
    def is_human(self): return self._is_human

    @property
    def marker(self): return self._marker


    def get_move(self):
        if self._is_human:
            return self.get_human_move()
        else:
            return self.get_computer_move()
        
    def get_human_move(self):
        while True:
            user_input = int(input("Please enter your move (1-9): "))
            move = Move(user_input)
            if move.is_valid():
                break
            else: 
                print("Please enter an integer between 1 and 9")
        return move
    
    def get_computer_move(self):
        random_choice = random.choice(list(range(1,10)))
        move = Move(random_choice)
        return move
        # print("Computer move (1-9):", move.value)


# computer = Player(False) # huaman player
# # print(player.is_human)
# # print(player.marker)


# move = computer.get_move()
# # print(move.value)