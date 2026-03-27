# unlimited positional arguments *args
def add(*args):
    # to access args using index
    print(args[0])
    sum = 0
    for n in args:
        sum += n

    return sum

# print(add(1, 4, 6, 5))


def test(*args):
    print(args)
print(test(1,2,3,4))


# unlimited keyword arguments **kwargs
def calculate(n, **kwargs):
    # for key,value in kwargs.items():
    #     print(key)
    #     print(value)
    n += kwargs["add"]
    n *= kwargs["multiply"]
    print(n)



calculate(2, add=3, multiply=5)


# create a class with lots of optional keyword arguments kwargs

class Car:
    def __init__(self, **kwargs):
        self.make = kwargs.get("make")
        self.model = kwargs.get("model")


my_car = Car(make="Nissan", model="GT-R")
print(my_car.make)