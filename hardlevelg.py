class a(Level):
    def __init__(self):
        super().__init__(
            1, "Schokolade", (5, 5),
            [("red", (0, 2))], [("red", (4, 2))], [],
            {("red", "right"): 4, ("red", "left"): 1},
        )


class b(Level):
    def __init__(self):
        super().__init__(
            2, "Keks", (6, 5),
            [("blue", (1, 1))], [("blue", (4, 3))], [(2, 2), (3, 2), (2, 3)],
            {("blue", "right"): 3, ("blue", "down"): 2, ("blue", "left"): 1},
        )


class c(Level):
    def __init__(self):
        super().__init__(
            3, "Bonbon", (6, 6),
            [("red", (1, 1)), ("blue", (4, 4))],
            [("red", (4, 1)), ("blue", (1, 4))],
            [(2, 2), (3, 2), (2, 3), (3, 3)],
            {("red", "right"): 3, ("blue", "left"): 3, ("red", "down"): 1, ("blue", "up"): 1},
        )


class d(Level):
    def __init__(self):
        super().__init__(
            4, "Marzipan", (7, 6),
            [("yellow", (1, 1)), ("yellow", (1, 4)), ("green", (5, 2))],
            [("yellow", (4, 1)), ("yellow", (4, 4)), ("green", (2, 2))],
            [(3, 2), (3, 3)],
            {
                ("green", "up"): 1, ("green", "left"): 3, ("green", "down"): 1,
                ("yellow", "right"): 3, ("yellow", "left"): 1,
            },
        )


class g(Level):
    def __init__(self):
        super().__init__(
            5, "Lebkuchen", (7, 7),
            [("red", (1, 1)), ("blue", (5, 5))],
            [("red", (5, 1)), ("blue", (1, 5))],
            [(3, 2), (2, 3), (3, 3), (4, 3), (3, 4)],
            {
                ("red", "right"): 4, ("blue", "left"): 4,
                ("red", "down"): 1, ("blue", "up"): 1,
            },
        )


class h(Level):
    def __init__(self):
        super().__init__(
            6, "Zucker", (7, 7),
            [("red", (0, 3))], [("red", (6, 3))],
            [(1, 0), (2, 0), (3, 0), (4, 0), (5, 0), (6, 0),
             (0, 1), (6, 1),
             (0, 2), (6, 2),
             (0, 4), (6, 4),
             (0, 5), (6, 5),
             (1, 6), (2, 6), (3, 6), (4, 6), (5, 6), (6, 6),
             (2, 2), (3, 2), (4, 2),
             (2, 4), (3, 4), (4, 4)],
            {("red", "right"): 6, ("red", "up"): 2, ("red", "down"): 2},
        )


class y(Level):
    def __init__(self):
        super().__init__(
            7, "Honig", (8, 6),
            [("red", (0, 2)), ("blue", (7, 3))],
            [("red", (7, 2)), ("blue", (0, 3))],
            [(2, 0), (3, 0), (4, 0), (5, 0),
             (2, 5), (3, 5), (4, 5), (5, 5),
             (1, 1), (1, 2), (1, 3), (1, 4),
             (6, 1), (6, 2), (6, 3), (6, 4)],
            {("red", "right"): 7, ("blue", "left"): 7},
        )


class u(Level):
    def __init__(self):
        super().__init__(
            8, "Brezel", (7, 7),
            [("red", (0, 3)), ("blue", (3, 0))],
            [("red", (6, 3)), ("blue", (3, 6))],
            [(1, 3), (2, 3), (4, 3), (5, 3),
             (3, 1), (3, 2), (3, 4), (3, 5)],
            {("red", "right"): 6, ("blue", "down"): 6},
        )


class i(Level):
    def __init__(self):
        super().__init__(
            9, "Apfel", (7, 7),
            [("green", (0, 0))], [("green", (6, 6))],
            [(1, 0), (2, 0), (3, 0), (4, 0), (5, 0), (6, 0),
             (6, 1), (6, 2), (6, 3), (6, 4), (6, 5), (6, 6),
             (5, 6), (4, 6), (3, 6), (2, 6), (1, 6), (0, 6),
             (0, 5), (0, 4), (0, 3), (0, 2), (0, 1)],
            {("green", "right"): 6, ("green", "down"): 6, ("green", "left"): 6, ("green", "up"): 5},
        )


class o(Level):
    def __init__(self):
        super().__init__(
            10, "Birne", (6, 6),
            [("red", (0, 2)), ("blue", (5, 3))],
            [("red", (5, 3)), ("blue", (0, 2))],
            [(2, 1), (3, 1), (4, 1),
             (2, 4), (3, 4), (4, 4),
             (1, 2), (1, 3),
             (5, 2), (5, 3)],
            {("red", "right"): 5, ("blue", "left"): 5, ("red", "down"): 1, ("blue", "up"): 1},
        )


class p(Level):
    def __init__(self):
        super().__init__(
            11, "Traube", (6, 6),
            [("yellow", (1, 3)), ("blue", (5, 3))],
            [("yellow", (5, 3)), ("blue", (1, 3))],
            [(3, 2), (3, 3), (3, 4), (2, 3), (4, 3)],
            {("yellow", "right"): 4, ("blue", "left"): 4},
        )


class l(Level):
    def __init__(self):
        super().__init__(
            12, "Orange", (5, 6),
            [("blue", (0, 3))], [("blue", (4, 3))], [(2, 2), (2, 4)],
            {("blue", "right"): 4, ("blue", "up"): 1, ("blue", "down"): 1},
        )


class e(Level):
    def __init__(self):
        super().__init__(
            13, "Banane", (6, 7),
            [("red", (2, 0))], [("red", (2, 6))], [(3, 3), (4, 3)],
            {("red", "down"): 6, ("red", "right"): 1, ("red", "left"): 1},
        )


class t(Level):
    def __init__(self):
        super().__init__(
            14, "Ananas", (6, 7),
            [("green", (3, 6))], [("green", (3, 0))], [(2, 3), (4, 3)],
            {("green", "up"): 6, ("green", "right"): 1, ("green", "left"): 1},
        )


class w(Level):
    def __init__(self):
        super().__init__(
            15, "Erdbeere", (7, 7),
            [("red", (0, 2)), ("blue", (6, 2))],
            [("red", (6, 2)), ("blue", (0, 2))],
            [(2, 1), (2, 3), (3, 2), (4, 1), (4, 3), (5, 2)],
            {("red", "right"): 6, ("blue", "left"): 6},
        )
