import json
import os
from pathlib import Path

import pygame

from game import Game
from levels import getLevels
from ui import Button, panel, text


width, height, fps = 1200, 760, 60
cubeColors = {"red": (239, 101, 112), "blue": (83, 166, 239), "yellow": (250, 196, 77), "green": (84, 204, 145)}
baseColors = {
    "background": (8, 20, 38), "panelDark": (13, 29, 49), "panel": (24, 46, 70),
    "panelHover": (32, 59, 83), "text": (241, 247, 251), "muted": (151, 174, 192),
    "grid": (52, 78, 101), "accent": (55, 224, 211), "accentHot": (55, 224, 211),
}

class ColorRoute:
    def __init__(self):
        pygame.init()
        pygame.display.set_caption("Color Route")
        self.screen = pygame.display.set_mode((width, height))
        self.clock = pygame.time.Clock()
        self.running = True
        self.scene = "menu"
        self.levels = getLevels()
        self.game = None

        self.draggedCard = None
        self.dragPosition = (0, 0)
        self.executing = False
        self.executionIndex = 0
        self.executionTimer = 0
        self.won = False
        self.levelScroll = 0
        self.tutorialStep = -1
        self.message = ""
        self.savePath = Path(os.getenv("APPDATA", Path.home())) / "ColorRoute" / "save.json"
        self.saveData = {"unlocked": 1, "completed": []}
        self.loadSave()
        self.background = self.loadBackground()
        self.openMenu()

    @property
    def colors(self):
        return baseColors

    def loadBackground(self):
        path = Path(__file__).parent / "assets" / "route_background.png"
        try:
            image = pygame.image.load(path).convert()
            return pygame.transform.smoothscale(image, (width, height))
        except pygame.error:
            return pygame.Surface((width, height))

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

    def drawBackdrop(self, darkness=70):
        self.screen.blit(self.background, (0, 0))
        shade = pygame.Surface((width, height), pygame.SRCALPHA)
        shade.fill((4, 13, 28, darkness))
        self.screen.blit(shade, (0, 0))

    def openMenu(self):
        self.scene = "menu"
        self.buttons = [
            Button((455, 375, 290, 58), "Играть", self.openLevels, "accent"),
            Button((455, 450, 290, 58), "Выход", self.quit),
        ]

    def openLevels(self):
        self.scene = "levels"
        self.levelScroll = 0
        self.buildLevelButtons()

    def buildLevelButtons(self):
        self.buttons = [Button((45, 675, 145, 48), "← Назад", self.openMenu)]
        for index, level in enumerate(self.levels):
            x, y = 260, 180 + index * 80 - self.levelScroll
            enabled = level.number <= self.saveData["unlocked"]
            mark = "  —  ПРОЙДЕН" if level.number in self.saveData["completed"] else ""
            label = f"{level.number}. {level.name}{mark}" if enabled else f"{level.number}. Закрыто"
            self.buttons.append(Button((x, y, 680, 64), label, lambda selected=level: self.openGame(selected), enabled=enabled))

    def openGame(self, level):
        self.scene = "game"
        self.game = Game(level)
        self.draggedCard = None
        self.executing = False
        self.won = False
        self.tutorialStep = 0 if level.number == 1 else -1
        if level.portals and level.gates:
            self.message = "Сначала открой ворота, затем используй телепорт"
        elif level.portals:
            self.message = "Вход в портал мгновенно переносит робота"
        elif level.gates:
            self.message = "Робот на панели держит ворота открытыми"
        else:
            self.message = "Перетащи карточки в очередь"
        self.buttons = [
            Button((35, 690, 135, 44), "← Уровни", self.openLevels),
            Button((735, 630, 190, 48), "Запустить", self.startRoute, "accent"),
            Button((945, 630, 190, 48), "Очистить", self.clearRoute),
        ]

    def clearRoute(self):
        if not self.executing:
            self.game.clearQueue()
            self.game.resetCubes()
            self.message = "Очередь очищена"

    def startRoute(self):
        if self.executing or self.won or not self.game.queue:
            return
        self.game.resetCubes()
        self.executing = True
        self.executionIndex = 0
        self.executionTimer = 0.2
        self.message = "Маршрут выполняется..."

    def finishLevel(self):
        self.won = True
        number = self.game.level.number
        if number not in self.saveData["completed"]:
            self.saveData["completed"].append(number)
        self.saveData["unlocked"] = min(len(self.levels), max(self.saveData["unlocked"], number + 1))
        self.save()
        self.message = "Маршрут найден!"

    def nextLevel(self):
        number = self.game.level.number
        self.openGame(self.levels[number]) if number < len(self.levels) else self.openLevels()

    def quit(self):
        self.running = False

    def update(self, deltaTime):
        if not self.executing:
            return
        self.executionTimer -= deltaTime
        if self.executionTimer > 0:
            return
        if self.executionIndex < len(self.game.queue):
            moved = self.game.move(self.game.queue[self.executionIndex])
            self.executionIndex += 1
            self.message = "Команда выполнена" if moved else "Этот ход заблокирован"
            self.executionTimer = 0.42
        else:
            self.executing = False
            self.finishLevel() if self.game.isWon() else setattr(self, "message", "Не получилось — перестрой маршрут")

    def queueRect(self):
        return pygame.Rect(710, 115, 455, 190)

    def cardRectangles(self):
        return [(card, pygame.Rect(735 + (index % 5) * 82, 385 + (index // 5) * 94, 68, 74)) for index, card in enumerate(self.game.inventory)]

    def queueCardRectangles(self):
        return [(index, card, pygame.Rect(735 + (index % 6) * 68, 165 + (index // 6) * 76, 56, 64)) for index, card in enumerate(self.game.queue)]

    def handleGameEvent(self, event):
        if self.tutorialStep >= 0:
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and pygame.Rect(485, 480, 230, 52).collidepoint(event.pos):
                self.tutorialStep += 1
                if self.tutorialStep == 3:
                    self.tutorialStep = -1
            return
        if self.won:
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and pygame.Rect(455, 440, 290, 58).collidepoint(event.pos):
                self.nextLevel()
            return
        if self.executing:
            return
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            for index, card, rect in self.queueCardRectangles():
                if rect.collidepoint(event.pos):
                    self.game.removeCard(index)
                    self.message = "Карточка вернулась в набор"
                    return
            for card, rect in self.cardRectangles():
                if rect.collidepoint(event.pos) and self.game.inventory[card] > 0:
                    self.draggedCard, self.dragPosition = card, event.pos
                    return
        elif event.type == pygame.MOUSEMOTION and self.draggedCard:
            self.dragPosition = event.pos
        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1 and self.draggedCard:
            if self.queueRect().collidepoint(event.pos):
                self.game.addCard(self.draggedCard)
                self.message = f"В очереди: {len(self.game.queue)}"
            self.draggedCard = None

    def handleEvent(self, event):
        if self.scene == "levels" and event.type == pygame.MOUSEWHEEL:
            maxScroll = max(0, len(self.levels) * 80 - 420)
            self.levelScroll = max(0, min(maxScroll, self.levelScroll - event.y * 55))
            self.buildLevelButtons()
            return
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            if self.scene == "game": self.openLevels()
            elif self.scene == "levels": self.openMenu()
            return
        if self.scene == "game":
            self.handleGameEvent(event)
        for index, button in enumerate(self.buttons):
            visibleLevelButton = button.rect.top >= 175 and button.rect.bottom <= 610
            if self.scene != "levels" or index == 0 or visibleLevelButton:
                button.event(event)

    def drawMenu(self):
        self.drawBackdrop(45)
        panel(self.screen, (375, 145, 450, 465), self.colors["panelDark"], 26, 218)
        text(self.screen, "COLOR", (600, 215), self.colors["text"], 58, True, True)
        text(self.screen, "ROUTE", (600, 272), self.colors["accent"], 58, True, True)
        text(self.screen, "Каждый цвет знает свой путь", (600, 318), self.colors["muted"], 19, True)
        self.drawButtons()

    def drawLevels(self):
        self.drawBackdrop(105)
        text(self.screen, "Выбери маршрут", (600, 95), self.colors["text"], 44, True, True)
        text(self.screen, "Колесо мыши прокручивает список", (600, 145), self.colors["muted"], 18, True)
        for button in self.buttons[1:]:
            if button.rect.top >= 175 and button.rect.bottom <= 610:
                button.draw(self.screen, self.colors)
        self.buttons[0].draw(self.screen, self.colors)
        if len(self.levels) > 5:
            track = pygame.Rect(975, 180, 5, 420)
            pygame.draw.rect(self.screen, self.colors["panel"], track, border_radius=3)
            maxScroll = len(self.levels) * 80 - 420
            handleHeight = max(55, int(track.height * 420 / (len(self.levels) * 80)))
            handleY = track.y + int((track.height - handleHeight) * self.levelScroll / maxScroll)
            pygame.draw.rect(self.screen, self.colors["accent"], (track.x, handleY, track.width, handleHeight), border_radius=3)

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
        for first, second in level.portals:
            self.drawPortal(startX + first[0] * cell, startY + first[1] * cell, cell, (181, 129, 255))
            self.drawPortal(startX + second[0] * cell, startY + second[1] * cell, cell, (181, 129, 255))
        for x, y in level.switches:
            pressed = any(cube["position"] == (x, y) for cube in self.game.cubes)
            self.drawSwitch(startX + x * cell, startY + y * cell, cell, pressed)
        for x, y in level.gates:
            self.drawGate(startX + x * cell, startY + y * cell, cell, (x, y) not in self.game.closedGates())
        for color, (x, y) in level.goals:
            self.drawGoal(startX + x * cell, startY + y * cell, cell, cubeColors[color])
        for x, y in level.walls:
            self.drawWall(startX + x * cell, startY + y * cell, cell)
        for cube in self.game.cubes:
            x, y = cube["position"]
            self.drawRobot(startX + x * cell, startY + y * cell, cell, cubeColors[cube["color"]])

    def drawGoal(self, x, y, cell, color):
        center = (x + cell // 2, y + cell // 2)
        glow = pygame.Surface((cell, cell), pygame.SRCALPHA)
        pygame.draw.circle(glow, (*color, 35), (cell // 2, cell // 2), cell // 2 - 5)
        self.screen.blit(glow, (x, y))
        pad = pygame.Rect(x + cell // 6, y + cell // 3, cell * 2 // 3, cell // 3)
        pygame.draw.ellipse(self.screen, (8, 20, 32), pad.move(0, 6))
        pygame.draw.ellipse(self.screen, color, pad, 4)
        pygame.draw.ellipse(self.screen, (213, 255, 250), pad.inflate(-cell // 4, -cell // 8), 2)
        for dx in (-1, 1):
            pygame.draw.circle(self.screen, color, (center[0] + dx * cell // 4, center[1]), 3)

    def drawPortal(self, x, y, cell, color):
        center = (x + cell // 2, y + cell // 2)
        glow = pygame.Surface((cell, cell), pygame.SRCALPHA)
        pygame.draw.circle(glow, (*color, 35), (cell // 2, cell // 2), cell // 2 - 4)
        self.screen.blit(glow, (x, y))
        pygame.draw.ellipse(self.screen, (7, 13, 30), (x + cell // 7, y + cell // 3, cell * 5 // 7, cell // 3))
        pygame.draw.ellipse(self.screen, color, (x + cell // 7, y + cell // 3, cell * 5 // 7, cell // 3), 5)
        pygame.draw.ellipse(self.screen, (225, 210, 255), (x + cell // 4, y + cell * 5 // 12, cell // 2, cell // 6), 2)

    def drawSwitch(self, x, y, cell, pressed):
        rect = pygame.Rect(x + cell // 5, y + cell * 2 // 5, cell * 3 // 5, cell // 4)
        pygame.draw.ellipse(self.screen, (5, 14, 24), rect.move(0, 5))
        pygame.draw.ellipse(self.screen, (55, 224, 211) if pressed else (239, 101, 112), rect)
        pygame.draw.ellipse(self.screen, (220, 255, 250), rect.inflate(-cell // 4, -cell // 10), 2)

    def drawGate(self, x, y, cell, opened):
        postWidth = max(7, cell // 9)
        left = pygame.Rect(x + cell // 6, y + cell // 7, postWidth, cell * 5 // 7)
        right = pygame.Rect(x + cell - cell // 6 - postWidth, y + cell // 7, postWidth, cell * 5 // 7)
        for post in (left, right):
            pygame.draw.rect(self.screen, (92, 106, 120), post, border_radius=4)
            pygame.draw.rect(self.screen, (145, 158, 170), post, 2, border_radius=4)
        color = (55, 224, 211) if opened else (239, 101, 112)
        pygame.draw.circle(self.screen, color, (left.centerx, left.top + 7), 3)
        pygame.draw.circle(self.screen, color, (right.centerx, right.top + 7), 3)
        if not opened:
            for offset in (0, 1, 2):
                barY = y + cell // 3 + offset * cell // 7
                pygame.draw.line(self.screen, color, (left.right, barY), (right.left, barY), max(2, cell // 22))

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
        body = pygame.Rect(x + cell // 5, y + cell // 4, cell * 3 // 5, cell // 2)
        pygame.draw.ellipse(self.screen, (3, 11, 20), (body.left - 4, body.bottom - 2, body.width + 8, 14))
        pygame.draw.rect(self.screen, color, body, border_radius=cell // 8)
        pygame.draw.rect(self.screen, tuple(max(0, value - 45) for value in color), (body.left + 6, body.centery, body.width - 12, body.height // 3), border_radius=6)
        screen = pygame.Rect(body.left + 8, body.top + 8, body.width - 16, body.height // 3)
        pygame.draw.rect(self.screen, (10, 32, 48), screen, border_radius=6)
        eyeY = screen.centery
        pygame.draw.circle(self.screen, (220, 255, 250), (screen.centerx - screen.width // 5, eyeY), max(2, cell // 28))
        pygame.draw.circle(self.screen, (220, 255, 250), (screen.centerx + screen.width // 5, eyeY), max(2, cell // 28))
        pygame.draw.line(self.screen, color, (body.centerx, body.top), (body.centerx, body.top - cell // 9), 3)
        pygame.draw.circle(self.screen, (220, 255, 250), (body.centerx, body.top - cell // 9), max(2, cell // 30))
        pygame.draw.circle(self.screen, (16, 28, 40), (body.left + 10, body.bottom), max(4, cell // 15))
        pygame.draw.circle(self.screen, (16, 28, 40), (body.right - 10, body.bottom), max(4, cell // 15))

    def drawArrow(self, rect, direction):
        cx, cy = rect.center
        size = min(rect.width, rect.height) // 3
        points = [(cx, cy - size), (cx + size, cy), (cx + size // 3, cy), (cx + size // 3, cy + size), (cx - size // 3, cy + size), (cx - size // 3, cy), (cx - size, cy)]
        angle = {"up": 0, "right": 90, "down": 180, "left": -90}[direction]
        rotated = []
        for px, py in points:
            vector = pygame.Vector2(px - cx, py - cy).rotate(angle)
            rotated.append((cx + vector.x, cy + vector.y))
        pygame.draw.polygon(self.screen, (255, 255, 255), rotated)

    def drawCard(self, card, rect, count=None, dragging=False):
        colorName, direction = card
        color = cubeColors[colorName]
        pygame.draw.rect(self.screen, (2, 8, 18), rect.move(0, 5), border_radius=13)
        pygame.draw.rect(self.screen, color, rect, border_radius=13)
        pygame.draw.rect(self.screen, tuple(max(0, value - 28) for value in color), rect.inflate(-8, -8), border_radius=10)
        pygame.draw.line(self.screen, (255, 255, 255), (rect.left + 11, rect.top + 9), (rect.right - 11, rect.top + 9), 2)
        self.drawArrow(rect, direction)
        if count is not None:
            bubble = (rect.right - 4, rect.top + 4)
            pygame.draw.circle(self.screen, self.colors["panelDark"], bubble, 13)
            text(self.screen, count, bubble, self.colors["text"], 14, True, True)
        if dragging: pygame.draw.rect(self.screen, self.colors["accent"], rect, 3, border_radius=13)

    def drawGame(self):
        self.drawBackdrop(145)
        level = self.game.level
        text(self.screen, f"{level.number:02}. {level.name}", (35, 28), self.colors["text"], 30, False, True)
        text(self.screen, self.message, (35, 67), self.colors["muted"], 17)
        self.drawBoard()
        queueRect = self.queueRect()
        panel(self.screen, queueRect, self.colors["panelDark"], 20, 240)
        text(self.screen, "ОЧЕРЕДЬ МАРШРУТА", (735, 130), self.colors["muted"], 14, False, True)
        if not self.game.queue: text(self.screen, "Перетащи сюда карточки", queueRect.center, self.colors["muted"], 18, True)
        for index, card, rect in self.queueCardRectangles():
            self.drawCard(card, rect)
            text(self.screen, index + 1, (rect.left + 6, rect.top + 5), (255, 255, 255), 11, False, True)
        text(self.screen, "ДОСТУПНЫЕ КАРТОЧКИ", (735, 347), self.colors["muted"], 14, False, True)
        for card, rect in self.cardRectangles():
            count = self.game.inventory[card]
            if count > 0: self.drawCard(card, rect, count)
            else:
                pygame.draw.rect(self.screen, self.colors["panelDark"], rect, border_radius=13)
                text(self.screen, "0", rect.center, self.colors["muted"], 20, True, True)
        text(self.screen, "Карточек конечное число. Клик по карточке в очереди возвращает её.", (735, 565), self.colors["muted"], 14)
        self.drawButtons()
        if self.draggedCard:
            dragRect = pygame.Rect(0, 0, 68, 74); dragRect.center = self.dragPosition
            self.drawCard(self.draggedCard, dragRect, dragging=True)
        if self.won:
            self.drawVictory()
        elif self.tutorialStep >= 0:
            self.drawTutorial()

    def drawTutorial(self):
        titles = ["1. Возьми карточку", "2. Собери маршрут", "3. Запусти"]
        descriptions = [
            "Зажми цветную стрелку мышкой и перетащи её.",
            "Положи карточки в очередь в нужном порядке.",
            "Нажми «Запустить» и доведи робота до платформы.",
        ]
        shade = pygame.Surface((width, height), pygame.SRCALPHA)
        shade.fill((3, 10, 22, 175))
        self.screen.blit(shade, (0, 0))
        panel(self.screen, (330, 225, 540, 340), self.colors["panelDark"], 26, 250)
        text(self.screen, "КАК ИГРАТЬ", (600, 275), self.colors["accent"], 16, True, True)
        text(self.screen, titles[self.tutorialStep], (600, 340), self.colors["text"], 32, True, True)
        text(self.screen, descriptions[self.tutorialStep], (600, 400), self.colors["muted"], 18, True)
        label = "Начать" if self.tutorialStep == 2 else "Дальше"
        Button((485, 480, 230, 52), label, lambda: None, "accent").draw(self.screen, self.colors)

    def drawVictory(self):
        shade = pygame.Surface((width, height), pygame.SRCALPHA); shade.fill((3, 10, 22, 190)); self.screen.blit(shade, (0, 0))
        panel(self.screen, (360, 205, 480, 350), self.colors["panelDark"], 28, 250)
        pygame.draw.circle(self.screen, self.colors["accent"], (600, 285), 42)
        pygame.draw.lines(self.screen, (8, 24, 38), False, [(581, 286), (595, 300), (620, 270)], 7)
        text(self.screen, "Маршрут найден", (600, 355), self.colors["text"], 36, True, True)
        text(self.screen, "Все цвета на своих местах", (600, 400), self.colors["muted"], 19, True)
        Button((455, 440, 290, 58), "Следующий уровень", self.nextLevel, "accent").draw(self.screen, self.colors)

    def drawButtons(self):
        for button in self.buttons: button.draw(self.screen, self.colors)

    def draw(self):
        {"menu": self.drawMenu, "levels": self.drawLevels, "game": self.drawGame}[self.scene]()

    def run(self):
        while self.running:
            deltaTime = self.clock.tick(fps) / 1000
            for event in pygame.event.get():
                if event.type == pygame.QUIT: self.running = False
                else: self.handleEvent(event)
            self.update(deltaTime)
            self.draw()
            pygame.display.flip()
        pygame.quit()


if __name__ == "__main__":
    ColorRoute().run()
