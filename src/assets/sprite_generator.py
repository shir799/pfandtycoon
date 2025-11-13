"""
Basis-Sprite-Generator
Enthält gemeinsame Funktionen für die prozedurale Sprite-Generierung
"""

import pygame
from typing import Tuple, Optional, List
import math


class SpriteGenerator:
    """Basis-Klasse für Sprite-Generatoren"""

    # Farbpalette für düstere Atmosphäre
    DARK_COLORS = {
        'bg_dark': (20, 20, 25),
        'bg_medium': (40, 40, 45),
        'bg_light': (60, 60, 65),

        'accent_red': (140, 40, 40),
        'accent_green': (40, 120, 50),
        'accent_blue': (40, 60, 120),
        'accent_yellow': (160, 150, 50),
        'accent_purple': (100, 50, 120),

        'text_white': (220, 220, 220),
        'text_gray': (140, 140, 140),

        'warning': (180, 60, 40),
        'success': (50, 140, 60),
        'danger': (160, 30, 30),

        'concrete': (80, 80, 85),
        'rust': (100, 60, 40),
        'glass': (120, 140, 150),
        'plastic': (70, 70, 80),
        'metal': (90, 90, 100),
    }

    def __init__(self):
        pygame.font.init()

    def generate(self, asset_id: str, size: Optional[Tuple[int, int]],
                **kwargs) -> pygame.Surface:
        """
        Generiert ein Sprite
        Muss von abgeleiteten Klassen implementiert werden
        """
        raise NotImplementedError

    def create_surface(self, size: Tuple[int, int],
                      transparent: bool = True) -> pygame.Surface:
        """Erstellt eine neue Surface"""
        if transparent:
            surface = pygame.Surface(size, pygame.SRCALPHA)
            surface.fill((0, 0, 0, 0))
        else:
            surface = pygame.Surface(size)
            surface.fill(self.DARK_COLORS['bg_dark'])
        return surface

    def draw_rounded_rect(self, surface: pygame.Surface,
                         color: Tuple[int, int, int],
                         rect: pygame.Rect,
                         radius: int,
                         width: int = 0):
        """Zeichnet ein abgerundetes Rechteck"""
        # Ecken
        pygame.draw.circle(surface, color, (rect.left + radius, rect.top + radius), radius, width)
        pygame.draw.circle(surface, color, (rect.right - radius, rect.top + radius), radius, width)
        pygame.draw.circle(surface, color, (rect.left + radius, rect.bottom - radius), radius, width)
        pygame.draw.circle(surface, color, (rect.right - radius, rect.bottom - radius), radius, width)

        # Seiten
        if width == 0:
            # Gefüllt
            pygame.draw.rect(surface, color, (rect.left + radius, rect.top, rect.width - 2*radius, rect.height))
            pygame.draw.rect(surface, color, (rect.left, rect.top + radius, rect.width, rect.height - 2*radius))
        else:
            # Umriss
            pygame.draw.line(surface, color, (rect.left + radius, rect.top),
                           (rect.right - radius, rect.top), width)
            pygame.draw.line(surface, color, (rect.left + radius, rect.bottom),
                           (rect.right - radius, rect.bottom), width)
            pygame.draw.line(surface, color, (rect.left, rect.top + radius),
                           (rect.left, rect.bottom - radius), width)
            pygame.draw.line(surface, color, (rect.right, rect.top + radius),
                           (rect.right, rect.bottom - radius), width)

    def draw_gradient_rect(self, surface: pygame.Surface,
                          color1: Tuple[int, int, int],
                          color2: Tuple[int, int, int],
                          rect: pygame.Rect,
                          vertical: bool = True):
        """Zeichnet ein Rechteck mit Farbverlauf"""
        if vertical:
            for y in range(rect.height):
                progress = y / rect.height
                color = self.interpolate_color(color1, color2, progress)
                pygame.draw.line(surface, color,
                               (rect.left, rect.top + y),
                               (rect.right, rect.top + y))
        else:
            for x in range(rect.width):
                progress = x / rect.width
                color = self.interpolate_color(color1, color2, progress)
                pygame.draw.line(surface, color,
                               (rect.left + x, rect.top),
                               (rect.left + x, rect.bottom))

    def interpolate_color(self, color1: Tuple[int, int, int],
                         color2: Tuple[int, int, int],
                         progress: float) -> Tuple[int, int, int]:
        """Interpoliert zwischen zwei Farben"""
        r = int(color1[0] + (color2[0] - color1[0]) * progress)
        g = int(color1[1] + (color2[1] - color1[1]) * progress)
        b = int(color1[2] + (color2[2] - color1[2]) * progress)
        return (r, g, b)

    def darken_color(self, color: Tuple[int, int, int],
                    factor: float) -> Tuple[int, int, int]:
        """Verdunkelt eine Farbe"""
        return tuple(int(c * factor) for c in color)

    def lighten_color(self, color: Tuple[int, int, int],
                     factor: float) -> Tuple[int, int, int]:
        """Hellt eine Farbe auf"""
        return tuple(min(255, int(c * factor)) for c in color)

    def add_noise(self, surface: pygame.Surface, intensity: float = 0.1):
        """Fügt Rauschen zu einer Surface hinzu"""
        import random
        pixels = pygame.surfarray.pixels3d(surface)
        noise = (random.random() - 0.5) * intensity * 255
        pixels[:] = pixels + noise
        del pixels

    def draw_shadow(self, surface: pygame.Surface,
                   shape: str,
                   rect: pygame.Rect,
                   offset: Tuple[int, int] = (2, 2),
                   blur: int = 1):
        """Zeichnet einen Schatten"""
        shadow_surf = pygame.Surface((rect.width + blur*2, rect.height + blur*2), pygame.SRCALPHA)
        shadow_color = (0, 0, 0, 100)

        shadow_rect = pygame.Rect(blur, blur, rect.width, rect.height)

        if shape == 'rect':
            pygame.draw.rect(shadow_surf, shadow_color, shadow_rect)
        elif shape == 'circle':
            center = shadow_rect.center
            radius = min(shadow_rect.width, shadow_rect.height) // 2
            pygame.draw.circle(shadow_surf, shadow_color, center, radius)
        elif shape == 'ellipse':
            pygame.draw.ellipse(shadow_surf, shadow_color, shadow_rect)

        surface.blit(shadow_surf, (rect.left + offset[0] - blur, rect.top + offset[1] - blur))

    def draw_pixel_circle(self, surface: pygame.Surface,
                         color: Tuple[int, int, int],
                         center: Tuple[int, int],
                         radius: int,
                         width: int = 0):
        """Zeichnet einen Kreis im Pixel-Art-Stil"""
        pygame.draw.circle(surface, color, center, radius, width)

    def draw_dithered_rect(self, surface: pygame.Surface,
                          color: Tuple[int, int, int],
                          rect: pygame.Rect,
                          pattern: str = 'checkerboard'):
        """Zeichnet ein Rechteck mit Dithering-Muster"""
        for y in range(rect.top, rect.bottom):
            for x in range(rect.left, rect.right):
                if pattern == 'checkerboard':
                    if (x + y) % 2 == 0:
                        surface.set_at((x, y), color)
                elif pattern == 'horizontal':
                    if y % 2 == 0:
                        surface.set_at((x, y), color)
                elif pattern == 'vertical':
                    if x % 2 == 0:
                        surface.set_at((x, y), color)
                elif pattern == 'diagonal':
                    if (x - y) % 2 == 0:
                        surface.set_at((x, y), color)

    def create_outline(self, surface: pygame.Surface,
                      color: Tuple[int, int, int],
                      thickness: int = 1) -> pygame.Surface:
        """Erstellt einen Umriss um ein Sprite"""
        mask = pygame.mask.from_surface(surface)
        outline_surf = pygame.Surface(surface.get_size(), pygame.SRCALPHA)

        for point in mask.outline():
            pygame.draw.circle(outline_surf, color, point, thickness)

        return outline_surf
