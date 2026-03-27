# add = lambda x, y: x + y
# result = add(3, 5)
# print(result)
#

# def outer_function():
#     x = 10
#
#     def inner_function():
#         nonlocal x
#         x += 5
#
#     inner_function()
#     print("value of x is:", x)
# outer_function()
#
#
# def example(name):
#     print(f"welcome to the house {name}")
#
# example("Alice")
#
# def calculate_area(length, width):
#     area = length * width
#     return area
#
# print(calculate_area(4, 6))
#
#
# def even_or_odd(number):
#     if number % 2 == 0:
#         print("even")
#
#     else:
#         print("odd")
#
# even_or_odd(3)

a = {3, 4, 5}
b = {4, 5, 6, 7, 8, 9, 6, 6, 5, 4}
c = a.intersection(b)
print(c)
d = a.union(b)
print(d)
e = 8
print(e in a)
print(e in b)
f = b.difference(a)
print(f)