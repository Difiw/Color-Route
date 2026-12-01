class Level:
    def __init__(self, number, name, size, cubes, goals, walls, cards, portals=None, switches=None, gates=None):
        self.number = number
        self.name = name
        self.width, self.height = size
        self.cubes = cubes
        self.goals = goals
        self.walls = walls
        self.cards = cards
        self.portals = portals or []
        self.switches = switches or []
        self.gates = gates or []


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


class PortalJump(Level):
    def __init__(self):
        super().__init__(
            6, "Прыжок", (7, 6),
            [("red", (1, 2))], [("red", (5, 3))],
            [(3, 1), (3, 2), (3, 3), (3, 4)],
            {("red", "right"): 1, ("red", "up"): 1, ("red", "left"): 1},
            portals=[((2, 2), (5, 4))],
        )


class OpenTheGate(Level):
    def __init__(self):
        super().__init__(
            7, "Открой ворота", (7, 6),
            [("red", (1, 1)), ("blue", (1, 4))],
            [("red", (5, 1)), ("blue", (5, 4))],
            [(3, 2), (3, 3)],
            {("blue", "right"): 4, ("red", "right"): 4, ("red", "left"): 1},
            switches=[(3, 4)], gates=[(3, 1)],
        )


class ControlCenter(Level):
    def __init__(self):
        super().__init__(
            8, "Центр управления", (8, 7),
            [("green", (1, 1)), ("yellow", (1, 5))],
            [("green", (6, 1)), ("yellow", (6, 5))],
            [(4, 2), (4, 3), (4, 4), (2, 6), (5, 6)],
            {("green", "right"): 3, ("green", "up"): 3, ("yellow", "right"): 5, ("yellow", "left"): 1},
            portals=[((4, 1), (6, 4))], switches=[(2, 5)], gates=[(3, 1)],
        )


def getLevels():
    return [FirstRoute(), Detour(), TwoRoutes(), Together(), LongWay(), PortalJump(), OpenTheGate(), ControlCenter()]
