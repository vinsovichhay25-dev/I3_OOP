from abc import ABC, abstractmethod
import math


class Shape(ABC):
    @abstractmethod
    def area(self) -> float:
        pass

    @abstractmethod
    def perimeter(self) -> float:
        pass


class Circle(Shape):
    def __init__(self, radius: float) -> None:
        if not isinstance(radius, (int, float)) or isinstance(radius, bool):
            raise TypeError("Radius must be a numeric value.")
        
        if radius <= 0:
            raise ValueError("Radius must be positive.")
        
        self.radius = radius

    def area(self) -> float:
        return math.pi * (self.radius ** 2)

    def perimeter(self) -> float:
        return 2 * math.pi * self.radius


class Rectangle(Shape):
    def __init__(self, length: float, width: float) -> None:
        
        for val in (length, width):
            if not isinstance(val, (int, float)) or isinstance(val, bool):
                raise TypeError("Sides must be numeric values.")
            
            if val <= 0:
                raise ValueError("Sides must be positive.")
            
        self.length = length
        self.width = width

    def area(self) -> float:
        return self.length * self.width

    def perimeter(self) -> float:
        return 2 * (self.length + self.width)


class Triangle(Shape):
    def __init__(self, a: float, b: float, c: float) -> None:
        for side in (a, b, c):
            if not isinstance(side, (int, float)) or isinstance(side, bool):
                raise TypeError("Sides must be numeric values.")
            
            if side <= 0:
                raise ValueError("Sides must be positive.")
        
        if a + b <= c or a + c <= b or b + c <= a:
            raise ValueError("Sides do not form a valid triangle.")
        
        self.a = a
        self.b = b
        self.c = c

    def area(self) -> float:
        # Heron's formula
        s = self.perimeter() / 2
        return math.sqrt(s * (s - self.a) * (s - self.b) * (s - self.c))

    def perimeter(self) -> float:
        return self.a + self.b + self.c

shapes = [
    Circle(5),
    Rectangle(10, 4),
    Triangle(3, 4, 5),
]

for shape in shapes:
    name = shape.__class__.__name__
    print(f"{name} -> Area: {shape.area():.2f}, Perimeter: {shape.perimeter():.2f}")


