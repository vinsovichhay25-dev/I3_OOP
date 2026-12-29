class Vector2D:
    def __init__(self, x: int | float, y: int | float) -> None:
        for value in (x, y):
            if not isinstance(value, (int, float)) or isinstance(value, bool):
                raise TypeError(f"{value!r} must be a numeric value.")

        self.x = x
        self.y = y

    def __str__(self) -> str:
        return f"({self.x}, {self.y})"

    def __add__(self, other: object) -> "Vector2D":
        if not isinstance(other, Vector2D):
            return NotImplemented
        return Vector2D(self.x + other.x, self.y + other.y)

    def __sub__(self, other: object) -> "Vector2D":
        if not isinstance(other, Vector2D):
            return NotImplemented
        return Vector2D(self.x - other.x, self.y - other.y)

    def __mul__(self, scalar: int | float) -> "Vector2D":
        if not isinstance(scalar, (int, float)) or isinstance(scalar, bool):
            return NotImplemented
        return Vector2D(self.x * scalar, self.y * scalar)


# Test with the assignment example
v1 = Vector2D(2, 3)
v2 = Vector2D(4, 5)

print(f"v1 = {v1}, v2 = {v2}")
print(f"v1 + v2 = {v1 + v2}")
print(f"v1 - v2 = {v1 - v2}")
print(f"v1 * 2 = {v1 * 2}")
