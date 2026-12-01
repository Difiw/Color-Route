directions = {
    "up": (0, -1),
    "down": (0, 1),
    "left": (-1, 0),
    "right": (1, 0),
}


class Game:
    def __init__(self, level):
        self.level = level
        self.restart()

    def restart(self):
        self.cubes = [{"color": color, "position": position} for color, position in self.level.cubes]
        self.queue = []
        self.inventory = dict(self.level.cards)

    def addCard(self, card):
        if self.inventory.get(card, 0) < 1:
            return False
        self.inventory[card] -= 1
        self.queue.append(card)
        return True

    def removeCard(self, index):
        if 0 <= index < len(self.queue):
            card = self.queue.pop(index)
            self.inventory[card] = self.inventory.get(card, 0) + 1

    def clearQueue(self):
        while self.queue:
            self.removeCard(len(self.queue) - 1)

    def resetCubes(self):
        self.cubes = [{"color": color, "position": position} for color, position in self.level.cubes]

    def move(self, card):
        color, direction = card
        dx, dy = directions[direction]
        moving = {index for index, cube in enumerate(self.cubes) if cube["color"] == color}
        positions = {}
        for index in moving:
            x, y = self.cubes[index]["position"]
            nextPosition = (x + dx, y + dy)
            if not self.canMove(nextPosition, moving):
                return False
            positions[index] = nextPosition
        if len(set(positions.values())) != len(positions):
            return False
        for index, position in positions.items():
            self.cubes[index]["position"] = position
        self.usePortals()
        return True

    def canMove(self, position, moving):
        x, y = position
        if not (0 <= x < self.level.width and 0 <= y < self.level.height):
            return False
        if position in self.level.walls or position in self.closedGates():
            return False
        return not any(index not in moving and cube["position"] == position for index, cube in enumerate(self.cubes))

    def closedGates(self):
        switchPressed = any(cube["position"] in self.level.switches for cube in self.cubes)
        return [] if switchPressed else self.level.gates

    def usePortals(self):
        occupied = {cube["position"] for cube in self.cubes}
        for cube in self.cubes:
            for first, second in self.level.portals:
                destination = second if cube["position"] == first else first if cube["position"] == second else None
                if destination and destination not in occupied:
                    occupied.remove(cube["position"])
                    cube["position"] = destination
                    occupied.add(destination)
                    break

    def isWon(self):
        goals = list(self.level.goals)
        for cube in self.cubes:
            item = (cube["color"], cube["position"])
            if item not in goals:
                return False
            goals.remove(item)
        return not goals
