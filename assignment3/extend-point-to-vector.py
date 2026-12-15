#Task Five

import math


class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):
        if isinstance(other, Point):
            return self.x == other.x and self.y == other.y
        return False

    def __str__(self):
        return f"Point({self.x}, {self.y})"

    def distance(self, other):
        return math.sqrt((self.x - other.x) ** 2 + (self.y - other.y) ** 2)


class Vector(Point):
    def __str__(self):
        return f"Vector<{self.x}, {self.y}>"

    def __add__(self, other):
        if isinstance(other, Point):
            return Vector(self.x + other.x, self.y + other.y)
        return NotImplemented


if __name__ == "__main__":
    p1 = Point(1, 2)
    p2 = Point(4, 6)
    print(f"Point 1: {p1}")
    print(f"Point 2: {p2}")
    print(f"p1 == p2: {p1 == p2}")
    print(f"Distance between p1 and p2: {p1.distance(p2)}")

    v1 = Vector(2, 3)
    v2 = Vector(5, 7)
    print(f"\nVector 1: {v1}")
    print(f"Vector 2: {v2}")
    v3 = v1 + v2
    print(f"v1 + v2: {v3}")
    print(f"Distance between v1 and v2: {v1.distance(v2)}")