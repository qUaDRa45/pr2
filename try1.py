from dataclasses import dataclass

@dataclass
class Point:
    x: float
    y: float

    def str(self):
        return f"({self.x}, {self.y})"

@dataclass
class Point2D:
    x: float
    y: float

    def str(self):
        return f"Point2D(x={self.x},y= {self.y})"


@dataclass
class Triangle:
    point1: Point
    point2: Point
    point3: Point
    color: str

@dataclass
class Square:
    point1: Point
    point2: Point

    def str(self):
        return f"Triangle(point1={self.point1}, point2={self.point2}, point3={self.point3}, color='{self.color}')"

def parse_triangle(description: str) -> Triangle:
    parts = description.strip().split()    
    if parts[0] != "Triangle" or len(parts) != 8:
        raise ValueError("некорректный формат строки")

def parse_point2d(description: str) -> Point2D:
    parts = description.strip().split()    
    if parts[0] != "Point2D" or len(parts) != 4:
        raise ValueError("некорректный формат строки")

def parse_square(description: str) -> Square:
    parts = description.strip().split()
    if parts[0] != "Triangle" or len(parts) != 4:
        raise ValueError("некорректный формат строки")

def square_square(rect: Square):
    dx = rect.point1.x - rect.point2.x
    dy = rect.point1.y - rect.point2.y
    return dx*dy
   
    try:
        x1 = float(parts[1])
        y1 = float(parts[2])
        x2 = float(parts[3])
        y2 = float(parts[4])
        x3 = float(parts[5])
        y3 = float(parts[6])
        color = parts[7].strip('"')
    except ValueError:
        raise ValueError("координаты должны быть числами с плавающей точкой")
    
    valid_colors = ["red", "green", "blue"]
    if color not in valid_colors:
        raise ValueError(f"цвет должен быть одним из: {valid_colors}")
    
    point1 = Point(x1, y1)
    point2 = Point(x2, y2)
    point3 = Point(x3, y3)
    
    return Triangle(point1, point2, point3, color)
    return Point2D(x, y, color)

def closeZero(points):
    closePoint = points[0]
    for point in points:
        if dist(point) < dist(closePoint):
            closePoint = point

def parse_object(description: str) -> Point2D | Triangle:
    parts = description.strip().split()
    if not parts:
        raise ValueError("некорректный формат строки")

    object_type = parts[0]
    if object_type == "Point2D":
        return parse_point2d(parts)
    elif object_type == "Triangle":
        return parse_triangle(parts)
    else:
        raise ValueError("некорректный формат строки")

test_cases = [
    'Point 2.0 3.0 "red"',
    'Point 3.0 4.0 "blue"',
    'Point 4.0 5.0 "green"',
    'Triangle 1.5 2.3 4.0 5.0 0.0 1.0 "red"',
    'Triangle -0.7 4.2 3.1 -2.5 0.0 0.0 "blue"',
    'Triangle 2.0 3.0 5.0 6.0 -1.0 -2.0 "green"'
]

for test in test_cases:
    try:
        obj = parse_object(test)
        print(obj)
    except ValueError as e:
        print(f"ошибка: {e}")