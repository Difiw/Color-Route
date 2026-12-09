"""Color Route - головоломка про маршруты цветных роботов.
Запуск: python color_route.py   (нужен pygame: pip install pygame)
"""
import base64
import io
import json
import math
import os
import random
from pathlib import Path

import pygame

DIRS = {"up": (0, -1), "down": (0, 1), "left": (-1, 0), "right": (1, 0)}
BELTS = {"^": "up", "v": "down", "<": "left", ">": "right"}
CUBES = {"r": "red", "b": "blue", "y": "yellow", "g": "green"}
GOALS = {"R": "red", "B": "blue", "Y": "yellow", "G": "green"}
SHORT = {"u": "up", "d": "down", "l": "left", "r": "right"}


def parseCards(*specs):
    result = {}
    for spec in specs:
        color, *parts = spec.split()
        for part in parts:
            result[(color, SHORT[part[0]])] = int(part[1:])
    return result


class Level:
    def __init__(self, number, name, hint, rows, cards):
        self.number, self.name, self.hint = number, name, hint
        self.height, self.width = len(rows), len(rows[0])
        self.cubes, self.goals, self.walls = [], [], []
        self.switches, self.gates, self.belts = [], [], {}
        portals = {}
        for y, row in enumerate(rows):
            assert len(row) == self.width, (name, y)
            for x, ch in enumerate(row):
                p = (x, y)
                if ch == "#": self.walls.append(p)
                elif ch in CUBES: self.cubes.append((CUBES[ch], p))
                elif ch in GOALS: self.goals.append((GOALS[ch], p))
                elif ch == "s": self.switches.append(p)
                elif ch == "x": self.gates.append(p)
                elif ch in BELTS: self.belts[p] = BELTS[ch]
                elif ch.isdigit(): portals.setdefault(ch, []).append(p)
        self.portals = [tuple(v) for v in portals.values()]
        self.cards = parseCards(*cards)


LEVELS = [
    Level(1, "Первый маршрут", "Один робот, одна платформа", [
        ".....",
        ".....",
        ".r.R.",
        ".....",
        ".....",
    ], ["red r2 u1 d1"]),
    Level(2, "Обход", "Стены не пропускают", [
        "......",
        "......",
        ".b.#B.",
        "......",
        "......",
    ], ["blue r3 u1 d1 l1"]),
    Level(3, "Два маршрута", "Каждый цвет ходит только своими карточками", [
        "......",
        ".r..R.",
        "..##..",
        "..##..",
        ".B..b.",
        "......",
    ], ["red r3 d1", "blue l3 u1"]),
    Level(4, "Вместе", "Одинаковые роботы двигаются одновременно", [
        ".......",
        ".y..Y..",
        "..G#.g.",
        "...#...",
        ".y..Y..",
        ".......",
    ], ["green u1 l3 d1", "yellow r3 l1"]),
    Level(5, "Прыжок", "Войди в портал, выйдешь из парного", [
        ".......",
        ".r.#...",
        ".1.#...",
        "...#.R.",
        "...#...",
        "...#.1.",
    ], ["red d1 u2 l1 r1"]),
    Level(6, "Ворота", "Ворота открыты, пока кто-то стоит на кнопке", [
        ".......",
        ".r.x.R.",
        "...#...",
        "...#...",
        ".b.s.B.",
        ".......",
    ], ["blue r4", "red r4 l1"]),
    Level(7, "Лента", "Конвейер несёт робота до конца", [
        ".......",
        ".r.....",
        ".v.##..",
        ".v...#.",
        ".>>>>.R",
    ], ["red d1 r1 u1 l1"]),
    Level(8, "Встречные", "Ленты идут в разные стороны", [
        "........",
        "Br.>>>..",
        "........",
        "...<<<Rb",
        "........",
    ], ["red r2 d2 u1", "blue l4 u2 r1"]),
    Level(9, "Разъезд", "Чтобы разминуться, нужен боковой путь", [
        "#.....#",
        ".rb.BR.",
        "#.....#",
    ], ["red u1 d1 r4", "blue r2 l1"]),
    Level(10, "Центр управления", "Портал, ворота и кнопка вместе", [
        "........",
        ".g.x1.G.",
        "....#...",
        "....#...",
        "....#.1.",
        ".ys...Y.",
        "..#..#..",
    ], ["green r3 u3", "yellow r5 l1"]),
    Level(11, "Эстафета", "Два цвета держат кнопки по очереди", [
        "#########",
        "#r..x.sR#",
        "#########",
        "#b.sx..B#",
        "#########",
    ], ["red r6", "blue r6"]),
    Level(12, "Лабиринт", "Тупики здесь повсюду", [
        "r..#....",
        ".#.#.##.",
        ".#...#..",
        ".####.#.",
        "......#R",
    ], ["red r7 d6 u2 l2"]),
    Level(13, "Три цвета", "Порядок ходов решает всё", [
        ".......",
        ".r...G.",
        ".b.#.B.",
        ".g...R.",
        ".......",
    ], ["red r4 d2", "blue r4 u1 d1", "green r4 u2"]),
    Level(14, "Вихрь", "Лента ведёт в портал", [
        ".........",
        ".r.>>>1..",
        ".#######.",
        ".........",
        "..1...R..",
    ], ["red r6 d1 l2 u1"]),
    Level(15, "Узкий проход", "Лишние карточки могут только помешать", [
        "r.b#####",
        ".....#..",
        ".#...###",
        ".#..####",
        ".#BR#.##",
        ".#...##.",
    ], ["blue d4 r1", "red d4 r3 u1"]),
    Level(16, "Две колонны", "Портал работает в обе стороны", [
        "..r##.r.",
        "##......",
        "##..###.",
        "##.1##..",
        "..R..1..",
        "R####...",
    ], ["red d6 r1 u2 l4"]),
    Level(17, "Обратный ход", "Лента сама дотащит робота до своего конца", [
        "..b....#",
        "B.##r..#",
        ".##....#",
        "..^..###",
        "..^.##R.",
        "##^>>...",
    ], ["blue l3 d2", "red d4 l1 r1 u1"]),
    Level(18, "Мост", "Ворота держит открытыми любой робот на кнопке", [
        "##....##",
        "...####.",
        "..####g.",
        ".##Y..x.",
        ".s.G##..",
        "....y...",
    ], ["green r1 d3 l4 u2", "yellow l1 u3"]),
    Level(19, "Шлюз", "Портал работает в обе стороны", [
        ".#...1..",
        "#####...",
        "#...R##B",
        "#r....##",
        "#..1....",
        "###...b.",
        "#..####.",
    ], ["blue u1 l3 d2 r3", "red u1 r4"]),
    Level(20, "Склад", "Лента может привести прямо в портал", [
        "#.1..B..",
        "#..b.###",
        "#.##....",
        ".###Y.##",
        "1...<<<.",
        "....####",
        "..y.###.",
    ], ["blue u1 r2 d1", "yellow u2 l3 d3 r2"]),
    Level(21, "Перекрёсток", "Кнопку можно нажать лентой", [
        ".......r",
        ".###.###",
        ".g.x....",
        ".>>#####",
        "..R.G###",
        ".###.s.#",
        "...####.",
    ], ["green d2 r2 l1", "red l7 d4 r2"]),
    Level(22, "Челнок", "Портал и ворота нужно использовать вместе", [
        "1#..s###",
        ".#...##r",
        "R#..b..x",
        ".#..#.1.",
        "###.#..#",
        ".####..#",
        "......B#",
    ], ["blue u2 d6 r3", "red d5 l1"]),
    Level(23, "Трасса", "Лента сама дотащит робота до своего конца", [
        "....###.",
        ".#..y.Yy",
        ".##.....",
        ".##Y..#^",
        "b.#B..#^",
        "v##...#^",
        "v######.",
    ], ["blue u4 r4 d4", "yellow d3 u1 l2"]),
    Level(24, "Глухой угол", "Портал работает в обе стороны", [
        ".r2....#.",
        ".#####1#.",
        ".##.#.##.",
        "###.#.##2",
        "....#.#..",
        "1####.#..",
        "R##.G...g",
    ], ["green l4 u1", "red r6 u1 d3"]),
    Level(25, "Сквозняк", "Лента может привести прямо в портал", [
        "###....1R",
        "..#..####",
        ".....#.#.",
        "..#..#.#1",
        "^B##.#b..",
        "^.##<<...",
        "##....r..",
    ], ["blue d4 l4 u3", "red u3 r3 d1"]),
    Level(26, "Диспетчер", "Портал и ворота нужно использовать вместе", [
        "#.y#s..##",
        "#..####.#",
        "#.xY.##.#",
        "...1.##.#",
        "...1###G.",
        "g...#...#",
        "........#",
    ], ["green d1 r7 u3", "yellow d5 l1 r2 u1"]),
    Level(27, "Развязка", "Кнопку можно нажать лентой", [
        ".r#.##b.x",
        "..#.####.",
        "#..s####.",
        "#R####...",
        "#.#...<<<",
        "..#.B####",
        "..#####..",
    ], ["blue r3 d6 l1", "red d3 r2 l2"]),
    Level(28, "Паромная переправа", "Лента сама дотащит робота до своего конца", [
        "#.###...#",
        "#gB..v..#",
        ".##..v...",
        ".##...#.#",
        ".G#...###",
        ".b.^..###",
        "###^<<##.",
    ], ["blue r2 u3 l1", "green r5 d3 l2 u2"]),
    Level(29, "Тупик", "Лишние карточки могут только помешать", [
        "######R",
        "Gg..##.",
        ".#####.",
        ".#.r...",
        "B#.#...",
        "...#..b",
    ], ["blue u3 l6 d2", "green l1 u1", "red r4 u3"]),
    Level(30, "Пересменка", "Портал и ворота нужно использовать вместе", [
        "1##..###.",
        "##.####.Y",
        "#######..",
        "#1#.###sx",
        "#...y..2.",
        "####...r2",
        "R........",
    ], ["red u1 d2 l8", "yellow r4 u3 d1"]),
    Level(31, "Контроль", "Портал работает в обе стороны", [
        "#.R.1..",
        "#b.####",
        "#...##y",
        "..###.1",
        ".Y####.",
        "B.....r",
    ], ["blue d4 l1", "red u2 l2 d1", "yellow d6 l3"]),
    Level(32, "Ночная смена", "Здесь есть всё сразу. Начни с кнопки", [
        ".##B###>>",
        ".b..#.g.v",
        "###.1###v",
        "G..#.###.",
        ".1s#....x",
        "...##.###",
        "...####..",
    ], ["blue r4 d1 l3 u2", "green r2 d1 l5 u4"]),
    Level(33, "Серпантин", "Лента сама дотащит робота до своего конца", [
        "gb.....",
        "####...",
        "#..#r#.",
        "###<<##",
        "#R.BG##",
        "..>>.#.",
    ], ["blue r3 d4", "green r4 d5", "red d2 l2 r1"]),
    Level(34, "Кольцо", "Ворота держит открытыми любой робот на кнопке", [
        ".y.s..#.",
        "......#.",
        ".R.###..",
        "...#b##r",
        "..B..x..",
        "##Y.....",
        "...###..",
    ], ["blue d1 l2 u1", "red d2 l6 u3 r1", "yellow d5 r1"]),
    Level(35, "Застава", "Лента может привести прямо в портал", [
        "1.#2..1.#",
        "..#...r##",
        ".####..#B",
        "b#######.",
        ".####..^.",
        "R.###v.^#",
        "##..#v2.#",
    ], ["blue u6 l3 r2", "red u2 d6"]),
    Level(36, "Запасной путь", "Лента может привести прямо в портал", [
        "g.##...",
        "...1.R#",
        ".####.#",
        "1y#.#v#",
        "..#r.v#",
        "..GY...",
    ], ["green d5 r2", "red d1 l3 u2 r3", "yellow d2 r3"]),
    Level(37, "Узел связи", "Портал и ворота нужно использовать вместе", [
        "BG......",
        ".##...1g",
        "r####...",
        "1..x.R.s",
        ".##b###.",
        ".##..##.",
        ".#...##.",
    ], ["red d3 r1 l2", "green l1 u3 r1", "blue u5 l4 d1 r1"]),
    Level(38, "Конечная", "Здесь есть всё сразу. Начни с кнопки", [
        "..#..2.#.",
        "1.#.#y###",
        "...##.#.#",
        ".#2######",
        "##.#B1s#.",
        "######.#.",
        "###Y.x<<b",
    ], ["blue l4 u4 d2 r2", "yellow u4 l4 r1 d2"]),
    Level(39, "Большой обход", "Здесь есть всё сразу. Начни с кнопки", [
        "..gb.###",
        "R..B##s#",
        ".####..#",
        "..1...r#",
        "x##...G#",
        "1<<.#..#",
        "....####",
    ], ["blue d1 u1 l1", "green d4 l2 r7", "red l6 u2"]),
    Level(40, "Финальный рейс", "Всё сразу. Удачи", [
        "...xbr...",
        ".#v1>>.#.",
        "##v..#.#.",
        "#..1G#.#.",
        "R.s.B#.g.",
        ".#######.",
        "####..###",
    ], ["green l5 u4 d1 r1", "blue d3 u1 l2 r2", "red l5 d2 r1"]),
]

