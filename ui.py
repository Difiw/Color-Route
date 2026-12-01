import pygame
from pathlib import Path


fontFolder = Path("C:/Windows/Fonts")


def font(size, bold=False):
    name = "segoeuib.ttf" if bold else "segoeui.ttf"
    path = fontFolder / name
    return pygame.font.Font(path if path.exists() else None, size)


def text(surface, value, position, color, size=22, center=False, bold=False):
    image = font(size, bold).render(str(value), True, color)
    rect = image.get_rect()
    if center:
        rect.center = position
    else:
        rect.topleft = position
    surface.blit(image, rect)
    return rect


def panel(surface, rect, color, radius=18, alpha=235, shadow=True):
    rect = pygame.Rect(rect)
    if shadow:
        shadowSurface = pygame.Surface((rect.width + 20, rect.height + 20), pygame.SRCALPHA)
        pygame.draw.rect(shadowSurface, (0, 0, 0, 70), (10, 10, rect.width, rect.height), border_radius=radius)
        surface.blit(shadowSurface, (rect.x - 4, rect.y + 3))
    layer = pygame.Surface(rect.size, pygame.SRCALPHA)
    pygame.draw.rect(layer, (*color, alpha), layer.get_rect(), border_radius=radius)
    pygame.draw.rect(layer, (255, 255, 255, 22), layer.get_rect(), 1, border_radius=radius)
    surface.blit(layer, rect)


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
        pygame.draw.rect(surface, (0, 0, 0, 55), self.rect.move(0, 4), border_radius=13)
        pygame.draw.rect(surface, color, self.rect, border_radius=13)
        pygame.draw.rect(surface, (255, 255, 255, 28), self.rect, 1, border_radius=13)
        text(surface, self.label, self.rect.center, labelColor, 20, True, True)
