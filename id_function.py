# Variable in python store references to objects in memory
# when there are no references to the object in the program, the object is deleted from memory
# The process is called garbage collection
#  

# Object vs Instance
# There is a very subtle differnce between an object and an instance
# In most cases, you will see them being used interchangeably
# 
# An object is a conceptual representation of an enity, while an
# instance is the actual implementation this entity in the program


# Id function -> syntax id()
# This function basically returns the address of the objects in the memory 


# Is function -> syntax  _ is _
# If two variables do not reference the same object they will have different ids
# If two variables reference the same object, they will have the same id

# Is operator unexpected results
# memory optimization



# a = "H"
# b = "H"
# c = b

# print(id(a))
# print(id(b))
# print(id(c)) # same object memory as strings are immutable
# print(a is b)
# print(b is c) # True beacuse strings are immutable


# a = -7
# b = -7
# print(a is b) 

# a = 5
# b = 5
# print(a is b)  # True because of memory optimization
# small integers (range[-5,256])
# when we create an int in the range we actually just get back a reference to the existing object 

# a = 257
# b = 257
# print(a is b) # memory optimization true/false depends on env



# a = [1,2,3,4,5,6]
# b = [1,2,3,4,5,6]
# e = b
# c= 12
# d = 12

# print(hash(c))
# print(hash(d))
# print(id(a))
# print(id(b))
# print(id(c))
# print(id(d))
# print(id(e))
# print(a is b)
# print(b is c)
# print(c is d)

# print(a == b)
# print(b == c)
# print(c == d)



# class Backpack:

#     def __init__(self):
#         self._items = []

#     @property
#     def items(self): return self._items


# my_backpack = Backpack()
# your_backpack = Backpack()

# print(id(my_backpack))
# print(id(your_backpack))


# a = 15
# print(id(a))


# print(object)
# print(isinstance(5, object))
# print(isinstance(True, object))
# print(isinstance([], object))
# print(isinstance('string', object))