PARS_EXTRA = {15: 11, 16: 11, 17: 10, 18: 12, 19: 12, 20: 12, 21: 16, 22: 15, 23: 16, 24: 13, 25: 16, 26: 18, 27: 15, 28: 16, 29: 18, 30: 17, 31: 17, 32: 20, 33: 19, 34: 20, 35: 17, 36: 19, 37: 20, 38: 21, 39: 22, 40: 24}


class Game:
    def __init__(self, level):
        self.level = level
        self.restart()

    def restart(self):
        self.queue = []
        self.inventory = dict(self.level.cards)
        self.resetCubes()

    def resetCubes(self):
        self.cubes = [{"color": color, "position": position} for color, position in self.level.cubes]
        self.teleports = []

    def addCard(self, card):
        if self.inventory.get(card, 0) < 1:
            return False
        self.inventory[card] -= 1
        self.queue.append(card)
        return True

    def removeCard(self, index):
        if 0 <= index < len(self.queue):
            card = self.queue.pop(index)
            self.inventory[card] += 1

    def clearQueue(self):
        while self.queue:
            self.removeCard(len(self.queue) - 1)

    def occupied(self, position, ignore=()):
        return any(i not in ignore and c["position"] == position for i, c in enumerate(self.cubes))

    def closedGates(self):
        pressed = any(c["position"] in self.level.switches for c in self.cubes)
        return [] if pressed else self.level.gates

    def canEnter(self, position, moving):
        x, y = position
        if not (0 <= x < self.level.width and 0 <= y < self.level.height):
            return False
        if position in self.level.walls or position in self.closedGates():
            return False
        return not self.occupied(position, moving)

    def move(self, card):
        color, direction = card
        dx, dy = DIRS[direction]
        moving = {i for i, c in enumerate(self.cubes) if c["color"] == color}
        targets = {}
        for i in moving:
            x, y = self.cubes[i]["position"]
            target = (x + dx, y + dy)
            if not self.canEnter(target, moving):
                return False
            targets[i] = target
        if len(set(targets.values())) != len(targets):
            return False
        for i, target in targets.items():
            self.cubes[i]["position"] = target
        self.settle(set(moving))
        return True

    def settle(self, moved):
        self.teleports = []
        used = set()
        for _ in range(16):
            changed = False
            for i in list(moved):
                if i in used:
                    continue
                here = self.cubes[i]["position"]
                for a, b in self.level.portals:
                    there = b if here == a else a if here == b else None
                    if there and not self.occupied(there):
                        self.cubes[i]["position"] = there
                        self.teleports.append((i, here, there))
                        used.add(i)
                        changed = True
                        break
            for i, cube in enumerate(self.cubes):
                belt = self.level.belts.get(cube["position"])
                if belt:
                    dx, dy = DIRS[belt]
                    nxt = (cube["position"][0] + dx, cube["position"][1] + dy)
                    if self.canEnter(nxt, {i}):
                        cube["position"] = nxt
                        moved.add(i)
                        changed = True
            if not changed:
                break

    def isWon(self):
        goals = list(self.level.goals)
        for cube in self.cubes:
            item = (cube["color"], cube["position"])
            if item not in goals:
                return False
            goals.remove(item)
        return not goals


