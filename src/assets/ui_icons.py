"""
Prozedurale Generierung von UI-Icons und Symbolen
"""

import pygame
from typing import Tuple, Optional
from .sprite_generator import SpriteGenerator
import math


class UIIconGenerator(SpriteGenerator):
    """Generator für UI-Icons"""

    # Icon-Typen
    ICON_TYPES = [
        'money', 'bottle', 'cannabis', 'health', 'energy', 'time',
        'warning', 'info', 'success', 'error', 'settings', 'inventory',
        'map', 'stats', 'quest', 'save', 'load', 'exit',
        'plus', 'minus', 'close', 'menu', 'arrow_up', 'arrow_down',
        'arrow_left', 'arrow_right', 'lock', 'unlock', 'star', 'heart'
    ]

    def generate(self, asset_id: str, size: Optional[Tuple[int, int]],
                **kwargs) -> pygame.Surface:
        """Generiert ein UI-Icon"""
        icon_type = kwargs.get('icon_type', 'info')
        color = kwargs.get('color', (220, 220, 220))
        background = kwargs.get('background', None)

        if size is None:
            size = (24, 24)

        surface = self.create_surface(size, transparent=True)

        # Hintergrund (optional)
        if background:
            if background == 'circle':
                pygame.draw.circle(surface, self.DARK_COLORS['bg_medium'],
                                 (size[0]//2, size[1]//2), min(size)//2)
            elif background == 'square':
                pygame.draw.rect(surface, self.DARK_COLORS['bg_medium'],
                               (0, 0, size[0], size[1]))
                pygame.draw.rect(surface, self.DARK_COLORS['bg_light'],
                               (0, 0, size[0], size[1]), 1)

        # Icon zeichnen
        method_name = f'_draw_{icon_type}'
        if hasattr(self, method_name):
            getattr(self, method_name)(surface, size, color)
        else:
            self._draw_placeholder(surface, size, color, icon_type)

        return surface

    def _draw_money(self, surface: pygame.Surface, size: Tuple[int, int],
                   color: Tuple[int, int, int]):
        """Euro-Symbol"""
        center_x, center_y = size[0] // 2, size[1] // 2
        radius = min(size) // 3

        # C-Form
        pygame.draw.arc(surface, color,
                       (center_x - radius, center_y - radius, radius * 2, radius * 2),
                       0.5, 5.8, 3)

        # Horizontale Linien
        pygame.draw.line(surface, color,
                        (center_x - radius - 2, center_y - 3),
                        (center_x + radius // 2, center_y - 3), 2)
        pygame.draw.line(surface, color,
                        (center_x - radius - 2, center_y + 3),
                        (center_x + radius // 2, center_y + 3), 2)

    def _draw_bottle(self, surface: pygame.Surface, size: Tuple[int, int],
                    color: Tuple[int, int, int]):
        """Flaschen-Icon"""
        center_x = size[0] // 2
        width = size[0] // 3
        height = int(size[1] * 0.7)

        # Flaschenkörper
        body_rect = pygame.Rect(center_x - width // 2, size[1] - height,
                               width, height)
        pygame.draw.rect(surface, color, body_rect, 2)

        # Hals
        neck_width = width // 2
        neck_height = size[1] // 5
        neck_rect = pygame.Rect(center_x - neck_width // 2,
                               size[1] - height - neck_height,
                               neck_width, neck_height)
        pygame.draw.rect(surface, color, neck_rect, 2)

    def _draw_cannabis(self, surface: pygame.Surface, size: Tuple[int, int],
                      color: Tuple[int, int, int]):
        """Cannabis-Blatt Icon"""
        center_x, center_y = size[0] // 2, size[1] // 2

        # Vereinfachtes Blatt (7-zackiger Stern)
        points = []
        num_points = 7

        for i in range(num_points * 2):
            angle = (i / (num_points * 2)) * math.pi * 2 - math.pi / 2
            if i % 2 == 0:
                radius = min(size) // 2 - 2
            else:
                radius = min(size) // 4

            x = center_x + int(math.cos(angle) * radius)
            y = center_y + int(math.sin(angle) * radius)
            points.append((x, y))

        pygame.draw.polygon(surface, color, points, 2)

        # Stiel
        pygame.draw.line(surface, color,
                        (center_x, center_y + min(size) // 4),
                        (center_x, size[1] - 2), 2)

    def _draw_health(self, surface: pygame.Surface, size: Tuple[int, int],
                    color: Tuple[int, int, int]):
        """Herz/Gesundheit"""
        center_x, center_y = size[0] // 2, size[1] // 2
        scale = min(size) // 2

        # Herz-Form
        points = []
        for angle in range(0, 360, 10):
            t = math.radians(angle)
            # Herz-Parametrische Gleichung
            x = 16 * math.sin(t) ** 3
            y = -(13 * math.cos(t) - 5 * math.cos(2*t) - 2 * math.cos(3*t) - math.cos(4*t))

            px = center_x + int(x * scale / 16)
            py = center_y + int(y * scale / 16)
            points.append((px, py))

        if len(points) >= 3:
            pygame.draw.polygon(surface, color, points, 2)

    def _draw_energy(self, surface: pygame.Surface, size: Tuple[int, int],
                    color: Tuple[int, int, int]):
        """Blitz-Symbol für Energie"""
        center_x, center_y = size[0] // 2, size[1] // 2

        # Blitz-Form
        points = [
            (center_x + 3, 2),
            (center_x - 2, center_y),
            (center_x + 2, center_y),
            (center_x - 3, size[1] - 2),
            (center_x + 1, center_y + 2),
            (center_x - 1, center_y + 2),
        ]

        pygame.draw.polygon(surface, color, points, 2)

    def _draw_time(self, surface: pygame.Surface, size: Tuple[int, int],
                  color: Tuple[int, int, int]):
        """Uhr-Symbol"""
        center_x, center_y = size[0] // 2, size[1] // 2
        radius = min(size) // 2 - 2

        # Kreis
        pygame.draw.circle(surface, color, (center_x, center_y), radius, 2)

        # Zeiger
        pygame.draw.line(surface, color,
                        (center_x, center_y),
                        (center_x, center_y - radius + 5), 2)  # Stundenzeiger
        pygame.draw.line(surface, color,
                        (center_x, center_y),
                        (center_x + radius - 5, center_y), 2)  # Minutenzeiger

    def _draw_warning(self, surface: pygame.Surface, size: Tuple[int, int],
                     color: Tuple[int, int, int]):
        """Warndreieck"""
        center_x, center_y = size[0] // 2, size[1] // 2

        # Dreieck
        points = [
            (center_x, 3),
            (3, size[1] - 3),
            (size[0] - 3, size[1] - 3),
        ]
        pygame.draw.polygon(surface, color, points, 2)

        # Ausrufezeichen
        pygame.draw.line(surface, color,
                        (center_x, center_y - 5),
                        (center_x, center_y + 2), 2)
        pygame.draw.circle(surface, color, (center_x, center_y + 5), 1)

    def _draw_info(self, surface: pygame.Surface, size: Tuple[int, int],
                  color: Tuple[int, int, int]):
        """Info-Symbol"""
        center_x, center_y = size[0] // 2, size[1] // 2
        radius = min(size) // 2 - 2

        # Kreis
        pygame.draw.circle(surface, color, (center_x, center_y), radius, 2)

        # i
        pygame.draw.circle(surface, color, (center_x, center_y - 5), 1)
        pygame.draw.line(surface, color,
                        (center_x, center_y - 1),
                        (center_x, center_y + 6), 2)

    def _draw_success(self, surface: pygame.Surface, size: Tuple[int, int],
                     color: Tuple[int, int, int]):
        """Häkchen"""
        center_x, center_y = size[0] // 2, size[1] // 2

        # Häkchen
        points = [
            (center_x - 5, center_y),
            (center_x - 2, center_y + 5),
            (center_x + 6, center_y - 5),
        ]

        for i in range(len(points) - 1):
            pygame.draw.line(surface, color, points[i], points[i + 1], 3)

    def _draw_error(self, surface: pygame.Surface, size: Tuple[int, int],
                   color: Tuple[int, int, int]):
        """X-Symbol"""
        margin = 4

        # X
        pygame.draw.line(surface, color,
                        (margin, margin),
                        (size[0] - margin, size[1] - margin), 3)
        pygame.draw.line(surface, color,
                        (size[0] - margin, margin),
                        (margin, size[1] - margin), 3)

    def _draw_settings(self, surface: pygame.Surface, size: Tuple[int, int],
                      color: Tuple[int, int, int]):
        """Zahnrad"""
        center_x, center_y = size[0] // 2, size[1] // 2
        outer_radius = min(size) // 2 - 2
        inner_radius = outer_radius // 2

        # Zahnrad-Zähne
        num_teeth = 6
        for i in range(num_teeth):
            angle1 = (i / num_teeth) * math.pi * 2
            angle2 = ((i + 0.3) / num_teeth) * math.pi * 2
            angle3 = ((i + 0.7) / num_teeth) * math.pi * 2

            points = [
                (center_x + int(math.cos(angle1) * inner_radius),
                 center_y + int(math.sin(angle1) * inner_radius)),
                (center_x + int(math.cos(angle1) * outer_radius),
                 center_y + int(math.sin(angle1) * outer_radius)),
                (center_x + int(math.cos(angle2) * outer_radius),
                 center_y + int(math.sin(angle2) * outer_radius)),
                (center_x + int(math.cos(angle3) * outer_radius),
                 center_y + int(math.sin(angle3) * outer_radius)),
                (center_x + int(math.cos(angle3) * inner_radius),
                 center_y + int(math.sin(angle3) * inner_radius)),
            ]

            pygame.draw.polygon(surface, color, points, 1)

        # Innerer Kreis
        pygame.draw.circle(surface, color, (center_x, center_y), inner_radius // 2, 2)

    def _draw_inventory(self, surface: pygame.Surface, size: Tuple[int, int],
                       color: Tuple[int, int, int]):
        """Rucksack/Inventar"""
        center_x = size[0] // 2
        width = int(size[0] * 0.6)
        height = int(size[1] * 0.6)

        # Rucksack-Körper
        body_rect = pygame.Rect(center_x - width // 2, size[1] - height,
                               width, height)
        pygame.draw.rect(surface, color, body_rect, 2)

        # Riemen
        pygame.draw.arc(surface, color,
                       (center_x - width // 4, 3, width // 2, height // 3),
                       0, math.pi, 2)

    def _draw_map(self, surface: pygame.Surface, size: Tuple[int, int],
                 color: Tuple[int, int, int]):
        """Karten-Symbol"""
        margin = 3

        # Gefaltete Karte
        fold_width = size[0] // 3

        points1 = [
            (margin, margin),
            (margin, size[1] - margin),
            (margin + fold_width, size[1] - margin - 3),
            (margin + fold_width, margin + 3),
        ]

        points2 = [
            (margin + fold_width, margin + 3),
            (margin + fold_width, size[1] - margin - 3),
            (margin + fold_width * 2, size[1] - margin),
            (margin + fold_width * 2, margin),
        ]

        pygame.draw.polygon(surface, color, points1, 2)
        pygame.draw.polygon(surface, color, points2, 2)

    def _draw_close(self, surface: pygame.Surface, size: Tuple[int, int],
                   color: Tuple[int, int, int]):
        """Schließen (X)"""
        self._draw_error(surface, size, color)

    def _draw_menu(self, surface: pygame.Surface, size: Tuple[int, int],
                  color: Tuple[int, int, int]):
        """Hamburger-Menü"""
        height = size[1] // 4
        y_positions = [height, size[1] // 2, size[1] - height]

        for y in y_positions:
            pygame.draw.line(surface, color, (3, y), (size[0] - 3, y), 2)

    def _draw_plus(self, surface: pygame.Surface, size: Tuple[int, int],
                  color: Tuple[int, int, int]):
        """Plus-Symbol"""
        center_x, center_y = size[0] // 2, size[1] // 2
        length = min(size) // 2 - 2

        pygame.draw.line(surface, color,
                        (center_x - length, center_y),
                        (center_x + length, center_y), 3)
        pygame.draw.line(surface, color,
                        (center_x, center_y - length),
                        (center_x, center_y + length), 3)

    def _draw_minus(self, surface: pygame.Surface, size: Tuple[int, int],
                   color: Tuple[int, int, int]):
        """Minus-Symbol"""
        center_y = size[1] // 2
        length = min(size) // 2 - 2

        pygame.draw.line(surface, color,
                        (size[0] // 2 - length, center_y),
                        (size[0] // 2 + length, center_y), 3)

    def _draw_arrow_up(self, surface: pygame.Surface, size: Tuple[int, int],
                      color: Tuple[int, int, int]):
        """Pfeil nach oben"""
        center_x = size[0] // 2

        points = [
            (center_x, 3),
            (center_x - 5, 8),
            (center_x + 5, 8),
        ]
        pygame.draw.polygon(surface, color, points)
        pygame.draw.line(surface, color, (center_x, 8), (center_x, size[1] - 3), 2)

    def _draw_placeholder(self, surface: pygame.Surface, size: Tuple[int, int],
                         color: Tuple[int, int, int], icon_type: str):
        """Platzhalter für unbekannte Icons"""
        pygame.draw.rect(surface, color, (2, 2, size[0] - 4, size[1] - 4), 2)
        pygame.draw.circle(surface, color, (size[0] // 2, size[1] // 2), 2)
