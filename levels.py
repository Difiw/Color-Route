class Level:
    def __init__(self, number, name, size, cubes, goals, walls, cards):
        self.number = number
        self.name = name
        self.width, self.height = size
        self.cubes = cubes
        self.goals = goals
        self.walls = walls
        self.cards = cards


class FirstRoute(Level):
    def __init__(self):
        super().__init__(
            1, "Первый маршрут", (5, 5),
            [("red", (1, 2))], [("red", (3, 2))], [],
            {("red", "right"): 2, ("red", "up"): 1, ("red", "down"): 1},
        )


class Detour(Level):
    def __init__(self):
        super().__init__(
            2, "Обход", (6, 5),
            [("blue", (1, 2))], [("blue", (4, 2))], [(3, 2)],
            {("blue", "right"): 3, ("blue", "up"): 1, ("blue", "down"): 1, ("blue", "left"): 1},
        )


class TwoRoutes(Level):
    def __init__(self):
        super().__init__(
            3, "Два маршрута", (6, 6),
            [("red", (1, 1)), ("blue", (4, 4))],
            [("red", (4, 1)), ("blue", (1, 4))],
            [(2, 2), (3, 2), (2, 3), (3, 3)],
            {("red", "right"): 3, ("blue", "left"): 3, ("red", "down"): 1, ("blue", "up"): 1},
        )


class Together(Level):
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


class LongWay(Level):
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


def getLevels():
    return [FirstRoute(), Detour(), TwoRoutes(), Together(), LongWay()]
