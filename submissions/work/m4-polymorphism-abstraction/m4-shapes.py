
import math
from abc import ABC, abstractmethod


class Shape(ABC):

    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass

    def describe(self):
        return f"{type(self).__name__}: area {self.area():.2f}, perimeter {self.perimeter():.2f}" if isinstance(self, Circle) else f"{type(self).__name__}: area {self.area()}, perimeter {self.perimeter()}"


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

    def perimeter(self):
        return 2 * math.pi * self.radius


class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

    def perimeter(self):
        return 2 * (self.length + self.width)


def total_area(shapes):
    return sum(s.area() for s in shapes)


shapes = [Circle(2), Rectangle(3, 4)]

for s in shapes:
    print(s.describe())

print(round(total_area(shapes), 2))
