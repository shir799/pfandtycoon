"""
Prozedurale Generierung von Cannabis-Pflanzen-Sprites
"""

import pygame
from typing import Tuple, Optional
from .sprite_generator import SpriteGenerator
import math


class CannabisSpriteGenerator(SpriteGenerator):
    """Generator für Cannabis-Pflanzen-Sprites"""

    # Wachstumsstadien
    GROWTH_STAGES = {
        'seed': {'height': 0.1, 'color_intensity': 0.3},
        'seedling': {'height': 0.25, 'color_intensity': 0.5},
        'vegetative': {'height': 0.5, 'color_intensity': 0.7},
        'flowering': {'height': 0.8, 'color_intensity': 0.9},
        'mature': {'height': 1.0, 'color_intensity': 1.0},
    }

    def generate(self, asset_id: str, size: Optional[Tuple[int, int]],
                **kwargs) -> pygame.Surface:
        """Generiert ein Cannabis-Pflanzen-Sprite"""
        stage = kwargs.get('stage', 'vegetative')
        health = kwargs.get('health', 1.0)  # 0.0 - 1.0
        strain_color = kwargs.get('strain_color', 'green')  # 'green', 'purple', 'yellow'

        if size is None:
            size = (48, 64)

        surface = self.create_surface(size, transparent=True)

        # Pflanze zeichnen
        self._draw_plant(surface, size, stage, health, strain_color)

        return surface

    def _draw_plant(self, surface: pygame.Surface, size: Tuple[int, int],
                   stage: str, health: float, strain_color: str):
        """Zeichnet eine Cannabis-Pflanze"""
        width, height = size

        stage_props = self.GROWTH_STAGES.get(stage, self.GROWTH_STAGES['vegetative'])

        # Basis-Farben je nach Strain
        if strain_color == 'purple':
            base_color = (80, 60, 100)
            bud_color = (120, 80, 140)
        elif strain_color == 'yellow':
            base_color = (100, 120, 60)
            bud_color = (140, 160, 80)
        else:  # green
            base_color = (60, 120, 60)
            bud_color = (80, 160, 80)

        # Gesundheitsanpassung
        if health < 0.5:
            base_color = self.interpolate_color(base_color, (100, 80, 40), 1.0 - health * 2)
            bud_color = self.interpolate_color(bud_color, (120, 100, 60), 1.0 - health * 2)

        center_x = width // 2
        base_y = int(height * 0.9)

        if stage == 'seed':
            self._draw_seed(surface, center_x, base_y, base_color)
        elif stage == 'seedling':
            self._draw_seedling(surface, center_x, base_y, size, base_color)
        elif stage == 'vegetative':
            self._draw_vegetative(surface, center_x, base_y, size, base_color, health)
        elif stage == 'flowering':
            self._draw_flowering(surface, center_x, base_y, size, base_color, bud_color, health)
        elif stage == 'mature':
            self._draw_mature(surface, center_x, base_y, size, base_color, bud_color, health)

    def _draw_seed(self, surface: pygame.Surface, x: int, y: int, color: Tuple[int, int, int]):
        """Zeichnet einen Samen"""
        seed_color = (100, 80, 60)
        pygame.draw.ellipse(surface, seed_color, (x - 3, y - 4, 6, 8))
        pygame.draw.ellipse(surface, self.darken_color(seed_color, 0.7), (x - 3, y - 4, 6, 8), 1)

    def _draw_seedling(self, surface: pygame.Surface, x: int, y: int,
                      size: Tuple[int, int], color: Tuple[int, int, int]):
        """Zeichnet einen Sämling"""
        # Stängel
        stem_height = int(size[1] * 0.3)
        stem_color = self.darken_color(color, 0.6)
        pygame.draw.line(surface, stem_color, (x, y), (x, y - stem_height), 2)

        # Erste Blättchen
        leaf_size = 5
        leaf_y = y - stem_height

        # Linkes Blatt
        pygame.draw.ellipse(surface, color, (x - leaf_size - 2, leaf_y - 2, leaf_size, 4))

        # Rechtes Blatt
        pygame.draw.ellipse(surface, color, (x + 2, leaf_y - 2, leaf_size, 4))

    def _draw_vegetative(self, surface: pygame.Surface, x: int, y: int,
                        size: Tuple[int, int], color: Tuple[int, int, int], health: float):
        """Zeichnet eine vegetative Pflanze"""
        # Hauptstängel
        stem_height = int(size[1] * 0.6 * health)
        stem_color = self.darken_color(color, 0.5)
        stem_width = 3

        pygame.draw.line(surface, stem_color, (x, y), (x, y - stem_height), stem_width)

        # Blätter an verschiedenen Höhen
        num_leaf_pairs = 3
        for i in range(num_leaf_pairs):
            leaf_y = y - int((i + 1) * stem_height / (num_leaf_pairs + 1))
            leaf_size = (10, 8)

            # Linkes Blatt
            self._draw_cannabis_leaf(surface, x - 5, leaf_y, leaf_size, color, -30)

            # Rechtes Blatt
            self._draw_cannabis_leaf(surface, x + 5, leaf_y, leaf_size, color, 30)

    def _draw_flowering(self, surface: pygame.Surface, x: int, y: int,
                       size: Tuple[int, int], base_color: Tuple[int, int, int],
                       bud_color: Tuple[int, int, int], health: float):
        """Zeichnet eine blühende Pflanze"""
        # Hauptstängel
        stem_height = int(size[1] * 0.7 * health)
        stem_color = self.darken_color(base_color, 0.5)
        stem_width = 4

        pygame.draw.line(surface, stem_color, (x, y), (x, y - stem_height), stem_width)

        # Seitenzweige mit Blüten
        num_branches = 4
        for i in range(num_branches):
            branch_y = y - int((i + 1) * stem_height / (num_branches + 1))
            branch_length = 12

            # Linker Zweig
            left_end_x = x - branch_length
            pygame.draw.line(surface, stem_color, (x, branch_y), (left_end_x, branch_y - 3), 2)

            # Kleine Blüte
            self._draw_small_bud(surface, left_end_x, branch_y - 3, bud_color)

            # Blatt
            self._draw_cannabis_leaf(surface, left_end_x - 3, branch_y - 3, (8, 6), base_color, -20)

            # Rechter Zweig
            right_end_x = x + branch_length
            pygame.draw.line(surface, stem_color, (x, branch_y), (right_end_x, branch_y - 3), 2)

            # Kleine Blüte
            self._draw_small_bud(surface, right_end_x, branch_y - 3, bud_color)

            # Blatt
            self._draw_cannabis_leaf(surface, right_end_x + 3, branch_y - 3, (8, 6), base_color, 20)

        # Hauptblüte oben
        self._draw_main_bud(surface, x, y - stem_height, bud_color, small=True)

    def _draw_mature(self, surface: pygame.Surface, x: int, y: int,
                    size: Tuple[int, int], base_color: Tuple[int, int, int],
                    bud_color: Tuple[int, int, int], health: float):
        """Zeichnet eine reife Pflanze"""
        # Hauptstängel
        stem_height = int(size[1] * 0.75 * health)
        stem_color = self.darken_color(base_color, 0.5)
        stem_width = 5

        pygame.draw.line(surface, stem_color, (x, y), (x, y - stem_height), stem_width)

        # Seitenzweige mit großen Blüten
        num_branches = 5
        for i in range(num_branches):
            branch_y = y - int((i + 1) * stem_height / (num_branches + 1))
            branch_length = 15

            # Linker Zweig
            left_end_x = x - branch_length
            pygame.draw.line(surface, stem_color, (x, branch_y), (left_end_x, branch_y - 5), 3)

            # Große Blüte
            self._draw_main_bud(surface, left_end_x, branch_y - 5, bud_color, small=True)

            # Blatt
            self._draw_cannabis_leaf(surface, left_end_x - 5, branch_y - 5, (10, 8), base_color, -15)

            # Rechter Zweig
            right_end_x = x + branch_length
            pygame.draw.line(surface, stem_color, (x, branch_y), (right_end_x, branch_y - 5), 3)

            # Große Blüte
            self._draw_main_bud(surface, right_end_x, branch_y - 5, bud_color, small=True)

            # Blatt
            self._draw_cannabis_leaf(surface, right_end_x + 5, branch_y - 5, (10, 8), base_color, 15)

        # Hauptblüte (sehr groß)
        self._draw_main_bud(surface, x, y - stem_height, bud_color, small=False)

        # Trichome-Effekt (weiße Punkte)
        import random
        for _ in range(20):
            offset_x = random.randint(-15, 15)
            offset_y = random.randint(-stem_height, -stem_height + 30)
            if random.random() > 0.5:
                pygame.draw.circle(surface, (255, 255, 255, 180),
                                 (x + offset_x, y + offset_y), 1)

    def _draw_cannabis_leaf(self, surface: pygame.Surface, x: int, y: int,
                           size: Tuple[int, int], color: Tuple[int, int, int], angle: int):
        """Zeichnet ein Cannabis-Blatt"""
        leaf_width, leaf_height = size

        # Vereinfachtes Cannabis-Blatt (gezackte Ellipse)
        points = []
        num_points = 7  # Ungerade Anzahl für charakteristische Form

        for i in range(num_points):
            angle_rad = (i / num_points) * math.pi * 2
            radius = leaf_width if i % 2 == 0 else leaf_width * 0.7

            point_x = x + int(math.cos(angle_rad) * radius)
            point_y = y + int(math.sin(angle_rad) * leaf_height * 0.5)

            points.append((point_x, point_y))

        if len(points) >= 3:
            pygame.draw.polygon(surface, color, points)
            pygame.draw.polygon(surface, self.darken_color(color, 0.7), points, 1)

    def _draw_small_bud(self, surface: pygame.Surface, x: int, y: int,
                       color: Tuple[int, int, int]):
        """Zeichnet eine kleine Blüte"""
        # Kleine buschige Struktur
        bud_size = 4

        # Zentrale Knospe
        pygame.draw.circle(surface, color, (x, y), bud_size)

        # Kleinere Knospen drum herum
        for angle in [0, 90, 180, 270]:
            angle_rad = math.radians(angle)
            offset_x = int(math.cos(angle_rad) * 3)
            offset_y = int(math.sin(angle_rad) * 3)

            pygame.draw.circle(surface, color, (x + offset_x, y + offset_y), 2)

        # Haare (pistils)
        hair_color = (200, 120, 60)
        for _ in range(3):
            import random
            offset_x = random.randint(-3, 3)
            offset_y = random.randint(-3, 3)
            pygame.draw.line(surface, hair_color,
                           (x, y),
                           (x + offset_x, y + offset_y), 1)

    def _draw_main_bud(self, surface: pygame.Surface, x: int, y: int,
                      color: Tuple[int, int, int], small: bool = False):
        """Zeichnet eine Hauptblüte"""
        size_multiplier = 0.7 if small else 1.0
        bud_size = int(8 * size_multiplier)

        # Zentrale große Knospe
        pygame.draw.circle(surface, color, (x, y), bud_size)

        # Mehrere Schichten für buschige Optik
        for layer in range(3):
            layer_size = bud_size - layer * 2
            layer_color = self.lighten_color(color, 1.0 + layer * 0.1)

            for angle in range(0, 360, 45):
                angle_rad = math.radians(angle)
                offset_x = int(math.cos(angle_rad) * (layer_size - 2))
                offset_y = int(math.sin(angle_rad) * (layer_size - 2))

                pygame.draw.circle(surface, layer_color,
                                 (x + offset_x, y + offset_y), max(2, layer_size // 2))

        # Haare (pistils)
        hair_color = (200, 120, 60)
        import random
        for _ in range(int(8 * size_multiplier)):
            angle = random.uniform(0, 2 * math.pi)
            length = random.randint(5, int(12 * size_multiplier))

            end_x = x + int(math.cos(angle) * length)
            end_y = y + int(math.sin(angle) * length)

            pygame.draw.line(surface, hair_color, (x, y), (end_x, end_y), 1)
