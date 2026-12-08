class FirstTrevel(Level):
    def __init__(self):
        super().__init__(
            1, "Первое путешествие", (5, 5),
            [("red", (1, 2))], [("red", (3, 2))], [],
            {("red", "right"): 2, ("red", "up"): 1, ("red", "down"): 1},
        )

class NewWay(Level):
    def __init__(self):
        super().__init__(
            2, "новый путь", (6, 5),
            [("blue", (1, 2))], [("blue", (4, 2))], [(3, 2)],
            {("blue", "right"): 3, ("blue", "up"): 1, ("blue", "down"): 1, ("blue", "left"): 1},
        )

class Twoways(Level):
    def __init__(self):
        super().__init__(
            3, "Два genb", (6, 6),
            [("red", (1, 1)), ("blue", (4, 4))],
            [("red", (4, 1)), ("blue", (1, 4))],
            [(2, 2), (3, 2), (2, 3), (3, 3)],
            {("red", "right"): 3, ("blue", "left"): 3, ("red", "down"): 1, ("blue", "up"): 1},
        )

class Vmeste(Level):
    def __init__(self):
        super().__init__(
            4, "Вместе", (7, 6),
            [("yellow", (1, 1)), ("yellow", (1, 4)), ("green", (5, 2))],
            [("yellow", (4, 1)), ("yellow", (4, 4)), ("green", (2, 2))],
            [(3, 2), (3, 3)],
            {
                ("green", "up"): 1, ("green", "left"): 3, ("green", "down"): 1,
                ("yellow", "right"): 3, ("yellow", "left"): 1,
            },
        )

class Longway(Level):
    def __init__(self):
        super().__init__(
            5, "Длинный путь", (7, 7),
            [("red", (1, 1)), ("blue", (5, 5))],
            [("red", (5, 1)), ("blue", (1, 5))],
            [(3, 2), (2, 3), (3, 3), (4, 3), (3, 4)],
            {
                ("red", "right"): 4, ("blue", "left"): 4,
                ("red", "down"): 1, ("blue", "up"): 1,
            },
        )

class Cross(Level):
    def __init__(self):
        super().__init__(
            6, "Крест", (6, 6),
            [("yellow", (1, 3)), ("blue", (5, 3))],
            [("yellow", (5, 3)), ("blue", (1, 3))],
            [(3, 2), (3, 3), (3, 4), (2, 3), (4, 3)],
            {("yellow", "right"): 4, ("blue", "left"): 4},
        )

class Ugol(Level):
    def __init__(self):
        super().__init__(
            7, "Угол", (5, 5),
            [("red", (0, 0))], [("red", (4, 4))], [(2, 2), (2, 3), (3, 2)],
            {("red", "right"): 4, ("red", "down"): 4},
        )

class Snake(Level):
    def __init__(self):
        super().__init__(
            8, "Змейка", (7, 5),
            [("red", (0, 2)), ("blue", (6, 2))],
            [("red", (6, 2)), ("blue", (0, 2))],
            [(2, 1), (2, 3), (3, 2), (4, 1), (4, 3), (5, 2)],
            {("red", "right"): 6, ("blue", "left"): 6},
        )

class Petl(Level):
    def __init__(self):
        super().__init__(
            9, "Петля", (6, 6),
            [("yellow", (1, 1)), ("yellow", (4, 4))],
            [("yellow", (4, 1)), ("yellow", (1, 4))],
            [(2, 2), (3, 3)],
            {("yellow", "right"): 3, ("yellow", "left"): 1, ("yellow", "down"): 1, ("yellow", "up"): 1},
        )

class Maze(Level):
    def __init__(self):
        super().__init__(
            10, "Лабиринт", (7, 7),
            [("blue", (0, 0)), ("red", (6, 6))],
            [("blue", (6, 0)), ("red", (0, 6))],
            [(2, 2), (3, 2), (2, 3), (4, 4), (5, 4), (4, 5)],
            {("blue", "right"): 6, ("red", "left"): 6, ("blue", "down"): 1, ("red", "up"): 1},
        )

class Turn(Level):
    def __init__(self):
        super().__init__(
            11, "Поворот", (5, 6),
            [("blue", (0, 3))], [("blue", (4, 3))], [(2, 2), (2, 4)],
            {("blue", "right"): 4, ("blue", "up"): 1, ("blue", "down"): 1},
        )

