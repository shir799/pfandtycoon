"""
Prozedurale Generierung von Pfandflaschen-Sprites
"""

import pygame
from typing import Tuple, Optional
from .sprite_generator import SpriteGenerator


class BottleSpriteGenerator(SpriteGenerator):
    """Generator für Pfandflaschen-Sprites"""

    # Flaschentypen und ihre Eigenschaften
    BOTTLE_TYPES = {
        'einweg_plastik': {
            'color': (120, 140, 150, 180),
            'cap_color': (220, 60, 40),
            'height_ratio': 3.5,
            'width_ratio': 1.0,
            'has_label': True,
            'label_color': (200, 200, 210),
        },
        'mehrweg_glas': {
            'color': (80, 120, 80, 200),
            'cap_color': (180, 160, 60),
            'height_ratio': 3.0,
            'width_ratio': 1.0,
            'has_label': True,
            'label_color': (220, 220, 220),
        },
        'mehrweg_plastik': {
            'color': (100, 100, 120, 190),
            'cap_color': (40, 80, 160),
            'height_ratio': 3.2,
            'width_ratio': 1.1,
            'has_label': True,
            'label_color': (180, 180, 190),
        },
        'dose': {
            'color': (150, 150, 160),
            'cap_color': (140, 140, 150),
            'height_ratio': 1.8,
            'width_ratio': 1.0,
            'has_label': True,
            'label_color': (200, 60, 60),
        },
        'bier_flasche': {
            'color': (60, 40, 20, 220),
            'cap_color': (180, 160, 60),
            'height_ratio': 3.5,
            'width_ratio': 0.9,
            'has_label': True,
            'label_color': (200, 180, 100),
        },
    }

    def generate(self, asset_id: str, size: Optional[Tuple[int, int]],
                **kwargs) -> pygame.Surface:
        """Generiert ein Flaschen-Sprite"""
        bottle_type = kwargs.get('bottle_type', 'einweg_plastik')
        condition = kwargs.get('condition', 1.0)  # 0.0 = kaputt, 1.0 = perfekt

        if size is None:
            size = (32, 48)

        properties = self.BOTTLE_TYPES.get(bottle_type, self.BOTTLE_TYPES['einweg_plastik'])

        surface = self.create_surface(size, transparent=True)

        # Flasche zeichnen
        if bottle_type == 'dose':
            self._draw_can(surface, size, properties, condition)
        else:
            self._draw_bottle(surface, size, properties, condition)

        return surface

    def _draw_bottle(self, surface: pygame.Surface, size: Tuple[int, int],
                    properties: dict, condition: float):
        """Zeichnet eine Flasche"""
        width, height = size

        # Flaschenmaße
        bottle_width = int(width * 0.6)
        bottle_height = int(height * 0.75)
        bottle_x = (width - bottle_width) // 2
        bottle_y = int(height * 0.15)

        # Hauptkörper der Flasche
        body_rect = pygame.Rect(bottle_x, bottle_y, bottle_width, bottle_height)

        # Flaschenkörper mit Gradient
        color = properties['color']
        if len(color) == 4:
            # Mit Alpha
            base_color = color[:3]
            alpha = color[3]
        else:
            base_color = color
            alpha = 255

        # Körper zeichnen
        darker_color = self.darken_color(base_color, 0.8)
        lighter_color = self.lighten_color(base_color, 1.2)

        # Hauptkörper
        for y in range(bottle_height):
            progress = y / bottle_height
            current_color = self.interpolate_color(lighter_color, darker_color, progress)
            line_alpha = int(alpha * condition)

            pygame.draw.line(surface, (*current_color, line_alpha),
                           (bottle_x, bottle_y + y),
                           (bottle_x + bottle_width, bottle_y + y))

        # Hals
        neck_width = bottle_width // 2
        neck_height = int(height * 0.15)
        neck_x = bottle_x + (bottle_width - neck_width) // 2
        neck_y = bottle_y - neck_height

        neck_rect = pygame.Rect(neck_x, neck_y, neck_width, neck_height)
        pygame.draw.rect(surface, (*base_color, int(alpha * condition)), neck_rect)

        # Verschluss
        cap_height = int(height * 0.08)
        cap_rect = pygame.Rect(neck_x - 2, neck_y - cap_height, neck_width + 4, cap_height)
        pygame.draw.rect(surface, properties['cap_color'], cap_rect)
        pygame.draw.rect(surface, self.darken_color(properties['cap_color'], 0.7), cap_rect, 1)

        # Label (falls vorhanden)
        if properties['has_label']:
            label_height = bottle_height // 3
            label_y = bottle_y + (bottle_height - label_height) // 2
            label_rect = pygame.Rect(bottle_x + 2, label_y, bottle_width - 4, label_height)

            # Label-Hintergrund
            label_color = properties['label_color']
            pygame.draw.rect(surface, (*label_color, int(200 * condition)), label_rect)
            pygame.draw.rect(surface, self.darken_color(label_color, 0.6), label_rect, 1)

        # Glanzeffekt
        highlight_width = bottle_width // 4
        highlight_height = bottle_height // 3
        highlight_x = bottle_x + bottle_width - highlight_width - 2
        highlight_y = bottle_y + 5

        for y in range(highlight_height):
            alpha_val = int(80 * (1 - y / highlight_height) * condition)
            pygame.draw.line(surface, (255, 255, 255, alpha_val),
                           (highlight_x, highlight_y + y),
                           (highlight_x + highlight_width // 2, highlight_y + y))

        # Beschädigungen bei schlechtem Zustand
        if condition < 0.7:
            self._add_damage(surface, body_rect, 1.0 - condition)

    def _draw_can(self, surface: pygame.Surface, size: Tuple[int, int],
                 properties: dict, condition: float):
        """Zeichnet eine Dose"""
        width, height = size

        # Dosenmaße
        can_width = int(width * 0.7)
        can_height = int(height * 0.7)
        can_x = (width - can_width) // 2
        can_y = (height - can_height) // 2

        # Hauptkörper
        body_rect = pygame.Rect(can_x, can_y, can_width, can_height)

        # Metallischer Effekt
        base_color = properties['color']
        lighter = self.lighten_color(base_color, 1.3)
        darker = self.darken_color(base_color, 0.7)

        # Dose mit Metalleffekt
        for y in range(can_height):
            # Wellenmuster für Metalleffekt
            wave = abs((y % 8) - 4) / 4
            current_color = self.interpolate_color(darker, lighter, wave)

            pygame.draw.line(surface, current_color,
                           (can_x, can_y + y),
                           (can_x + can_width, can_y + y))

        # Obere und untere Kanten
        pygame.draw.line(surface, darker, (can_x, can_y), (can_x + can_width, can_y), 2)
        pygame.draw.line(surface, darker, (can_x, can_y + can_height),
                        (can_x + can_width, can_y + can_height), 2)

        # Label
        if properties['has_label']:
            label_height = can_height // 2
            label_y = can_y + (can_height - label_height) // 2
            label_rect = pygame.Rect(can_x + 3, label_y, can_width - 6, label_height)

            pygame.draw.rect(surface, properties['label_color'], label_rect)
            pygame.draw.rect(surface, self.darken_color(properties['label_color'], 0.6), label_rect, 1)

        # Pull-Tab
        tab_width = can_width // 3
        tab_height = can_height // 8
        tab_x = can_x + (can_width - tab_width) // 2
        tab_y = can_y - tab_height // 2

        pygame.draw.ellipse(surface, lighter, (tab_x, tab_y, tab_width, tab_height))
        pygame.draw.ellipse(surface, darker, (tab_x, tab_y, tab_width, tab_height), 1)

        # Beschädigungen
        if condition < 0.7:
            self._add_damage(surface, body_rect, 1.0 - condition)

    def _add_damage(self, surface: pygame.Surface, rect: pygame.Rect, intensity: float):
        """Fügt Beschädigungen hinzu"""
        import random

        num_scratches = int(intensity * 5)

        for _ in range(num_scratches):
            x1 = random.randint(rect.left, rect.right)
            y1 = random.randint(rect.top, rect.bottom)
            x2 = x1 + random.randint(-10, 10)
            y2 = y1 + random.randint(-10, 10)

            pygame.draw.line(surface, (80, 80, 80, 150), (x1, y1), (x2, y2), 1)

        # Dellen
        num_dents = int(intensity * 3)
        for _ in range(num_dents):
            x = random.randint(rect.left + 5, rect.right - 5)
            y = random.randint(rect.top + 5, rect.bottom - 5)
            radius = random.randint(2, 5)

            pygame.draw.circle(surface, (40, 40, 40, 100), (x, y), radius)
