class Level:
        def __init__(self, number, name, size, cubes, goals, walls, cards):
            self.number = number
            self.name = name
            self.width, self.height = size
            self.cubes = cubes
            self.goals = goals
            self.walls = walls
            self.cards = cards
class FirstTrevel(Level):
    def __init__(self):
        super().__init__(
            1, "Первый проход", (5, 5),
            [("blue", (1, 2))], [("blue", (3, 2))], [],
            {("blue", "right"): 2, ("blue", "up"): 1, ("blue", "down"): 1},
        )

class N(Level):
    def __init__(self):
        super().__init__(
            2, "новый", (6, 5),
            [("red", (1, 2))], [("red", (4, 2))], [(3, 2)],
            {("red", "right"): 3, ("red", "up"): 1, ("red", "down"): 1, ("red", "left"): 1},
        )

class End(Level):
    def__init__(self):
        super().__init__(
            3, "Конец?", (5, 5),
            [("green",(1,3))], [("green", (4, 3))],[(3, 3)],
            {("green", "right"): 3, ("green", "up"): 1, ("green", "down"): 1}
        )
class THEROOOOOOOK(Level):
    def __init__(self):
        super().__init__(
            4, "THE ROOOOOOK!!", (10, 10),
            [("red", (1, 6)), ("blue", (8, 6))],
            [("red", (1, 2)), ("blue", (8, 2))],
            [(2, 1), (3, 1), (4, 1), (5, 1), (6, 1), (7, 1), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2), (7, 2), (3, 3), (4, 3), (5, 3), (6, 3), (3, 4), (4, 4), (5, 4), (6, 4), (3, 5), (4, 5), (5, 5), (6, 5), (3, 6), (4, 6), (5, 6), (6, 6), (2, 7), (3, 7), (4, 7), (5, 7), (6, 7), (7, 7), (2, 8), (4, 8), (5, 8), (7,8)],
            {("red", "bown"): 4, ("blue", "down"): 4},
        )
def getLevels():
        return[FirstTrevel(), N(), End(), THEROOOOOOOK()]            