class Descent(Level):
    def __init__(self):
        super().__init__(
            12, "Спуск", (6, 7),
            [("red", (2, 0))], [("red", (2, 6))], [(3, 3), (4, 3)],
            {("red", "down"): 6, ("red", "right"): 1, ("red", "left"): 1},
        )

class Ascent(Level):
    def __init__(self):
        super().__init__(
            13, "Подъём", (6, 7),
            [("green", (3, 6))], [("green", (3, 0))], [(2, 3), (4, 3)],
            {("green", "up"): 6, ("green", "right"): 1, ("green", "left"): 1},
        )

class DeadEnd(Level):
    def __init__(self):
        super().__init__(
            14, "Тупик", (5, 5),
            [("yellow", (0, 1))], [("yellow", (4, 1))], [(2, 1), (2, 2), (2, 3)],
            {("yellow", "right"): 4, ("yellow", "down"): 2, ("yellow", "up"): 2},
        )

class Fork(Level):
    def __init__(self):
        super().__init__(
            15, "вилка", (7, 6),
            [("blue", (0, 2)), ("blue", (0, 4))],
            [("blue", (6, 2)), ("blue", (6, 4))],
            [(3, 1), (3, 3), (3, 5)],
            {("blue", "right"): 6, ("blue", "left"): 2},
        )

class Hook(Level):
    def __init__(self):
        super().__init__(
            16, "Крюк", (6, 5),
            [("red", (0, 0))], [("red", (5, 4))], [(3, 2), (3, 3), (4, 2)],
            {("red", "right"): 5, ("red", "down"): 4},
        )

class Duga(Level):
    def __init__(self):
        super().__init__(
            17, "Дуга", (7, 5),
            [("blue", (0, 2))], [("blue", (6, 2))], [(2, 1), (2, 3), (4, 1), (4, 3)],
            {("blue", "right"): 6, ("blue", "down"): 1, ("blue", "up"): 1},
        )

class Square(Level):
    def __init__(self):
        super().__init__(
            18, "Квадрат", (6, 6),
            [("red", (1, 1)), ("red", (4, 4))],
            [("red", (4, 1)), ("red", (1, 4))],
            [(2, 2), (3, 2), (2, 3), (3, 3)],
            {("red", "right"): 3, ("red", "left"): 3, ("red", "down"): 3, ("red", "up"): 3},
        )

class Circle(Level):
    def __init__(self):
        super().__init__(
            19, "Круг", (5, 5),
            [("blue", (0, 2))], [("blue", (4, 2))], [(2, 0), (2, 4), (0, 2), (4, 2)],
            {("blue", "right"): 4, ("blue", "left"): 4},
        )

class Wosem(Level):
    def __init__(self):
        super().__init__(
            20, "Восьмёрка", (7, 7),
            [("yellow", (1, 1)), ("yellow", (5, 5))],
            [("yellow", (5, 1)), ("yellow", (1, 5))],
            [(3, 3)],
            {("yellow", "right"): 4, ("yellow", "left"): 4, ("yellow", "down"): 4, ("yellow", "up"): 4},
        )

class Stairs(Level):
    def __init__(self):
        super().__init__(
            21, "Ступени", (6, 6),
            [("green", (0, 0)), ("green", (1, 2)), ("green", (2, 4))],
            [("green", (5, 0)), ("green", (4, 2)), ("green", (3, 4))],
            [(3, 3)],
            {("green", "right"): 5, ("green", "left"): 3, ("green", "down"): 1},
        )

class Chess(Level):
    def __init__(self):
        super().__init__(
            22, "Шахматы", (7, 7),
            [("red", (0, 0)), ("blue", (6, 6))],
            [("red", (6, 0)), ("blue", (0, 6))],
            [(2, 2), (2, 4), (4, 2), (4, 4)],
            {("red", "right"): 6, ("blue", "left"): 6, ("red", "down"): 1, ("blue", "up"): 1},
        )

class Romb(Level):
    def __init__(self):
        super().__init__(
            23, "Ромб", (6, 6),
            [("orange", (1, 3))], [("orange", (4, 3))], [(2, 2), (3, 3), (2, 4)],
            {("orange", "right"): 3, ("orange", "left"): 1, ("orange", "up"): 1, ("orange", "down"): 1},
        )

