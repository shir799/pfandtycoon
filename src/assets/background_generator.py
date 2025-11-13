"""
Prozedurale Generierung von Hintergründen und Locations
"""

import pygame
from typing import Tuple, Optional
from .sprite_generator import SpriteGenerator
import random


class BackgroundGenerator(SpriteGenerator):
    """Generator für Hintergründe und Locations"""

    # Location-Typen
    LOCATION_TYPES = {
        'street': 'Straße',
        'park': 'Park',
        'supermarket': 'Supermarkt',
        'trainstation': 'Bahnhof',
        'apartment': 'Wohnung',
        'growroom': 'Anbauroom',
        'dealer_spot': 'Dealer-Treffpunkt',
        'police_station': 'Polizeiwache',
    }

    # Tageszeiten
    TIME_OF_DAY = {
        'dawn': {'sky': (100, 120, 150), 'ambient': 0.5},
        'day': {'sky': (120, 140, 180), 'ambient': 1.0},
        'dusk': {'sky': (140, 100, 80), 'ambient': 0.6},
        'night': {'sky': (20, 25, 40), 'ambient': 0.3},
    }

    def generate(self, asset_id: str, size: Optional[Tuple[int, int]],
                **kwargs) -> pygame.Surface:
        """Generiert einen Hintergrund"""
        location_type = kwargs.get('location_type', 'street')
        time_of_day = kwargs.get('time_of_day', 'day')
        weather = kwargs.get('weather', 'clear')

        if size is None:
            size = (800, 600)

        surface = self.create_surface(size, transparent=False)

        # Hintergrund basierend auf Location
        method_name = f'_draw_{location_type}'
        if hasattr(self, method_name):
            getattr(self, method_name)(surface, size, time_of_day)
        else:
            self._draw_generic(surface, size, time_of_day)

        return surface

    def _draw_street(self, surface: pygame.Surface, size: Tuple[int, int],
                    time_of_day: str):
        """Zeichnet eine Straßenszene"""
        time_props = self.TIME_OF_DAY.get(time_of_day, self.TIME_OF_DAY['day'])

        # Himmel
        sky_color = time_props['sky']
        horizon_color = self.lighten_color(sky_color, 1.2)

        # Gradient-Himmel
        self.draw_gradient_rect(surface, sky_color, horizon_color,
                               pygame.Rect(0, 0, size[0], size[1] // 2),
                               vertical=True)

        # Boden (Asphalt)
        ground_color = self.darken_color((60, 60, 70), time_props['ambient'])
        surface.fill(ground_color, (0, size[1] // 2, size[0], size[1] // 2))

        # Straßenmarkierungen
        line_color = self.darken_color((200, 200, 200), time_props['ambient'])
        num_lines = 5
        line_width = 40
        line_spacing = size[0] // num_lines

        for i in range(num_lines):
            x = i * line_spacing + line_spacing // 2
            pygame.draw.rect(surface, line_color,
                           (x - line_width // 2, size[1] // 2 + 50,
                            line_width, 10))

        # Gehweg
        sidewalk_color = self.darken_color((100, 100, 110), time_props['ambient'])
        sidewalk_height = size[1] // 4

        pygame.draw.rect(surface, sidewalk_color,
                        (0, size[1] - sidewalk_height, size[0], sidewalk_height))

        # Gebäude-Silhouetten
        self._draw_city_buildings(surface, size, time_props['ambient'])

        # Straßenlaternen
        if time_of_day in ['dusk', 'night']:
            self._draw_streetlights(surface, size)

    def _draw_park(self, surface: pygame.Surface, size: Tuple[int, int],
                  time_of_day: str):
        """Zeichnet einen Park"""
        time_props = self.TIME_OF_DAY.get(time_of_day, self.TIME_OF_DAY['day'])

        # Himmel
        sky_color = time_props['sky']
        horizon_color = self.lighten_color(sky_color, 1.2)

        self.draw_gradient_rect(surface, sky_color, horizon_color,
                               pygame.Rect(0, 0, size[0], size[1] // 2),
                               vertical=True)

        # Gras (mehrere Grüntöne)
        grass_base = self.darken_color((60, 120, 60), time_props['ambient'])
        grass_light = self.lighten_color(grass_base, 1.2)

        self.draw_gradient_rect(surface, grass_light, grass_base,
                               pygame.Rect(0, size[1] // 2, size[0], size[1] // 2),
                               vertical=True)

        # Bäume
        num_trees = 5
        for i in range(num_trees):
            x = (i + 1) * (size[0] // (num_trees + 1))
            y = size[1] // 2 + random.randint(-20, 20)
            self._draw_tree(surface, x, y, time_props['ambient'])

        # Weg
        path_color = self.darken_color((140, 120, 100), time_props['ambient'])
        path_points = [
            (0, size[1] // 2 + 100),
            (size[0] // 3, size[1] // 2 + 80),
            (size[0] * 2 // 3, size[1] // 2 + 120),
            (size[0], size[1] // 2 + 100),
        ]

        # Weg-Breite
        path_width = 60

        for i in range(len(path_points) - 1):
            pygame.draw.line(surface, path_color,
                           path_points[i], path_points[i + 1], path_width)

        # Bank
        self._draw_bench(surface, size[0] // 2, size[1] - 150, time_props['ambient'])

    def _draw_supermarket(self, surface: pygame.Surface, size: Tuple[int, int],
                         time_of_day: str):
        """Zeichnet Supermarkt-Innenraum"""
        # Boden (Fliesen)
        tile_color1 = (200, 200, 210)
        tile_color2 = (180, 180, 190)
        tile_size = 40

        for y in range(0, size[1], tile_size):
            for x in range(0, size[0], tile_size):
                color = tile_color1 if (x // tile_size + y // tile_size) % 2 == 0 else tile_color2
                pygame.draw.rect(surface, color, (x, y, tile_size, tile_size))
                pygame.draw.rect(surface, (160, 160, 170), (x, y, tile_size, tile_size), 1)

        # Regale
        num_shelves = 4
        shelf_width = 100
        shelf_height = size[1] // 2

        for i in range(num_shelves):
            x = (i + 1) * (size[0] // (num_shelves + 1)) - shelf_width // 2
            y = size[1] // 4

            self._draw_shelf(surface, x, y, shelf_width, shelf_height)

        # Deckenbeleuchtung
        light_spacing = size[0] // 5
        for i in range(5):
            x = (i + 1) * light_spacing - light_spacing // 2
            pygame.draw.rect(surface, (240, 240, 200), (x - 30, 10, 60, 20))

    def _draw_trainstation(self, surface: pygame.Surface, size: Tuple[int, int],
                          time_of_day: str):
        """Zeichnet einen Bahnhof"""
        time_props = self.TIME_OF_DAY.get(time_of_day, self.TIME_OF_DAY['day'])

        # Bahnsteig (Betonboden)
        platform_color = self.darken_color((120, 120, 130), time_props['ambient'])
        surface.fill(platform_color)

        # Gelbe Sicherheitslinie
        safety_line_color = (220, 200, 60)
        pygame.draw.rect(surface, safety_line_color,
                        (50, size[1] * 2 // 3, size[0] - 100, 10))

        # Gleise
        rail_color = self.darken_color((80, 80, 90), time_props['ambient'])
        rail_y = size[1] * 2 // 3 + 50

        # Schwellen
        for i in range(0, size[0], 30):
            pygame.draw.rect(surface, self.darken_color((100, 80, 60), time_props['ambient']),
                           (i, rail_y, 20, 8))

        # Schienen
        pygame.draw.rect(surface, rail_color, (0, rail_y + 2, size[0], 4))
        pygame.draw.rect(surface, rail_color, (0, rail_y + 20, size[0], 4))

        # Überdachung
        roof_color = self.darken_color((60, 80, 100), time_props['ambient'])
        pygame.draw.rect(surface, roof_color, (0, 0, size[0], 60))

        # Stützpfeiler
        pillar_spacing = size[0] // 6
        for i in range(7):
            x = i * pillar_spacing
            pygame.draw.rect(surface, self.darken_color((80, 80, 90), time_props['ambient']),
                           (x - 10, 60, 20, size[1] // 3))

    def _draw_apartment(self, surface: pygame.Surface, size: Tuple[int, int],
                       time_of_day: str):
        """Zeichnet eine Wohnung (Innenraum)"""
        # Tapete/Wand
        wall_color = (120, 110, 100)
        surface.fill(wall_color)

        # Holzboden
        floor_color = (100, 80, 60)
        floor_height = size[1] // 3

        pygame.draw.rect(surface, floor_color,
                        (0, size[1] - floor_height, size[0], floor_height))

        # Holzmaserung (Dielen)
        plank_height = 40
        for y in range(size[1] - floor_height, size[1], plank_height):
            pygame.draw.line(surface, self.darken_color(floor_color, 0.9),
                           (0, y), (size[0], y), 2)

        # Fenster
        window_width = 150
        window_height = 200
        window_x = size[0] - window_width - 50
        window_y = 50

        # Fensterrahmen
        pygame.draw.rect(surface, (60, 50, 40),
                        (window_x, window_y, window_width, window_height))

        # Glasscheiben
        pane_color = (140, 180, 220, 150)
        pane_width = window_width // 2 - 5
        pane_height = window_height // 2 - 5

        for row in range(2):
            for col in range(2):
                x = window_x + 5 + col * (pane_width + 5)
                y = window_y + 5 + row * (pane_height + 5)
                pygame.draw.rect(surface, pane_color, (x, y, pane_width, pane_height))

        # Möbel (Tisch)
        table_color = (80, 70, 60)
        pygame.draw.rect(surface, table_color,
                        (100, size[1] - floor_height - 80, 120, 80))

    def _draw_growroom(self, surface: pygame.Surface, size: Tuple[int, int],
                      time_of_day: str):
        """Zeichnet einen Anbauroom"""
        # Dunkler Raum
        surface.fill((25, 25, 30))

        # Wände mit Reflexionsfolie
        foil_color = (180, 180, 200)
        pygame.draw.rect(surface, foil_color, (0, 0, size[0], 20))  # Oben
        pygame.draw.rect(surface, foil_color, (0, 0, 20, size[1]))  # Links
        pygame.draw.rect(surface, foil_color, (size[0] - 20, 0, 20, size[1]))  # Rechts

        # Grow-Lampen
        lamp_spacing = size[0] // 4
        for i in range(4):
            x = (i + 1) * lamp_spacing - lamp_spacing // 2

            # Lampenkörper
            pygame.draw.rect(surface, (40, 40, 45), (x - 30, 20, 60, 15))

            # Lichteffekt
            light_gradient_height = 150
            for y in range(light_gradient_height):
                alpha = int(100 * (1 - y / light_gradient_height))
                color = (255, 200, 255, alpha)  # Lila Grow-Light

                pygame.draw.line(surface, (*color[:3],),
                               (x - 40, 35 + y),
                               (x + 40, 35 + y))

        # Boden (Plane)
        pygame.draw.rect(surface, (40, 40, 45),
                        (0, size[1] - 50, size[0], 50))

        # Gitter-Muster
        grid_spacing = 30
        for i in range(0, size[0], grid_spacing):
            pygame.draw.line(surface, (50, 50, 55),
                           (i, size[1] - 50), (i, size[1]), 1)

    def _draw_generic(self, surface: pygame.Surface, size: Tuple[int, int],
                     time_of_day: str):
        """Generischer Hintergrund"""
        time_props = self.TIME_OF_DAY.get(time_of_day, self.TIME_OF_DAY['day'])

        # Einfacher Gradient
        top_color = time_props['sky']
        bottom_color = self.darken_color(top_color, 0.6)

        self.draw_gradient_rect(surface, top_color, bottom_color,
                               pygame.Rect(0, 0, size[0], size[1]),
                               vertical=True)

    def _draw_city_buildings(self, surface: pygame.Surface, size: Tuple[int, int],
                            ambient: float):
        """Zeichnet Gebäude-Silhouetten"""
        num_buildings = 6
        building_base_y = size[1] // 2

        for i in range(num_buildings):
            x = i * (size[0] // num_buildings)
            width = random.randint(60, 120)
            height = random.randint(80, 200)

            building_color = self.darken_color((50, 50, 60), ambient)

            pygame.draw.rect(surface, building_color,
                           (x, building_base_y - height, width, height))

            # Fenster
            window_color = self.darken_color((200, 200, 100), ambient)
            window_rows = height // 20
            window_cols = width // 15

            for row in range(window_rows):
                for col in range(window_cols):
                    if random.random() > 0.3:  # Nicht alle Fenster leuchten
                        wx = x + 5 + col * 15
                        wy = building_base_y - height + 5 + row * 20

                        pygame.draw.rect(surface, window_color, (wx, wy, 8, 12))

    def _draw_tree(self, surface: pygame.Surface, x: int, y: int, ambient: float):
        """Zeichnet einen Baum"""
        # Stamm
        trunk_color = self.darken_color((80, 60, 40), ambient)
        trunk_width = 15
        trunk_height = 60

        pygame.draw.rect(surface, trunk_color,
                        (x - trunk_width // 2, y, trunk_width, trunk_height))

        # Krone (Kreis)
        crown_color = self.darken_color((40, 100, 40), ambient)
        crown_radius = 40

        pygame.draw.circle(surface, crown_color, (x, y), crown_radius)

        # Detail-Kreise für buschigere Optik
        for offset_x, offset_y in [(-20, -10), (20, -10), (0, 15)]:
            pygame.draw.circle(surface, self.lighten_color(crown_color, 1.1),
                             (x + offset_x, y + offset_y), crown_radius // 2)

    def _draw_bench(self, surface: pygame.Surface, x: int, y: int, ambient: float):
        """Zeichnet eine Parkbank"""
        bench_color = self.darken_color((100, 80, 60), ambient)

        # Sitzfläche
        pygame.draw.rect(surface, bench_color, (x - 40, y, 80, 10))

        # Rückenlehne
        pygame.draw.rect(surface, bench_color, (x - 40, y - 30, 80, 10))

        # Beine
        pygame.draw.rect(surface, bench_color, (x - 35, y, 5, 20))
        pygame.draw.rect(surface, bench_color, (x + 30, y, 5, 20))

    def _draw_shelf(self, surface: pygame.Surface, x: int, y: int,
                   width: int, height: int):
        """Zeichnet ein Regal"""
        shelf_color = (120, 100, 80)

        # Regal-Rahmen
        pygame.draw.rect(surface, shelf_color, (x, y, width, height), 3)

        # Regalbretter
        num_shelves = 4
        for i in range(1, num_shelves):
            shelf_y = y + (i * height // num_shelves)
            pygame.draw.line(surface, shelf_color,
                           (x, shelf_y), (x + width, shelf_y), 3)

        # Produkte (vereinfacht)
        for i in range(num_shelves):
            shelf_y = y + (i * height // num_shelves) + 5

            for j in range(3):
                product_x = x + 10 + j * 30
                product_color = random.choice([
                    (200, 60, 60), (60, 200, 60), (60, 60, 200),
                    (200, 200, 60), (200, 60, 200)
                ])

                pygame.draw.rect(surface, product_color,
                               (product_x, shelf_y, 20, 25))

    def _draw_streetlights(self, surface: pygame.Surface, size: Tuple[int, int]):
        """Zeichnet Straßenlaternen"""
        num_lights = 4
        light_spacing = size[0] // num_lights

        for i in range(num_lights):
            x = (i + 1) * light_spacing - light_spacing // 2
            y = size[1] - size[1] // 4

            # Pfosten
            pygame.draw.line(surface, (60, 60, 70), (x, y), (x, y - 100), 4)

            # Lampe
            pygame.draw.circle(surface, (200, 200, 100), (x, y - 100), 8)

            # Lichtschein
            for radius in range(50, 120, 10):
                alpha = int(30 * (1 - (radius - 50) / 70))
                pygame.draw.circle(surface, (255, 255, 200, alpha),
                                 (x, y - 100), radius, 1)
