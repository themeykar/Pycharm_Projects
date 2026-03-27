# import random
# import calculator
#
# result = calculator.add(5, 3)
# print(result)
#
#
# a = {random.randint(1, 10)}
# print(a)

my_variable = "I am global"

def testing():

    my_variable = "I am local"
    print(f"Inside the function {my_variable}")

testing()

print(f"from outside the function {my_variable}")



# count = 10
#
# def func_name():
#     global count
#     count = 15
#     print(f"this is the number: {count}")
#
# print(count)
# func_name()