class Spiral(Level):
    def __init__(self):
        super().__init__(
            24, "Спираль", (7, 7),
            [("blue", (0, 0))], [("blue", (6, 6))],
            [(2, 0), (2, 1), (2, 2), (2, 3), (2, 4), (2, 5), (2, 6),
             (4, 2), (4, 3), (4, 4), (4, 5), (4, 6),
             (6, 4), (6, 5), (6, 6)],
            {("blue", "right"): 6, ("blue", "down"): 6, ("blue", "left"): 2, ("blue", "up"): 2},
        )

class Zigzag(Level):
    def __init__(self):
        super().__init__(
            25, "Зигзаг", (7, 5),
            [("yellow", (0, 0))], [("yellow", (6, 4))], [(2, 2), (3, 1), (4, 3), (5, 2)],
            {("yellow", "right"): 6, ("yellow", "down"): 4, ("yellow", "up"): 1},
        )

class Bridge(Level):
    def __init__(self):
        super().__init__(
            26, "Мост", (6, 6),
            [("blue", (0, 2)), ("blue", (5, 3))],
            [("blue", (5, 2)), ("blue", (0, 3))],
            [(2, 1), (2, 3), (3, 1), (3, 3)],
            {("blue", "right"): 5, ("blue", "left"): 5, ("blue", "down"): 1, ("blue", "up"): 1},
        )

class Line(Level):
    def __init__(self):
        super().__init__(
            27, "Линия", (5, 6),
            [("red", (0, 2))], [("red", (4, 2))], [(2, 1), (2, 3), (2, 4)],
            {("red", "right"): 4, ("red", "down"): 1, ("red", "up"): 2},
        )

class Gate(Level):
    def __init__(self):
        super().__init__(
            28, "Ворота", (7, 6),
            [("green", (0, 2)), ("green", (6, 3))],
            [("green", (6, 2)), ("green", (0, 3))],
            [(3, 1), (3, 3), (4, 1), (4, 3)],
            {("green", "right"): 6, ("green", "left"): 6, ("green", "down"): 1, ("green", "up"): 1},
        )

class Koridor(Level):
    def __init__(self):
        super().__init__(
            29, "Коридор", (5, 7),
            [("red", (2, 0))], [("red", (2, 6))], [(1, 2), (3, 2), (1, 4), (3, 4)],
            {("red", "down"): 6, ("red", "right"): 1, ("red", "left"): 1},
        )

class Cage(Level):
    def __init__(self):
        super().__init__(
            30, "Клетка", (6, 6),
            [("blue", (1, 1))], [("blue", (4, 4))],
            [(2, 2), (3, 2), (2, 3), (3, 3), (2, 4), (3, 4)],
            {("blue", "right"): 3, ("blue", "down"): 3},
        )

class Star(Level):
    def __init__(self):
        super().__init__(
            31, "Звезда", (7, 7),
            [("yellow", (3, 0)), ("blue", (0, 3)), ("red", (6, 3)), ("green", (3, 6))],
            [("yellow", (3, 6)), ("blue", (6, 3)), ("red", (0, 3)), ("green", (3, 0))],
            [(2, 2), (2, 4), (4, 2), (4, 4)],
            {("yellow", "down"): 6, ("blue", "right"): 6, ("red", "left"): 6, ("green", "up"): 6},
        )

class Grid(Level):
    def __init__(self):
        super().__init__(
            32, "Сетка", (7, 7),
            [("red", (0, 0)), ("red", (6, 6))],
            [("red", (6, 0)), ("red", (0, 6))],
            [(1, 1), (1, 5), (5, 1), (5, 5), (3, 3)],
            {("red", "right"): 6, ("red", "left"): 6, ("red", "down"): 1, ("red", "up"): 1},
        )

class Traffic(Level):
    def __init__(self):
        super().__init__(
            33, "Пробка", (6, 5),
            [("red", (0, 1)), ("blue", (5, 1)), ("yellow", (2, 3))],
            [("red", (5, 1)), ("blue", (0, 1)), ("yellow", (3, 3))],
            [(1, 2), (2, 2), (3, 2), (4, 2)],
            {("red", "right"): 5, ("blue", "left"): 5, ("yellow", "right"): 1, ("yellow", "left"): 1},
        )

class Shtopor(Level):
    def __init__(self):
        super().__init__(
            34, "Штопор", (7, 6),
            [("blue", (0, 0))], [("blue", (6, 5))],
            [(2, 1), (2, 2), (3, 3), (3, 4), (4, 2), (5, 3)],
            {("blue", "right"): 6, ("blue", "down"): 5, ("blue", "left"): 2},
        )

