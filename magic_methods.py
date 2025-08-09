# These types of methdos are also called dunder methods
# They are meant to be called indirectly through other methods or actions
#  
 
  

# class Circle:

#     def __init__(self, radius, color):
#         self.radius = radius
#         self.color = color

#     def __lt__(self, other):
#         return self.radius < other.radius
    
#     def __le__(self, other):
#         return self.radius <= other.radius
    
#     def __gt__(self, other):
#         return self.radius >= other.raidus
    
#     def __eq__(self, value):
#         return (self.radius == value.radius) & (self.color == value.color)
    
#     def __ne__(self, value):
#         return (self.radius != value.radius) | (self.color != value.color)
    

# circleA = Circle(5, "red")
# circleB = Circle(6,"green")
# circleC = Circle(5,'red')

# print(circleA<circleB)
# print(circleB<circleC)
# print(circleC<circleA)
# print(circleA == circleB)
# print(circleC == circleB)
# print(circleA == circleC)





# print((15).__ge__(8))
# print((15).__le__(8))
# print((12).__eq__(88))
# print((11).__ne__(2))




# class BankAccount:
    
#     def __init__(self, account_owner, account_number, initial_balance):
#         self.account_owner = account_owner
#         self.account_number = account_number
#         self.balance = initial_balance
    
#     def make_deposit(self,amount):
#         if amount >0:
#             self.balance +=amount
#         else:
#             print("Please give a positive amount")
    
#     def make_withdraw(self,amount):
#         if self.balance - amount >= 0 :
#             self.balance -= amount
#         else:
#             print("Insufficient funds")

#     def __bool__(self):
#         return self.balance > 0


    

# my_account = BankAccount("Nora Nav", '456-456-456',4056.34)
# print(bool(my_account))

# your_account = BankAccount("Nora Nav", '456-456-456',0)
# print(bool(your_account))


# class Point2D:

#     def __init__(self, x, y):
#         self.x = x
#         self.y = y

#     def __str__(self):
#         return f"({self.x},{self.y})"
    
#     def __add__(self, other):
#         new_x = self.x + other.x
#         new_y = self.y + other.y
#         return Point2D(new_x,new_y)
    
# my_point = Point2D(1,4)
# your_point = Point2D(3,6)
# # print(my_point)
        
# result_point = my_point + your_point
# print(result_point)



# class Backpack:

#     def __init__(self):
#         self.items = []

#     def add_item(self, item):
#         self.items.append(item)

#     def remove_item(self, item):
#         if item in self.items:
#             self.items.remove(item)
#         else:
#             print("This item is not in the backpack")
    
#     def __len__(self):
#         return len(self.items)
    
# my_backpack = Backpack()
# my_backpack.add_item("Bottle")
# my_backpack.add_item("Candy")
# my_backpack.add_item("First aid kit")
# my_backpack.add_item("Sleeping bag")

# print(len(my_backpack))



# my_string = "Hello World!"
# print(len(my_string))
# print(my_string.__len__())


# class Student:

#     def __init__(self, student_id, name, age, gpa):
#         self.student_id = student_id
#         self.name = name
#         self.age = age
#         self.gpa = gpa

#     def __str__(self):
#         return f" Student: {self.name} | Student Id: {self.student_id} " \
#              f" | Age : {self.age} |  GPA: {self.gpa} " 


# my_student = Student("42AB9", "Nora", 34, 3.6)
# print(my_student)

# class Point2D:

#     def __init__(self, x, y):
#         self.x = x
#         self.y = y

#     def __str__(self):
#         return f"({self.x},{self.y})"
    
# my_point = Point2D(1,4)
# print(my_point)
        




# result = 5+6
# print(result)


# result = (5).__add__(6)
# print(result)