# objects can passed by value or reference
# In python objects are passed by reference
# We pass a reference to the object, not a new copy so the original object can be modified
#  



my_list = [6,2,8,2]

def multiply_by_two(seq):
    print("Id inside function", id(seq))
    for i in range(len(seq)):
        seq[i] *= 2

multiply_by_two(my_list)
print("Id outside function", id(my_list))

# a = [6,7,8,9]

# def print_data(seq):
#     print("Id inside the function",id(seq))
#     for elem in seq:
#         print(elem)

# print("Id outside the function",id(a))
# print_data(a)