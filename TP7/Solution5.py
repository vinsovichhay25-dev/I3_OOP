import math

class Shape:
    def area(self):
        raise NotImplementedError("Each shape must define its own area formula.")


class Rectangle(Shape):
    def __init__(self, length, width):
        if length <= 0 or width <= 0:
            raise ValueError("Length and width must be positive.")
        if width > length:
            raise ValueError("Width cannot be greater than length.")
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width


class Circle(Shape):
    def __init__(self, radius):
        if radius <= 0:
            raise ValueError("Radius must be positive.")
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2


class Triangle(Shape):
    def __init__(self, base, height):
        if base <= 0 or height <= 0:
            raise ValueError("Base and height must be positive.")
        self.base = base
        self.height = height

    def area(self):
        return self.base * self.height / 2


if __name__ == "__main__":
    rectangle = Rectangle(10, 5)
    circle = Circle(5)
    triangle = Triangle(8, 6)

    print(f"Rectangle Area: {rectangle.area()}")
    print(f"Circle Area: {circle.area():.2f}")
    print(f"Triangle Area: {triangle.area():g}")
