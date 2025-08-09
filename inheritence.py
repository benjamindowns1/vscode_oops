# Inhertience
# Defining classes than inherit attributes and methods from other classes


# Advantages
# ->Reduces code repetition
# -> Resuse code
# -> Improve readability
#  

#  Classes generally inherit from more general classes that represent more abstact concepts
#  We represent common functionality in the parent class


# class Character:

#     def __init__(self, x, y, num_lives):
#         self.x= x
#         self.y =y 
#         self.num_lives = num_lives
    
# class Player(Character):
#     INITIAL_X=0
#     INITIAL_Y=0
#     INITIAL_NUM_LIVES=10
#     def __init__(self, score=0):
#         super().__init__(x=Player.INITIAL_X,y=Player.INITIAL_Y,num_lives=Player.INITIAL_NUM_LIVES)
#         self.score = score


# class Enemy(Character):

#     def __init__(self,x=15,y=15, num_lives=8,is_poisonous=False):
#         super().__init__(x=x,y=y,num_lives=num_lives)
#         self.is_poisonous = is_poisonous


# my_player = Player()

# print(my_player.x)
# print(my_player.y)
# print(my_player.num_lives)
# print(my_player.score)

# easy_enemy = Enemy(num_lives=1)
# hard_enemy = Enemy(num_lives=56,is_poisonous=True)

# print(easy_enemy.is_poisonous)
# print(easy_enemy.x)
# print(easy_enemy.y)
# print(easy_enemy.num_lives)

# print(hard_enemy.is_poisonous)
# print(hard_enemy.x)
# print(hard_enemy.y)
# print(hard_enemy.num_lives)

# # class Employee:
# #     def __init__(self,full_name, salary):
# #         self.full_name = full_name
# #         self.salary = salary


# # class Programer(Employee):

# #     def __init__(self, full_name, salary,programming_language):
# #         self.programming_language = programming_language 
# #         super().__init__(full_name, salary)

# # nora = Programer("Nora Nav", 60000, "Python")
# # print(nora.full_name)
# # print(nora.salary)
# # print(nora.programming_language)

# # # class Polygon:

# # #     def __init__(self, num_sides, color):
# # #         self.num_sides = num_sides
# # #         self.color = color

# # # class Triangle(Polygon):
# # #     """
# # #     If a subclass has its own init method, 
# # #     then attributes of superclass are not inherited automatically
# # #     """
# # #     NUM_SIDES=3
# # #     def __init__(self, base, height,color):
# # #         Polygon.__init__(self,Triangle.NUM_SIDES,color)
# # #         self.base = base
# # #         self.height = height


# # # my_triangle = Triangle(5,4, "Blue")
# # # print(my_triangle.num_sides)
# # # print(my_triangle.color)
# # # print(my_triangle.base)
# # # print(my_triangle.height)