class Wint(Level):
    def __init__(self):
        super().__init__(
            35, "Винт", (6, 7),
            [("green", (0, 3))], [("green", (5, 3))], [(2, 1), (2, 5), (3, 2), (3, 4), (4, 3)],
            {("green", "right"): 5, ("green", "left"): 1, ("green", "down"): 2, ("green", "up"): 2},
        )

class Scoba(Level):
    def __init__(self):
        super().__init__(
            36, "Скоба", (5, 5),
            [("blue", (0, 0)), ("blue", (4, 4))],
            [("blue", (4, 0)), ("blue", (0, 4))],
            [(2, 2)],
            {("blue", "right"): 4, ("blue", "left"): 4, ("blue", "down"): 4, ("blue", "up"): 4},
        )

class Porog(Level):
    def __init__(self):
        super().__init__(
            37, "Порог", (7, 5),
            [("red", (0, 2))], [("red", (6, 2))], [(3, 1), (3, 3)],
            {("red", "right"): 6, ("red", "down"): 1, ("red", "up"): 1},
        )

class Rubezh(Level):
    def __init__(self):
        super().__init__(
            38, "Рубеж", (6, 6),
            [("yellow", (1, 1)), ("red", (4, 4))],
            [("yellow", (4, 1)), ("red", (1, 4))],
            [(2, 2), (3, 3), (3, 2), (2, 3)],
            {("yellow", "right"): 3, ("red", "left"): 3, ("yellow", "down"): 3, ("red", "up"): 3},
        )

class Barrier(Level):
    def __init__(self):
        super().__init__(
            39, "Заслон", (5, 6),
            [("red", (0, 2))], [("red", (4, 2))], [(2, 0), (2, 1), (2, 2), (2, 3), (2, 4), (2, 5)],
            {("red", "right"): 4, ("red", "down"): 3, ("red", "up"): 3},
        )

class NoWay(Level):
    def __init__(self):
        super().__init__(
            40, "Выход", (7, 7),
            [("green", (0, 3)), ("green", (6, 3))],
            [("green", (6, 3)), ("green", (0, 3))],
            [(1, 1), (2, 2), (3, 3), (4, 3), (5, 2), (6, 1)],
            {("green", "right"): 6, ("green", "left"): 6},
        )

class OtherWay(Level):
    def __init__(self):
        super().__init__(
            41, "Другой путь", (6, 5),
            [("red", (0, 1))], [("red", (5, 1))], [(2, 1), (3, 2)],
            {("red", "right"): 5, ("red", "down"): 1, ("red", "up"): 1},
        )

class Distanсу(Level):
    def __init__(self):
        super().__init__(
            42, "Дистанция", (7, 7),
            [("blue", (0, 0))], [("blue", (6, 6))], [(3, 3), (3, 4), (4, 3)],
            {("blue", "right"): 6, ("blue", "down"): 6},
        )

class Short(Level):
    def __init__(self):
        super().__init__(
            43, "Короткий", (5, 5),
            [("yellow", (0, 2))], [("yellow", (2, 2))], [(1, 1), (1, 3)],
            {("yellow", "right"): 2, ("yellow", "down"): 1, ("yellow", "up"): 1},
        )

class Straight(Level):
    def __init__(self):
        super().__init__(
            44, "Прямой", (5, 5),
            [("red", (0, 2))], [("red", (4, 2))], [],
            {("red", "right"): 4},
        )

class THEROOOOOOOK(Level):
    def __init__(self):
        super().__init__(
            45, "THE ROOOOOOK!!", (10, 10),
            [("red", (1, 6)), ("blue", (8, 6))],
            [("red", (1, 2)), ("blue", (8, 2))],
            [(2, 1), (3, 1), (4, 1), (5, 1), (6, 1), (7, 1), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2), (7, 2), (3, 3), (4, 3), (5, 3), (6, 3), (3, 4), (4, 4), (5, 4), (6, 4), (3, 5), (4, 5), (5, 5), (6, 5), (3, 6), (4, 6), (5, 6), (6, 6), (2, 7), (3, 7), (4, 7), (5, 7), (6, 7), (7, 7), (2, 8), (4, 8), (5, 8), (7,8)],
            {("red", "bown"): 4, ("blue", "down"): 4},
        )