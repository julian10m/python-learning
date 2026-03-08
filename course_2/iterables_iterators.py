from collections import namedtuple
from itertools import cycle


def cast_(type, val):
    if type == "DOUBLE":
        return float(val)
    elif type == "INT":
        return int(val)
    else:
        return str(val)


with open("cars.csv") as file_iter:
    headers = next(file_iter)
    Car = namedtuple("Car", headers.strip().split(";"))
    data_types = next(file_iter)
    data_types = data_types.strip().split(";")
    cars = [Car(*[cast_(type_, val)
            for type_, val in zip(data_types, line.strip().split(";"))])
            for line in file_iter
            ]
    print(cars)


class MyIter:
    def __init__(self, l):
        self.l = l
        self.i = 0

    def __iter__(self):
        return self

    def __next__(self):
        item = self.l[self.i % len(self.l)]
        self.i += 1
        return item


a = list("NSEW")
my_iter = MyIter(a)

b = range(1, 10)
result = [f"{num}{dir}" for num, dir in zip(b, my_iter)]
print(result)

for _ in range(10):
    print(next(my_iter))

b = range(1, 10)
result = [f"{num}{dir}" for num, dir in zip(b, cycle(a))]
print(result)
