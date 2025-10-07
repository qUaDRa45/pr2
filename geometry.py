from dataclasses import dataclass
from typing import List, Union


@dataclass
class Point2D:
    x: float
    y: float
    color: str

    def __str__(self) -> str:
        return f"Point2D(x={self.x}, y={self.y}, color='{self.color}')"


@dataclass
class Triangle:
    point1: Point2D
    point2: Point2D
    point3: Point2D

    def __str__(self) -> str:
        return (f"Triangle(point1={self.point1}, point2={self.point2}, "
                f"point3={self.point3})")


def parse_point2d(description_parts: List[str]) -> Point2D:
    if len(description_parts) != 4:
        raise ValueError(
            f"Некорректное количество частей для Point2D. " f"Ожидается 4, получено {
                len(description_parts)}: {description_parts}")

    object_type = description_parts[0]
    if object_type != "Point2D":
        raise ValueError(f"Ожидался тип 'Point2D', получен '{object_type}'")

    try:
        x = float(description_parts[1])
        y = float(description_parts[2])
        color = description_parts[3].strip('"')
    except ValueError as e:
        raise ValueError(f"Координаты должны быть числами: {e}")

    valid_colors = ["red", "green", "blue"]
    if color not in valid_colors:
        raise ValueError(f"Цвет должен быть одним из: {valid_colors}")

    return Point2D(x, y, color)


def parse_triangle(description_parts: List[str]) -> Triangle:
    if len(description_parts) != 10:
        raise ValueError(
            f"Некорректное количество частей для Triangle. " f"Ожидается 10, получено {
                len(description_parts)}: {description_parts}")

    object_type = description_parts[0]
    if object_type != "Triangle":
        raise ValueError(f"Ожидался тип 'Triangle', получен '{object_type}'")

    try:
        point1_parts = description_parts[1:4]
        point2_parts = description_parts[4:7]
        point3_parts = description_parts[7:10]

        point1 = parse_point2d(["Point2D"] + point1_parts)
        point2 = parse_point2d(["Point2D"] + point2_parts)
        point3 = parse_point2d(["Point2D"] + point3_parts)
    except ValueError as e:
        raise ValueError(f"Ошибка парсинга точек треугольника: {e}")

    return Triangle(point1, point2, point3)


def parse_object(description: str) -> Union[Point2D, Triangle]:
    parts = description.strip().split()
    if not parts:
        raise ValueError("Пустая строка")

    object_type = parts[0]

    if object_type == "Point2D":
        return parse_point2d(parts)
    elif object_type == "Triangle":
        return parse_triangle(parts)
    else:
        raise ValueError(f"Неизвестный тип объекта: '{object_type}'")


@dataclass
class Circle:
    center: Point2D
    radius: float

    def __str__(self) -> str:
        return f"Circle(center={self.center}, radius={self.radius})"


@dataclass
class Rectangle:
    top_left: Point2D
    bottom_right: Point2D

    def __str__(self) -> str:
        return (f"Rectangle(top_left={self.top_left}, "
                f"bottom_right={self.bottom_right})")


def parse_circle(description_parts: List[str]) -> Circle:
    if len(description_parts) != 5:
        raise ValueError(
            f"Некорректное количество частей для Circle. " f"Ожидается 5, получено {
                len(description_parts)}: {description_parts}")

    object_type = description_parts[0]
    if object_type != "Circle":
        raise ValueError(f"Ожидался тип 'Circle', получен '{object_type}'")

    try:
        center_parts = description_parts[1:4]
        center = parse_point2d(["Point2D"] + center_parts)
        radius = float(description_parts[4])
    except ValueError as e:
        raise ValueError(f"Ошибка парсинга окружности: {e}")

    if radius <= 0:
        raise ValueError("Радиус окружности должен быть положительным числом")

    return Circle(center, radius)


def parse_rectangle(description_parts: List[str]) -> Rectangle:
    if len(description_parts) != 7:
        raise ValueError(
            f"Некорректное количество частей для Rectangle. " f"Ожидается 7, получено {
                len(description_parts)}: {description_parts}")

    object_type = description_parts[0]
    if object_type != "Rectangle":
        raise ValueError(f"Ожидался тип 'Rectangle', получен '{object_type}'")

    try:
        point1_parts = description_parts[1:4]
        point2_parts = description_parts[4:7]

        top_left = parse_point2d(["Point2D"] + point1_parts)
        bottom_right = parse_point2d(["Point2D"] + point2_parts)
    except ValueError as e:
        raise ValueError(f"Ошибка парсинга точек прямоугольника: {e}")

    return Rectangle(top_left, bottom_right)


def parse_object(
        description: str) -> Union[Point2D, Triangle, Circle, Rectangle]:
    parts = description.strip().split()
    if not parts:
        raise ValueError("Пустая строка")

    object_type = parts[0]

    if object_type == "Point2D":
        return parse_point2d(parts)
    elif object_type == "Triangle":
        return parse_triangle(parts)
    elif object_type == "Circle":
        return parse_circle(parts)
    elif object_type == "Rectangle":
        return parse_rectangle(parts)
    else:
        raise ValueError(f"Неизвестный тип объекта: '{object_type}'")


def parse_objects_from_string(
        data: str) -> List[Union[Point2D, Triangle, Circle, Rectangle]]:
    objects = []
    lines = data.strip().split('\n')

    for line_num, line in enumerate(lines, 1):
        line = line.strip()
        if not line:  # Пропускаем пустые строки
            continue
        try:
            obj = parse_object(line)
            objects.append(obj)
        except ValueError as e:
            print(f"Ошибка в строке {line_num}: '{line}' -> {e}")
    return objects


def parse_objects_from_file(
        filename: str) -> List[Union[Point2D, Triangle, Circle, Rectangle]]:
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            file_content = file.read()
        return parse_objects_from_string(file_content)
    except FileNotFoundError:
        raise ValueError(f"Файл не найден: {filename}")
    except IOError as e:
        raise ValueError(f"Ошибка чтения файла {filename}: {e}")


if __name__ == "__main__":
    print("=== Тестирование одиночных объектов ===")
    test_cases = [
        'Point2D 2.0 3.0 "red"',
        'Point2D 3.0 4.0 "blue"',
        'Triangle 1.5 2.3 "red" 4.0 5.0 "green" 0.0 1.0 "blue"',
        'Circle 0.0 0.0 "green" 5.0',
        'Rectangle 1.0 1.0 "red" 4.0 4.0 "blue"',
    ]

    for test in test_cases:
        try:
            obj = parse_object(test)
            print(f"УСПЕХ: {test} -> {obj}")
        except ValueError as e:
            print(f"ОШИБКА: {test} -> {e}")

    print("\n=== Тестирование обработки набора объектов из строки ===")
    multi_line_data = """
    Point2D 10.0 20.0 "red"
    Circle 5.0 5.0 "blue" 3.0
    Triangle 1.0 1.0 "green" 2.0 2.0 "yellow" 3.0 3.0 "purple"
    InvalidObject 1 2 3
    Rectangle 0.0 0.0 "black" 10.0 10.0 "white"
    """
    objects_from_string = parse_objects_from_string(multi_line_data)
    print(f"Из строки получено объектов: {len(objects_from_string)}")
    for obj in objects_from_string:
        print(f"  {obj}")
