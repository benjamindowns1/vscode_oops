from die import Die
class Player:

    def __init__(self, die,is_computer=False):
        self._die = die
        self._is_computer = is_computer
        self._counter = 5

    @property
    def die(self): return self._die

    @property
    def is_computer(self): return self._is_computer

    @property
    def counter(self): return self._counter


    def increment_counter(self):
        self._counter +=1

    def decrement_counter(self):
        self._counter -=1

    def roll_die(self):
        return self._die.roll()
    
# my_die = Die()
# my_player = Player(my_die,True)
# print(my_player.die.value)
# print(my_player.roll())
# print(my_player.die.value)
# print(my_player.counter)
# my_player.increment_counter()
# print(my_player.counter)
# my_player.decrement_counter()
# print(my_player.counter)
