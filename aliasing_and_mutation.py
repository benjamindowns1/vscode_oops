# Alias
# Used to indicate an additional name that a person sometimes uses
#  Different names, Same object

# Mutability and Immutability


# Cloning
# Creating an exact copy of the object that is completely independent from the original object
#   




# a = ([0,6,2],'Hello',56)
# b = a[:]


# def remove_even_values(dictionary):
#     for key,values in dictionary.copy().items():  # .copy is used to create a clone
#         if values % 2 ==0:
#             del dictionary[key]



# my_dictionary = {'a':1,'b':2,'c':3,'d':4}
# remove_even_values(my_dictionary)
# print(my_dictionary)


# a = [1,2,3,4,5,6]
# b= a[:] # snytax to clone a list

# b[0] = 15
# print(a)
# print(b)





# a = (7,3,4,5,6,7)
# a[0] = 5
# print(a) # error because tuple is immutable



# class Backpack:

#     def __init__(self):
#         self._items = []

#     @property
#     def items(self):return self._items

#     def add_item(self, item):
#         self._items.append(item)
    
#     def remove_item(self,item):
#         if item in self._items:
#             self._items.remove(item)
#         else:
#             print("Item not in backpack")


# my_backpack = Backpack()
# your_backpack = my_backpack
# her_backpack = your_backpack

# my_backpack.add_item("Water Bottle")
# my_backpack.add_item("Candy")
# print(my_backpack.items)
# print(your_backpack.items)
# print(her_backpack.items)



# class Circle:

#     def __init__(self, radius):
#         self.radius = radius


# my_circle = Circle(4)
# your_cirlce = my_circle

# print(my_circle.radius)
# print(your_cirlce.radius)
# your_cirlce.radius = 10
# print(my_circle.radius)
# print(your_cirlce.radius)
# print((my_circle) is your_cirlce)




# a = [1,2,3,4,5]
# b= a
# c = b
# d = c

# print(a is b is c is d)

# print(id(a))
# print(id(b))
# print(id(c))
# print(id(d))