_fonts = {}


def font(size, bold=False):
    key = (size, bold)
    if key not in _fonts:
        _fonts[key] = pygame.font.SysFont("segoeui,arial,dejavusans,notosans,liberationsans", size, bold=bold)
    return _fonts[key]


def text(surface, value, position, color, size=22, center=False, bold=False):
    image = font(size, bold).render(str(value), True, color)
    rect = image.get_rect()
    if center:
        rect.center = position
    else:
        rect.topleft = position
    surface.blit(image, rect)
    return rect


def mix(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def panel(surface, rect, color, radius=18, alpha=235, shadow=True):
    rect = pygame.Rect(rect)
    if shadow:
        sh = pygame.Surface((rect.width + 24, rect.height + 24), pygame.SRCALPHA)
        pygame.draw.rect(sh, (0, 0, 0, 70), (12, 12, rect.width, rect.height), border_radius=radius)
        surface.blit(sh, (rect.x - 6, rect.y - 2))
    layer = pygame.Surface(rect.size, pygame.SRCALPHA)
    pygame.draw.rect(layer, (*color, alpha), layer.get_rect(), border_radius=radius)
    pygame.draw.rect(layer, (255, 255, 255, 24), layer.get_rect(), 1, border_radius=radius)
    surface.blit(layer, rect)


def star(surface, center, radius, color):
    points = []
    for i in range(10):
        r = radius if i % 2 == 0 else radius * 0.45
        v = pygame.Vector2(0, -r).rotate(i * 36)
        points.append((center[0] + v.x, center[1] + v.y))
    pygame.draw.polygon(surface, color, points)


class Button:
    def __init__(self, rect, label, action, style="normal", enabled=True):
        self.rect = pygame.Rect(rect)
        self.label = label
        self.action = action
        self.style = style
        self.enabled = enabled

    def event(self, event):
        if self.enabled and event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and self.rect.collidepoint(event.pos):
            self.action()
            return True
        return False

    def draw(self, surface, colors):
        hover = self.enabled and self.rect.collidepoint(pygame.mouse.get_pos())
        if self.style == "accent":
            color = colors["accentHot"] if hover else colors["accent"]
            labelColor = (12, 27, 43)
        else:
            color = colors["panelHover"] if hover else colors["panel"]
            labelColor = colors["text"] if self.enabled else colors["muted"]
        if not self.enabled:
            color = colors["panelDark"]
        rect = self.rect.move(0, -2) if hover else self.rect
        pygame.draw.rect(surface, (4, 10, 20), self.rect.move(0, 5), border_radius=13)
        pygame.draw.rect(surface, color, rect, border_radius=13)
        pygame.draw.rect(surface, mix(color, (255, 255, 255), 0.18), rect, 1, border_radius=13)
        text(surface, self.label, rect.center, labelColor, 20, True, True)


HELP_TOPICS = [
    ("Как играть", [
        "На поле стоят роботы и платформы. Каждого робота нужно довести до платформы его цвета.",
        "Самими роботами ты не управляешь. Вместо этого собираешь очередь из карточек со стрелками и жмёшь «Запустить»: роботы сами пройдут её шаг за шагом.",
        "Карточек в наборе ограниченное число, так что лишнего хода не сделаешь.",
    ], None),
    ("Карточки", [
        "У карточки есть цвет и стрелка. Когда очередь доходит до неё, на одну клетку сдвигаются все роботы этого цвета. Красная карточка синего не тронет.",
        "Два робота одного цвета ходят в связке. Если одному из них что-то мешает, не пойдёт ни один.",
        "Карточку можно перетащить в очередь или просто кликнуть по ней. Клик по карточке в очереди возвращает её в набор.",
    ], {"size": (5, 2), "robots": ["red", "blue"], "goals": [], "frames": [
        [(0, 0), (4, 1)], [(1, 0), (4, 1)], [(2, 0), (4, 1)], [(2, 0), (3, 1)], [(2, 0), (2, 1)], [(2, 0), (2, 1)]]}),
    ("Стены и столкновения", [
        "Робот не может зайти в стену, выйти за край поля или встать на клетку, где уже стоит другой робот. Такой шаг просто пропускается: карточка в очереди обведётся красным, а остальные выполнятся дальше.",
        "Часто сначала нужно убрать одного робота с дороги, а потом пускать другого. Порядок карточек решает всё.",
    ], {"size": (5, 1), "robots": ["red"], "goals": [], "walls": [(3, 0)], "frames": [
        [(0, 0)], [(1, 0)], [(2, 0)], [(2, 0)], [(2, 0)]]}),
    ("Портал", [
        "Порталы бывают только парами. Зашёл в один — оказался у второго. Работает в обе стороны.",
        "Телепорт срабатывает, когда робот сам шагнул в портал. Если он уже стоит у второго портала, а ходит кто-то другой, его никуда не перебросит.",
        "Если у выхода стоит другой робот, телепорта не будет, и робот останется на входе. Следи, чтобы выход был свободен.",
    ], {"size": (6, 1), "robots": ["red"], "goals": [("red", (5, 0))], "portals": [[(1, 0), (4, 0)]], "snap": [2], "frames": [
        [(0, 0)], [(1, 0)], [(4, 0)], [(5, 0)], [(5, 0)]]}),
    ("Кнопка и ворота", [
        "Красная кнопка на полу открывает ворота. Пока на ней стоит хотя бы один робот, любого цвета, ворота открыты и огоньки на них зелёные. Сошёл с кнопки, и ворота сразу закрылись.",
        "Закрытые ворота действуют как стена. Поэтому обычно один робот остаётся на кнопке, пока другой проходит.",
        "Бывает, что кнопка и ворота разнесены далеко, и придётся придумывать, в каком порядке всех расставить.",
    ], {"size": (5, 2), "robots": ["red", "blue"], "goals": [("red", (4, 0))], "gates": [(2, 0)], "switches": [(2, 1)], "frames": [
        [(0, 0), (0, 1)], [(1, 0), (0, 1)], [(1, 0), (0, 1)], [(1, 0), (1, 1)], [(1, 0), (2, 1)],
        [(2, 0), (2, 1)], [(3, 0), (2, 1)], [(4, 0), (2, 1)]]}),
    ("Конвейер", [
        "Жёлтые стрелки на полу показывают, куда едет лента. Если робот оказался на ней, после хода его тащит дальше, пока лента не кончится или он не упрётся в стену или другого робота.",
        "Лента может довезти и до портала, и до кнопки. Остановиться на ленте нельзя, а вот попасть на неё можно любым ходом.",
    ], {"size": (7, 1), "robots": ["red"], "goals": [("red", (5, 0))], "belts": {(2, 0): "right", (3, 0): "right", (4, 0): "right"}, "frames": [
        [(0, 0)], [(1, 0)], [(5, 0)], [(5, 0)], [(5, 0)]]}),
    ("Звёзды", [
        "За уровень дают до трёх звёзд. Три, если уложился в эталонное число карточек (оно написано над очередью). Две, если потратил не больше чем на три карточки больше. Иначе одна.",
        "Лучший результат по каждому уровню сохраняется.",
    ], None),
    ("Управление", [
        "Мышь: перетащить карточку в очередь или кликнуть по ней.",
        "Enter или пробел: запустить. Backspace: убрать последнюю карточку. C: очистить очередь.",
        "Esc: назад. F1: открыть эту справку.",
    ], None),
]


def makeIcon(size=256):
    k = size / 128
    surface = pygame.Surface((size, size), pygame.SRCALPHA)

    def r(x, y, w, h):
        return pygame.Rect(int(x * k), int(y * k), int(w * k), int(h * k))

    pygame.draw.rect(surface, (14, 32, 56), r(0, 0, 128, 128), border_radius=int(30 * k))
    pygame.draw.rect(surface, (55, 224, 211), r(0, 0, 128, 128), max(2, int(4 * k)), border_radius=int(30 * k))
    for i, color in enumerate(cubeColors.values()):
        pygame.draw.rect(surface, color, r(20 + i * 22, 104, 18, 8), border_radius=int(4 * k))
    pygame.draw.line(surface, (239, 101, 112), (int(64 * k), int(24 * k)), (int(64 * k), int(36 * k)), max(2, int(4 * k)))
    pygame.draw.circle(surface, (250, 196, 77), (int(64 * k), int(21 * k)), int(8 * k))
    pygame.draw.rect(surface, (200, 70, 84), r(26, 40, 76, 58), border_radius=int(18 * k))
    pygame.draw.rect(surface, (239, 101, 112), r(26, 36, 76, 56), border_radius=int(18 * k))
    pygame.draw.rect(surface, (10, 32, 48), r(36, 48, 56, 28), border_radius=int(11 * k))
    for cx in (50, 78):
        pygame.draw.circle(surface, (255, 255, 255), (int(cx * k), int(62 * k)), int(10 * k))
        pygame.draw.circle(surface, (10, 20, 30), (int((cx + 2) * k), int(64 * k)), int(5 * k))
    pygame.draw.arc(surface, (255, 255, 255), r(50, 66, 28, 20), 3.45, 5.97, max(2, int(3 * k)))
    for cx in (32, 96):
        pygame.draw.circle(surface, (255, 150, 160), (int((cx + 2) * k), int(80 * k)), int(5 * k))
    return surface


BACKGROUND = (
    "/9j/4AAQSkZJRgABAQAAAQABAAD/2wBDAAUDBAQEAwUEBAQFBQUGBwwIBwcHBw8LCwkMEQ8SEhEPERETFhwXExQaFRERGCEYGh0dHx8fExciJCIeJBweHx7/"
    "2wBDAQUFBQcGBw4ICA4eFBEUHh4eHh4eHh4eHh4eHh4eHh4eHh4eHh4eHh4eHh4eHh4eHh4eHh4eHh4eHh4eHh4eHh7/wAARCAL4BLADASIAAhEBAxEB/8QA"
    "HwAAAQUBAQEBAQEAAAAAAAAAAAECAwQFBgcICQoL/8QAtRAAAgEDAwIEAwUFBAQAAAF9AQIDAAQRBRIhMUEGE1FhByJxFDKBkaEII0KxwRVS0fAkM2JyggkK"
    "FhcYGRolJicoKSo0NTY3ODk6Q0RFRkdISUpTVFVWV1hZWmNkZWZnaGlqc3R1dnd4eXqDhIWGh4iJipKTlJWWl5iZmqKjpKWmp6ipqrKztLW2t7i5usLDxMXG"
    "x8jJytLT1NXW19jZ2uHi4+Tl5ufo6erx8vP09fb3+Pn6/8QAHwEAAwEBAQEBAQEBAQAAAAAAAAECAwQFBgcICQoL/8QAtREAAgECBAQDBAcFBAQAAQJ3AAEC"
    "AxEEBSExBhJBUQdhcRMiMoEIFEKRobHBCSMzUvAVYnLRChYkNOEl8RcYGRomJygpKjU2Nzg5OkNERUZHSElKU1RVVldYWVpjZGVmZ2hpanN0dXZ3eHl6goOE"
    "hYaHiImKkpOUlZaXmJmaoqOkpaanqKmqsrO0tba3uLm6wsPExcbHyMnK0tPU1dbX2Nna4uPk5ebn6Onq8vP09fb3+Pn6/9oADAMBAAIRAxEAPwD5xooIoxnv"
    "XsFWEPJ61G6nqKl6H1pMZOalhYrNzUbIc5HSrboDzTNvPpUi5SrRU7oKjKkZpCtYZS4pyrTwppBa5ERTGHtU7ioWHFCE0R4penQ0uKDVIyaJo5RJw5w3ZvX6"
    "0pBBx3qt71NFLgBX+Zf1Faxn3MpU+qH0n4VKE3LujbcPbqKZWljIb0opwHvSH6UCG0c06gCiwCAUvSnYNJg07CBT705wkn3wCfUdaaMg04cmgRDJbt1jO8fr"
    "Vc5GQa0OR0odEl4kHP8AeHWpcL7Fqo1uZ2KAPpViW3eP5h8yf3hUQFRa25qpJ7DcUhBp5HpSYpAM20oFOxS7aQy7ZuixhCdp9+hq1is1TwPpUsUroflPHcGi"
    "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"
)


width, height, fps = 1200, 760, 60
perPage = 15
cubeColors = {"red": (239, 101, 112), "blue": (83, 166, 239), "yellow": (250, 196, 77), "green": (84, 204, 145)}
baseColors = {
    "background": (8, 20, 38), "panelDark": (13, 29, 49), "panel": (24, 46, 70),
    "panelHover": (36, 66, 92), "text": (241, 247, 251), "muted": (151, 174, 192),
    "grid": (52, 78, 101), "accent": (55, 224, 211), "accentHot": (110, 240, 228),
}
PARS = {1: 2, 2: 5, 3: 6, 4: 8, 5: 3, 6: 8, 7: 2, 8: 10, 9: 8, 10: 11, 11: 12, 12: 15, 13: 18, 14: 6}
PARS.update(PARS_EXTRA)
portalColor = (181, 129, 255)
menuRoute = [(60, 640), (260, 640), (260, 520), (520, 520), (520, 700), (820, 700), (820, 560), (1100, 560), (1100, 700), (1160, 700)]


def stars(level, used):
    par = PARS.get(level.number, used)
    return 3 if used <= par else 2 if used <= par + 3 else 1


class ColorRoute:
    def __init__(self):
        pygame.init()
        pygame.display.set_caption("Color Route")
        pygame.display.set_icon(makeIcon(64))
        try:
            self.screen = pygame.display.set_mode((width, height), pygame.SCALED | pygame.RESIZABLE)
        except pygame.error:
            self.screen = pygame.display.set_mode((width, height))
        self.clock = pygame.time.Clock()
        self.running = True
        self.scene = "menu"
        self.levels = LEVELS
        self.game = None
        self.buttons = []
        self.draggedCard = None
        self.dragStart = (0, 0)
        self.dragPosition = (0, 0)
        self.executing = False
        self.executionIndex = 0
        self.executionTimer = 0
        self.won = False
        self.tutorialStep = -1
        self.message = ""
        self.clockT = 0.0
        self.visual = []
        self.blocked = {}
        self.winTimer = 0
        self.page = 0
        self.helpTopic = 0
        self.helpReturn = None
        self.savePath = Path(os.getenv("APPDATA", Path.home())) / "ColorRoute" / "save.json"
        self.saveData = {"unlocked": 1, "completed": [], "best": {}, "seen": []}
        self.loadSave()
        self.background = self.loadBackground()
        self.openMenu()

    @property
    def colors(self):
        return baseColors

    def loadBackground(self):
        try:
            data = base64.b64decode(BACKGROUND)
            image = pygame.image.load(io.BytesIO(data), "bg.jpg").convert()
            return pygame.transform.smoothscale(image, (width, height))
        except Exception:
            surface = pygame.Surface((width, height))
            for y in range(height):
                pygame.draw.line(surface, mix((10, 26, 48), (6, 14, 28), y / height), (0, y), (width, y))
            return surface

    def loadSave(self):
        try:
            saved = json.loads(self.savePath.read_text(encoding="utf-8"))
            for key in self.saveData:
                if key in saved:
                    self.saveData[key] = saved[key]
        except (OSError, ValueError, TypeError):
            pass

    def save(self):
        try:
            self.savePath.parent.mkdir(parents=True, exist_ok=True)
            self.savePath.write_text(json.dumps(self.saveData, ensure_ascii=False, indent=2), encoding="utf-8")
        except OSError:
            pass

    # ---------- scenes ----------
    def drawBackdrop(self, darkness=70):
        self.screen.blit(self.background, (0, 0))
        shade = pygame.Surface((width, height), pygame.SRCALPHA)
        shade.fill((4, 13, 28, darkness))
        self.screen.blit(shade, (0, 0))

    def openMenu(self):
        self.scene = "menu"
        self.buttons = [
            Button((455, 385, 290, 58), "Играть", self.openLevels, "accent"),
            Button((455, 460, 290, 58), "Справка", self.openHelp),
            Button((455, 535, 290, 58), "Выход", self.quit),
        ]

    def openLevels(self):
        self.scene = "levels"
        self.buttons = [
            Button((45, 685, 145, 48), "← Назад", self.openMenu),
            Button((1010, 685, 145, 48), "Справка", self.openHelp),
        ]
        if len(self.levels) > perPage:
            self.buttons += [
                Button((500, 685, 60, 48), "<", lambda: self.turnPage(-1)),
                Button((640, 685, 60, 48), ">", lambda: self.turnPage(1)),
            ]

    def turnPage(self, step):
        pages = (len(self.levels) + perPage - 1) // perPage
        self.page = max(0, min(pages - 1, self.page + step))

    def tileRect(self, index):
        index %= perPage
        return pygame.Rect(60 + (index % 5) * 220, 165 + (index // 5) * 155, 200, 135)

    def pageLevels(self):
        return list(enumerate(self.levels))[self.page * perPage:(self.page + 1) * perPage]

    # ---------- справка ----------
    def openHelp(self, topic=None):
        if self.scene == "help":
            return
        self.helpReturn = (self.scene, self.buttons)
        self.scene = "help"
        if topic is not None:
            self.helpTopic = topic
        self.buttons = [Button((45, 685, 145, 48), "← Назад", self.closeHelp)]

    def closeHelp(self):
        self.scene, self.buttons = self.helpReturn

    def helpTopicRect(self, index):
        return pygame.Rect(45, 130 + index * 58, 270, 48)

    def openGame(self, level):
        self.scene = "game"
        self.game = Game(level)
        self.draggedCard = None
        self.executing = False
        self.won = False
        self.blocked = {}
        self.tutorialStep = 0 if level.number == 1 and 1 not in self.saveData["completed"] else -1
        self.message = level.hint
        self.syncVisual(True)
        self.buttons = [
            Button((35, 695, 135, 44), "← Уровни", self.openLevels),
            Button((710, 660, 215, 54), "Запустить", self.startRoute, "accent"),
            Button((950, 660, 215, 54), "Очистить", self.clearRoute),
            Button((1030, 22, 135, 42), "Справка", self.openHelp),
        ]
        intro = {5: 3, 6: 4, 7: 5}.get(level.number)
        if intro is not None and intro not in self.saveData["seen"]:
            self.saveData["seen"].append(intro)
            self.save()
            self.openHelp(intro)

    def syncVisual(self, snap=False):
        if snap or len(self.visual) != len(self.game.cubes):
            self.visual = [pygame.Vector2(c["position"]) for c in self.game.cubes]

    def clearRoute(self):
        if not self.executing:
            self.game.clearQueue()
            self.game.resetCubes()
            self.syncVisual(True)
            self.message = "Очередь очищена"

    def startRoute(self):
        if self.executing or self.won or not self.game.queue:
            return
        self.game.resetCubes()
        self.syncVisual(True)
        self.executing = True
        self.executionIndex = 0
        self.executionTimer = 0.35
        self.blocked = {}
        self.message = "Маршрут выполняется..."

    def finishLevel(self):
        self.won = True
        self.winTimer = 0
        number = self.game.level.number
        used = len(self.game.queue)
        if number not in self.saveData["completed"]:
            self.saveData["completed"].append(number)
        best = self.saveData["best"]
        if str(number) not in best or used < best[str(number)]:
            best[str(number)] = used
        self.saveData["unlocked"] = min(len(self.levels), max(self.saveData["unlocked"], number + 1))
        self.save()
        self.message = "Маршрут найден!"
    def nextLevel(self):
        number = self.game.level.number
        if number < len(self.levels):
            self.openGame(self.levels[number])
        else:
            self.openLevels()

    def restartLevel(self):
        self.openGame(self.game.level)

    def quit(self):
        self.running = False

    # ---------- update ----------
    def update(self, dt):
        self.clockT += dt
        for key in list(self.blocked):
            self.blocked[key] -= dt
            if self.blocked[key] <= 0:
                del self.blocked[key]
        if self.scene != "game":
            return
        self.winTimer += dt
        self.syncVisual()
        ease = min(1.0, dt * 13)
        for i, cube in enumerate(self.game.cubes):
            target = pygame.Vector2(cube["position"])
            self.visual[i] += (target - self.visual[i]) * ease
        if not self.executing:
            return
        self.executionTimer -= dt
        if self.executionTimer > 0:
            return
        if self.executionIndex < len(self.game.queue):
            index = self.executionIndex
            moved = self.game.move(self.game.queue[index])
            self.executionIndex += 1
            if moved:
                self.message = f"Шаг {index + 1} из {len(self.game.queue)}"
                for i, a, b in self.game.teleports:
                    self.visual[i] = pygame.Vector2(b)
            else:
                self.message = "Этот ход заблокирован"
                self.blocked[index] = 0.7
            self.executionTimer = 0.5
        else:
            self.executing = False
            if self.game.isWon():
                self.finishLevel()
            else:
                self.message = "Не получилось — перестрой маршрут"

    # ---------- input ----------
    def queueRect(self):
        return pygame.Rect(710, 110, 455, 240)

    def cardRectangles(self):
        return [(card, pygame.Rect(722 + (index % 6) * 72, 405 + (index // 6) * 86, 64, 74)) for index, card in enumerate(self.game.inventory)]

    def queueCardRectangles(self):
        return [(index, card, pygame.Rect(727 + (index % 8) * 55, 150 + (index // 8) * 66, 50, 58)) for index, card in enumerate(self.game.queue)]

    def victoryButtons(self):
        last = self.game.level.number >= len(self.levels)
        return [
            (pygame.Rect(400, 470, 190, 52), "Заново", self.restartLevel),
            (pygame.Rect(610, 470, 190, 52), "К уровням" if last else "Дальше", self.openLevels if last else self.nextLevel),
        ]

    def handleGameEvent(self, event):
        if self.tutorialStep >= 0:
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and pygame.Rect(485, 480, 230, 52).collidepoint(event.pos):
                self.tutorialStep += 1
                if self.tutorialStep == 3:
                    self.tutorialStep = -1
            return True
        if self.won:
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                for rect, label, action in self.victoryButtons():
                    if rect.collidepoint(event.pos):
                        action()
                        break
            return True
        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_RETURN, pygame.K_SPACE):
                self.startRoute()
            elif event.key == pygame.K_BACKSPACE and not self.executing and self.game.queue:
                self.game.removeCard(len(self.game.queue) - 1)
            elif event.key == pygame.K_c:
                self.clearRoute()
            return False
        if self.executing:
            return False
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            for index, card, rect in self.queueCardRectangles():
                if rect.collidepoint(event.pos):
                    self.game.removeCard(index)
                    self.message = "Карточка вернулась в набор"
                    return True
            for card, rect in self.cardRectangles():
                if rect.collidepoint(event.pos) and self.game.inventory[card] > 0:
                    self.draggedCard, self.dragStart, self.dragPosition = card, event.pos, event.pos
                    return True
        elif event.type == pygame.MOUSEMOTION and self.draggedCard:
            self.dragPosition = event.pos
        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1 and self.draggedCard:
            click = pygame.Vector2(event.pos).distance_to(self.dragStart) < 8
            if (click or self.queueRect().collidepoint(event.pos)) and len(self.game.queue) < 24:
                self.game.addCard(self.draggedCard)
                self.message = f"В очереди: {len(self.game.queue)}"
            self.draggedCard = None
        return False

    def handleEvent(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            if self.scene == "help":
                self.closeHelp()
            elif self.scene == "game":
                self.openLevels()
            elif self.scene == "levels":
                self.openMenu()
            return
        if event.type == pygame.KEYDOWN and event.key == pygame.K_F1:
            if self.scene == "help":
                self.closeHelp()
            else:
                self.openHelp()
            return
        if self.scene == "help":
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                for index in range(len(HELP_TOPICS)):
                    if self.helpTopicRect(index).collidepoint(event.pos):
                        self.helpTopic = index
                        return
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                self.closeHelp()
                return
        if self.scene == "levels" and event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            for index, level in self.pageLevels():
                if self.tileRect(index).collidepoint(event.pos) and level.number <= self.saveData["unlocked"]:
                    self.openGame(level)
                    return
        if self.scene == "game":
            if self.handleGameEvent(event):
                return
            if self.tutorialStep >= 0 or self.won:
                return
        for button in self.buttons:
            if button.event(event):
                break

    # ---------- drawing: menu / levels ----------
    def routePoint(self, distance):
        total = sum(pygame.Vector2(menuRoute[i]).distance_to(menuRoute[i + 1]) for i in range(len(menuRoute) - 1))
        distance %= total
        for i in range(len(menuRoute) - 1):
            a, b = pygame.Vector2(menuRoute[i]), pygame.Vector2(menuRoute[i + 1])
            length = a.distance_to(b)
            if distance <= length:
                return a.lerp(b, distance / length)
            distance -= length
        return pygame.Vector2(menuRoute[-1])

    def drawMenu(self):
        self.drawBackdrop(55)
        pygame.draw.lines(self.screen, (30, 58, 82), False, menuRoute, 10)
        pygame.draw.lines(self.screen, (44, 80, 106), False, menuRoute, 2)
        for n, color in enumerate(cubeColors.values()):
            for trail in range(10):
                p = self.routePoint(self.clockT * 120 + n * 760 - trail * 14)
                pygame.draw.circle(self.screen, mix(color, (10, 22, 40), trail / 10), p, 9 - trail * 0.6)
        panel(self.screen, (375, 125, 450, 490), self.colors["panelDark"], 26, 225)
        text(self.screen, "COLOR", (600, 200), self.colors["text"], 60, True, True)
        text(self.screen, "ROUTE", (600, 262), self.colors["accent"], 60, True, True)
        for i, color in enumerate(cubeColors.values()):
            pygame.draw.rect(self.screen, color, (516 + i * 44, 308, 36, 6), border_radius=3)
        text(self.screen, "Каждый цвет знает свой путь", (600, 340), self.colors["muted"], 19, True)
        self.drawButtons()

    def drawLevels(self):
        self.drawBackdrop(110)
        done = len(self.saveData["completed"])
        text(self.screen, "Выбери маршрут", (600, 85), self.colors["text"], 44, True, True)
        text(self.screen, f"Пройдено {done} из {len(self.levels)}", (600, 130), self.colors["muted"], 18, True)
        mouse = pygame.mouse.get_pos()
        for index, level in self.pageLevels():
            rect = self.tileRect(index)
            open_ = level.number <= self.saveData["unlocked"]
            hover = open_ and rect.collidepoint(mouse)
            if hover:
                rect = rect.move(0, -4)
            panel(self.screen, rect, self.colors["panelHover"] if hover else self.colors["panel"], 16, 235 if open_ else 170)
            if not open_:
                text(self.screen, level.number, (rect.x + 16, rect.y + 10), (70, 92, 112), 34, False, True)
                text(self.screen, "закрыто", (rect.centerx, rect.centery + 22), (86, 108, 128), 17, True)
                continue
            text(self.screen, f"{level.number:02}", (rect.x + 16, rect.y + 10), self.colors["accent"], 34, False, True)
            text(self.screen, level.name, (rect.x + 16, rect.y + 58), self.colors["text"], 18, False, True)
            best = self.saveData["best"].get(str(level.number))
            got = stars(level, best) if best else 0
            for s in range(3):
                star(self.screen, (rect.x + 28 + s * 28, rect.bottom - 26), 11, (250, 196, 77) if s < got else (48, 70, 92))
            kinds = []
            if level.portals:
                kinds.append(portalColor)
            if level.switches:
                kinds.append((239, 101, 112))
            if level.belts:
                kinds.append((250, 196, 77))
            for k, color in enumerate(kinds):
                pygame.draw.circle(self.screen, color, (rect.right - 18 - k * 20, rect.y + 22), 6)
        if len(self.levels) > perPage:
            pages = (len(self.levels) + perPage - 1) // perPage
            text(self.screen, f"{self.page + 1} / {pages}", (600, 709), self.colors["muted"], 19, True, True)
        self.drawButtons()

    # ---------- drawing: help ----------
    def wrap(self, value, size, limit):
        lines, line = [], ""
        for word in value.split():
            trial = (line + " " + word).strip()
            if font(size).size(trial)[0] > limit and line:
                lines.append(line)
                line = word
            else:
                line = trial
        return lines + [line]

    def demoPositions(self, demo):
        frames = demo["frames"]
        step = 1.0
        t = self.clockT % (len(frames) * step)
        f, phase = int(t // step), (t % step)
        result = []
        for r in range(len(frames[f])):
            cur = pygame.Vector2(frames[f][r])
            prev = pygame.Vector2(frames[f - 1][r])
            if f in demo.get("snap", []):
                result.append(cur)
            else:
                result.append(prev.lerp(cur, min(1.0, phase / 0.4)))
        return result

    def drawDemo(self, demo, box):
        w, h = demo["size"]
        cell = min(box.width // w, box.height // h, 78)
        ox, oy = box.centerx - w * cell // 2, box.centery - h * cell // 2
        panel(self.screen, (ox - 14, oy - 14, w * cell + 28, h * cell + 28), self.colors["panelDark"], 18, 235)
        for y in range(h):
            for x in range(w):
                rect = pygame.Rect(ox + x * cell + 3, oy + y * cell + 3, cell - 6, cell - 6)
                pygame.draw.rect(self.screen, (24, 49, 70) if (x + y) % 2 == 0 else (29, 56, 78), rect, border_radius=9)
        for (x, y), direction in demo.get("belts", {}).items():
            self.drawBelt(ox + x * cell, oy + y * cell, cell, direction)
        for color, (x, y) in demo["goals"]:
            self.drawGoal(ox + x * cell, oy + y * cell, cell, cubeColors[color], False)
        for pair in demo.get("portals", []):
            for x, y in pair:
                self.drawPortal(ox + x * cell, oy + y * cell, cell)
        positions = self.demoPositions(demo)
        for x, y in demo.get("switches", []):
            pressed = any(abs(p.x - x) < 0.3 and abs(p.y - y) < 0.3 for p in positions)
            self.drawSwitch(ox + x * cell, oy + y * cell, cell, pressed)
        pressed = any(abs(p.x - x) < 0.3 and abs(p.y - y) < 0.3 for p in positions for x, y in demo.get("switches", []))
        for x, y in demo.get("gates", []):
            self.drawGate(ox + x * cell, oy + y * cell, cell, pressed)
        for x, y in demo.get("walls", []):
            self.drawWall(ox + x * cell, oy + y * cell, cell)
        for p, color in zip(positions, demo["robots"]):
            self.drawRobot(ox + p.x * cell, oy + p.y * cell, cell, cubeColors[color])

    def drawHelp(self):
        self.drawBackdrop(150)
        text(self.screen, "Справка", (45, 50), self.colors["text"], 40, False, True)
        mouse = pygame.mouse.get_pos()
        for index, (title, body, demo) in enumerate(HELP_TOPICS):
            rect = self.helpTopicRect(index)
            active = index == self.helpTopic
            fill = self.colors["accent"] if active else (self.colors["panelHover"] if rect.collidepoint(mouse) else self.colors["panel"])
            pygame.draw.rect(self.screen, fill, rect, border_radius=12)
            text(self.screen, title, (rect.x + 16, rect.centery - 12), (12, 27, 43) if active else self.colors["text"], 19, False, True)
        title, body, demo = HELP_TOPICS[self.helpTopic]
        panel(self.screen, (345, 40, 810, 625), self.colors["panelDark"], 22, 238)
        text(self.screen, title, (380, 62), self.colors["accent"], 32, False, True)
        y = 115
        for paragraph in body:
            for line in self.wrap(paragraph, 19, 740):
                text(self.screen, line, (380, y), self.colors["text"], 19)
                y += 28
            y += 12
        if demo:
            self.drawDemo(demo, pygame.Rect(380, y + 15, 740, 640 - (y + 15)))
        self.drawButtons()

    # ---------- drawing: board ----------
    def boardGeometry(self):
        level = self.game.level
        cell = min(620 // level.width, 540 // level.height)
        return 350 - cell * level.width // 2, 385 - cell * level.height // 2, cell

    def drawBoard(self):
        level = self.game.level
        startX, startY, cell = self.boardGeometry()
        panel(self.screen, (startX - 15, startY - 15, level.width * cell + 30, level.height * cell + 30), self.colors["panelDark"], 22, 244)
        for y in range(level.height):
            for x in range(level.width):
                rect = pygame.Rect(startX + x * cell + 3, startY + y * cell + 3, cell - 6, cell - 6)
                pygame.draw.rect(self.screen, (24, 49, 70) if (x + y) % 2 == 0 else (29, 56, 78), rect, border_radius=9)
                pygame.draw.line(self.screen, (44, 75, 96), (rect.left + 10, rect.top + 8), (rect.right - 10, rect.top + 8), 1)
        for (x, y), direction in level.belts.items():
            self.drawBelt(startX + x * cell, startY + y * cell, cell, direction)
        for color, (x, y) in level.goals:
            done = any(c["color"] == color and c["position"] == (x, y) for c in self.game.cubes)
            self.drawGoal(startX + x * cell, startY + y * cell, cell, cubeColors[color], done)
        for pair in level.portals:
            for x, y in pair:
                self.drawPortal(startX + x * cell, startY + y * cell, cell)
        for x, y in level.switches:
            pressed = any(c["position"] == (x, y) for c in self.game.cubes)
            self.drawSwitch(startX + x * cell, startY + y * cell, cell, pressed)
        closed = self.game.closedGates()
        for x, y in level.gates:
            self.drawGate(startX + x * cell, startY + y * cell, cell, (x, y) not in closed)
        for x, y in level.walls:
            self.drawWall(startX + x * cell, startY + y * cell, cell)
        order = sorted(range(len(self.game.cubes)), key=lambda i: self.visual[i].y)
        for i in order:
            v = self.visual[i]
            bob = math.sin(self.clockT * 3 + i * 1.7) * 1.5
            self.drawRobot(startX + v.x * cell, startY + v.y * cell + bob, cell, cubeColors[self.game.cubes[i]["color"]])

    def drawBelt(self, x, y, cell, direction):
        rect = pygame.Rect(x + 3, y + 3, cell - 6, cell - 6)
        pygame.draw.rect(self.screen, (40, 52, 60), rect, border_radius=9)
        pygame.draw.rect(self.screen, (92, 80, 48), rect, 2, border_radius=9)
        old = self.screen.get_clip()
        self.screen.set_clip(rect.inflate(-4, -4))
        d = pygame.Vector2(DIRS[direction])
        perp = pygame.Vector2(-d.y, d.x)
        center = pygame.Vector2(rect.center)
        for k in range(3):
            t = ((self.clockT * 0.9 + k / 3) % 1.0) - 0.5
            tip = center + d * (t * cell + cell * 0.12)
            back = tip - d * cell * 0.16
            pygame.draw.lines(self.screen, (250, 196, 77), False, [back + perp * cell * 0.2, tip, back - perp * cell * 0.2], max(2, cell // 22))
        self.screen.set_clip(old)

    def drawGoal(self, x, y, cell, color, done):
        center = (x + cell // 2, y + cell // 2)
        pulse = (math.sin(self.clockT * 3) + 1) / 2
        glow = pygame.Surface((cell, cell), pygame.SRCALPHA)
        pygame.draw.circle(glow, (*color, 90 if done else 28 + int(pulse * 26)), (cell // 2, cell // 2), cell // 2 - 5)
        self.screen.blit(glow, (x, y))
        pad = pygame.Rect(x + cell // 6, y + cell // 3, cell * 2 // 3, cell // 3)
        pygame.draw.ellipse(self.screen, (8, 20, 32), pad.move(0, 6))
        pygame.draw.ellipse(self.screen, color, pad, 4)
        pygame.draw.ellipse(self.screen, (213, 255, 250), pad.inflate(-cell // 4, -cell // 8), 2)
        for dx in (-1, 1):
            pygame.draw.circle(self.screen, color, (center[0] + dx * cell // 4, center[1]), 3)

    def drawPortal(self, x, y, cell):
        rect = pygame.Rect(x + cell // 8, y + cell // 4, cell * 3 // 4, cell // 2)
        glow = pygame.Surface((cell, cell), pygame.SRCALPHA)
        pygame.draw.circle(glow, (*portalColor, 40), (cell // 2, cell // 2), cell // 2 - 4)
        self.screen.blit(glow, (x, y))
        pygame.draw.ellipse(self.screen, (14, 10, 34), rect)
        for k in range(3):
            start = self.clockT * 2.5 + k * 2.1
            pygame.draw.arc(self.screen, mix(portalColor, (240, 225, 255), k / 3), rect.inflate(-k * cell // 8, -k * cell // 10), start, start + 1.5, 4)

    def drawSwitch(self, x, y, cell, pressed):
        rect = pygame.Rect(x + cell // 5, y + cell * 2 // 5, cell * 3 // 5, cell // 4)
        pygame.draw.ellipse(self.screen, (5, 14, 24), rect.move(0, 5))
        pygame.draw.ellipse(self.screen, (55, 224, 211) if pressed else (239, 101, 112), rect)
        pygame.draw.ellipse(self.screen, (220, 255, 250), rect.inflate(-cell // 4, -cell // 10), 2)

    def drawGate(self, x, y, cell, opened):
        post = max(7, cell // 9)
        left = pygame.Rect(x + cell // 6, y + cell // 7, post, cell * 5 // 7)
        right = pygame.Rect(x + cell - cell // 6 - post, y + cell // 7, post, cell * 5 // 7)
        color = (55, 224, 211) if opened else (239, 101, 112)
        if not opened:
            for k in range(3):
                barY = y + cell // 3 + k * cell // 7
                pygame.draw.line(self.screen, color, (left.right, barY), (right.left, barY), max(3, cell // 20))
        for p in (left, right):
            pygame.draw.rect(self.screen, (92, 106, 120), p, border_radius=4)
            pygame.draw.rect(self.screen, (145, 158, 170), p, 2, border_radius=4)
            pygame.draw.circle(self.screen, color, (p.centerx, p.top + 7), 3)

    def drawWall(self, x, y, cell):
        rect = pygame.Rect(x + 9, y + 12, cell - 18, cell - 24)
        pygame.draw.rect(self.screen, (4, 12, 22), rect.move(0, 7), border_radius=11)
        pygame.draw.rect(self.screen, (67, 79, 94), rect, border_radius=11)
        pygame.draw.polygon(self.screen, (103, 118, 132), [rect.topleft, rect.topright, (rect.right - 8, rect.top + 10), (rect.left + 8, rect.top + 10)])
        pygame.draw.polygon(self.screen, (45, 57, 71), [rect.topright, rect.bottomright, (rect.right - 8, rect.bottom - 8), (rect.right - 8, rect.top + 10)])
        stripeY = rect.centery - 5
        pygame.draw.rect(self.screen, (241, 181, 57), (rect.left + 8, stripeY, rect.width - 16, 10), border_radius=3)
        for stripeX in range(rect.left + 10, rect.right - 8, 18):
            pygame.draw.line(self.screen, (35, 38, 42), (stripeX, stripeY + 9), (stripeX + 7, stripeY), 4)

    def drawRobot(self, x, y, cell, color):
        body = pygame.Rect(int(x + cell // 5), int(y + cell // 4), cell * 3 // 5, cell // 2)
        pygame.draw.ellipse(self.screen, (3, 11, 20), (body.left - 4, body.bottom - 2, body.width + 8, 14))
        pygame.draw.rect(self.screen, color, body, border_radius=cell // 8)
        pygame.draw.rect(self.screen, tuple(max(0, v - 45) for v in color), (body.left + 6, body.centery, body.width - 12, body.height // 3), border_radius=6)
        face = pygame.Rect(body.left + 8, body.top + 8, body.width - 16, body.height // 3)
        pygame.draw.rect(self.screen, (10, 32, 48), face, border_radius=6)
        eye = max(2, cell // 28)
        blink = 0.4 if (self.clockT % 4) > 3.85 else 1
        for dx in (-1, 1):
            pygame.draw.ellipse(self.screen, (220, 255, 250), (face.centerx + dx * face.width // 5 - eye, face.centery - eye * blink, eye * 2, eye * 2 * blink + 1))
        pygame.draw.line(self.screen, color, (body.centerx, body.top), (body.centerx, body.top - cell // 9), 3)
        pygame.draw.circle(self.screen, (220, 255, 250), (body.centerx, body.top - cell // 9), max(2, cell // 30))
        for wx in (body.left + 10, body.right - 10):
            pygame.draw.circle(self.screen, (16, 28, 40), (wx, body.bottom), max(4, cell // 15))

    def drawArrow(self, rect, direction):
        cx, cy = rect.center
        size = min(rect.width, rect.height) // 3
        points = [(cx, cy - size), (cx + size, cy), (cx + size // 3, cy), (cx + size // 3, cy + size), (cx - size // 3, cy + size), (cx - size // 3, cy), (cx - size, cy)]
        angle = {"up": 0, "right": 90, "down": 180, "left": -90}[direction]
        rotated = []
        for px, py in points:
            v = pygame.Vector2(px - cx, py - cy).rotate(angle)
            rotated.append((cx + v.x, cy + v.y))
        pygame.draw.polygon(self.screen, (255, 255, 255), rotated)

    def drawCard(self, card, rect, count=None, dragging=False, state=None):
        colorName, direction = card
        color = cubeColors[colorName]
        pygame.draw.rect(self.screen, (2, 8, 18), rect.move(0, 5), border_radius=13)
        pygame.draw.rect(self.screen, color, rect, border_radius=13)
        pygame.draw.rect(self.screen, tuple(max(0, v - 28) for v in color), rect.inflate(-8, -8), border_radius=10)
        pygame.draw.line(self.screen, (255, 255, 255), (rect.left + 11, rect.top + 9), (rect.right - 11, rect.top + 9), 2)
        self.drawArrow(rect, direction)
        if count is not None:
            bubble = (rect.right - 4, rect.top + 4)
            pygame.draw.circle(self.screen, self.colors["panelDark"], bubble, 13)
            text(self.screen, count, bubble, self.colors["text"], 14, True, True)
        if dragging:
            pygame.draw.rect(self.screen, self.colors["accent"], rect, 3, border_radius=13)
        if state == "active":
            pygame.draw.rect(self.screen, (255, 255, 255), rect.inflate(6, 6), 3, border_radius=15)
        elif state == "blocked":
            pygame.draw.rect(self.screen, (255, 70, 80), rect.inflate(6, 6), 3, border_radius=15)

    def drawGame(self):
        self.drawBackdrop(145)
        level = self.game.level
        text(self.screen, f"{level.number:02}. {level.name}", (35, 24), self.colors["text"], 30, False, True)
        text(self.screen, self.message, (35, 66), self.colors["muted"], 17)
        self.drawBoard()
        queueRect = self.queueRect()
        panel(self.screen, queueRect, self.colors["panelDark"], 20, 240)
        used = len(self.game.queue)
        text(self.screen, "ОЧЕРЕДЬ МАРШРУТА", (730, 122), self.colors["muted"], 14, False, True)
        par = PARS.get(level.number)
        if par:
            label = f"{used} карт. · эталон {par}"
            image = font(14, True).render(label, True, self.colors["accent"] if used <= par else self.colors["muted"])
            self.screen.blit(image, (1148 - image.get_width(), 122))
        if not self.game.queue:
            text(self.screen, "Перетащи сюда карточки или кликни по ним", queueRect.center, self.colors["muted"], 17, True)
        for index, card, rect in self.queueCardRectangles():
            state = "blocked" if index in self.blocked else "active" if self.executing and index == self.executionIndex - 1 else None
            self.drawCard(card, rect, state=state)
            text(self.screen, index + 1, (rect.left + 6, rect.top + 4), (255, 255, 255), 11, False, True)
        text(self.screen, "ДОСТУПНЫЕ КАРТОЧКИ", (730, 372), self.colors["muted"], 14, False, True)
        for card, rect in self.cardRectangles():
            count = self.game.inventory[card]
            if count > 0:
                self.drawCard(card, rect, count)
            else:
                pygame.draw.rect(self.screen, self.colors["panelDark"], rect, border_radius=13)
                text(self.screen, "0", rect.center, self.colors["muted"], 20, True, True)
        text(self.screen, "Enter — запуск · Backspace — убрать последнюю · C — очистить", (710, 625), self.colors["muted"], 13)
        self.drawButtons()
        if self.draggedCard:
            dragRect = pygame.Rect(0, 0, 64, 74)
            dragRect.center = self.dragPosition
            self.drawCard(self.draggedCard, dragRect, dragging=True)
        if self.won:
            self.drawVictory()
        elif self.tutorialStep >= 0:
            self.drawTutorial()

    def drawTutorial(self):
        titles = ["1. Возьми карточку", "2. Собери маршрут", "3. Запусти"]
        descriptions = [
            "Перетащи цветную стрелку мышкой или просто кликни по ней.",
            "Карточки в очереди выполнятся по порядку. Клик по ней уберёт её.",
            "Нажми «Запустить» и доведи робота до платформы.",
        ]
        shade = pygame.Surface((width, height), pygame.SRCALPHA)
        shade.fill((3, 10, 22, 175))
        self.screen.blit(shade, (0, 0))
        panel(self.screen, (300, 225, 600, 340), self.colors["panelDark"], 26, 250)
        text(self.screen, "КАК ИГРАТЬ", (600, 275), self.colors["accent"], 16, True, True)
        text(self.screen, titles[self.tutorialStep], (600, 340), self.colors["text"], 32, True, True)
        text(self.screen, descriptions[self.tutorialStep], (600, 400), self.colors["muted"], 17, True)
        label = "Начать" if self.tutorialStep == 2 else "Дальше"
        Button((485, 480, 230, 52), label, lambda: None, "accent").draw(self.screen, self.colors)

    def drawVictory(self):
        shade = pygame.Surface((width, height), pygame.SRCALPHA)
        shade.fill((3, 10, 22, 190))
        self.screen.blit(shade, (0, 0))
        panel(self.screen, (360, 190, 480, 360), self.colors["panelDark"], 28, 250)
        used = len(self.game.queue)
        got = stars(self.game.level, used)
        text(self.screen, "Маршрут найден", (600, 245), self.colors["text"], 36, True, True)
        for s in range(3):
            grow = min(1, max(0, self.winTimer * 3 - s * 0.7))
            star(self.screen, (540 + s * 60, 320), 24 * (0.4 + 0.6 * grow), (250, 196, 77) if s < got else (48, 70, 92))
        par = PARS.get(self.game.level.number, used)
        text(self.screen, f"Карточек: {used}  ·  эталон: {par}", (600, 390), self.colors["muted"], 19, True)
        text(self.screen, "Все цвета на своих местах", (600, 425), self.colors["muted"], 16, True)
        for rect, label, action in self.victoryButtons():
            Button(rect, label, action, "accent" if label != "Заново" else "normal").draw(self.screen, self.colors)
    def drawButtons(self):
        for button in self.buttons:
            button.draw(self.screen, self.colors)

    def draw(self):
        {"menu": self.drawMenu, "levels": self.drawLevels, "game": self.drawGame, "help": self.drawHelp}[self.scene]()

    def run(self):
        while self.running:
            deltaTime = min(self.clock.tick(fps) / 1000, 0.05)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                else:
                    self.handleEvent(event)
            self.update(deltaTime)
            self.draw()
            pygame.display.flip()
        pygame.quit()


if __name__ == "__main__":
    ColorRoute().run()
