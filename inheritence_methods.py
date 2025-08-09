# Define common functionality in the superclass and subclass will have access to these methods

# Method overriding
# Used to customize or extend the functionality of a method that is already 
# defined in the superclass




# class Teacher:

#     def __init__(self, full_name, teacher_id):
#         self.full_name = full_name
#         self.teacher_id = teacher_id

#     def welcome_students(self):
#         print(f"Welcome to class! I am your teacher. My name is {self.full_name}")



# class ScienceTeacher(Teacher):

#     def welcome_students(self):
#         print("Science is amazing")
#         # print(f"Welcome to class. I am your teacher {self.full_name}")
#         Teacher.welcome_students(self)


# my_science_teacher = ScienceTeacher("Emily Smith","JD1223")
# my_science_teacher.welcome_students()

# # class Polygon:

# #     def __init__(self, num_sides, color):
# #         self.num_sides = num_sides
# #         self.color = color

# #     def describe_polygon(self):
# #         print(f"This polygon has {self.num_sides} sides and it's {self.color}")



# # class Triangle(Polygon):

# #     NUM_SIDES = 3

# #     def __init__(self, base, height, color):
# #         super().__init__(Triangle.NUM_SIDES, color)
# #         self.base= base
# #         self.height = height

# #     def find_area(self):
# #         return (self.base * self.height) / 2

# # class Square(Polygon):

# #     NUM_SIDES=4
    
# #     def __init__(self, side_length, color):
# #         super().__init__(Square.NUM_SIDES, color)
# #         self.side_length = side_length

# #     def find_area(self):
# #         return self.side_length * self.side_length

# # my_trianlge = Triangle(5,4,'Red')
# # my_trianlge.describe_polygon()
# # print(my_trianlge.find_area())


# # my_square = Square(4,"Yellow")
# # my_square.describe_polygon()
# # print(my_square.find_area())