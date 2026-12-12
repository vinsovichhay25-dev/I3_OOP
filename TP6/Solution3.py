import math

class Rectangle:
    """Represent a rectangle with positive length and width."""

    def __init__(self, length, width):
        # Use the same checks when creating or resizing the rectangle.
        self.set_length(length)
        self.set_width(width)

    def get_length(self):
        return self.__length

    def get_width(self):
        return self.__width

    @staticmethod
    def _validate_dimension(value, name):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError(f"{name} must be an integer or a float.")
        if value <= 0 or (isinstance(value, float) and not math.isfinite(value)):
            raise ValueError(f"{name} must be finite and positive.")

    def set_length(self, length):
        self._validate_dimension(length, "Length")
        self.__length = length

    def set_width(self, width):
        self._validate_dimension(width, "Width")
        self.__width = width

    def area(self):
        return self.__length * self.__width

    def perimeter(self):
        return 2 * (self.__length + self.__width)

    def __str__(self):
        return (
            f"Length: {self.__length}\n"
            f"Width: {self.__width}\n"
            f"Area: {self.area()}\n"
            f"Perimeter: {self.perimeter()}"
        )


if __name__ == "__main__":
    rectangle = Rectangle(8, 4)
    rectangle.set_length(10)
    rectangle.set_width(5)
    print(rectangle)
