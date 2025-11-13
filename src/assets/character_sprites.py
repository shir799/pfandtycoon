"""
Prozedurale Generierung von Charakter-Sprites
"""

import pygame
from typing import Tuple, Optional
from .sprite_generator import SpriteGenerator


class CharacterSpriteGenerator(SpriteGenerator):
    """Generator für Charakter-Sprites"""

    # Charakterzustände
    STATES = {
        'idle': 'Stehend',
        'walking': 'Gehend',
        'collecting': 'Sammelnd',
        'drinking': 'Trinkend',
        'tired': 'Müde',
        'happy': 'Glücklich',
        'sad': 'Traurig',
    }

    def generate(self, asset_id: str, size: Optional[Tuple[int, int]],
                **kwargs) -> pygame.Surface:
        """Generiert ein Charakter-Sprite"""
        state = kwargs.get('state', 'idle')
        skin_tone = kwargs.get('skin_tone', 0)  # 0-5
        clothing_style = kwargs.get('clothing_style', 'casual')

        if size is None:
            size = (32, 48)

        surface = self.create_surface(size, transparent=True)

        # Charakter zeichnen
        self._draw_character(surface, size, state, skin_tone, clothing_style)

        return surface

    def _draw_character(self, surface: pygame.Surface, size: Tuple[int, int],
                       state: str, skin_tone: int, clothing_style: str):
        """Zeichnet einen Charakter"""
        width, height = size

        # Hauttöne
        skin_colors = [
            (255, 220, 177),  # Hell
            (241, 194, 125),
            (224, 172, 105),
            (198, 134, 66),
            (141, 85, 36),
            (79, 44, 18),     # Dunkel
        ]
        skin_color = skin_colors[min(skin_tone, len(skin_colors) - 1)]

        # Kleidungsfarben
        clothing_colors = {
            'casual': (60, 80, 120),
            'hoodie': (40, 40, 45),
            'jacket': (80, 60, 50),
            'dirty': (70, 70, 60),
        }
        clothing_color = clothing_colors.get(clothing_style, clothing_colors['casual'])

        # Körperproportionen
        head_size = int(height * 0.25)
        body_height = int(height * 0.4)
        leg_height = int(height * 0.3)

        center_x = width // 2

        # Beine
        leg_y = height - leg_height
        leg_width = width // 5

        # Linkes Bein
        left_leg_x = center_x - leg_width - 2
        pygame.draw.rect(surface, (40, 50, 80),
                        (left_leg_x, leg_y, leg_width, leg_height))

        # Rechtes Bein (leicht versetzt bei 'walking')
        right_leg_x = center_x + 2
        if state == 'walking':
            leg_offset = 3
        else:
            leg_offset = 0
        pygame.draw.rect(surface, (40, 50, 80),
                        (right_leg_x, leg_y + leg_offset, leg_width, leg_height - leg_offset))

        # Schuhe
        shoe_color = (20, 20, 20)
        pygame.draw.rect(surface, shoe_color,
                        (left_leg_x - 2, height - 6, leg_width + 4, 6))
        pygame.draw.rect(surface, shoe_color,
                        (right_leg_x - 2, height - 6 + leg_offset, leg_width + 4, 6))

        # Körper
        body_width = width // 2
        body_x = center_x - body_width // 2
        body_y = leg_y - body_height

        body_rect = pygame.Rect(body_x, body_y, body_width, body_height)
        pygame.draw.rect(surface, clothing_color, body_rect)

        # Körper-Details (Reißverschluss/Knöpfe)
        detail_color = self.darken_color(clothing_color, 0.6)
        pygame.draw.line(surface, detail_color,
                        (center_x, body_y + 5),
                        (center_x, body_y + body_height - 5), 1)

        # Arme
        arm_width = width // 6
        arm_height = body_height // 2
        arm_y = body_y + 5

        # Linker Arm
        left_arm_x = body_x - arm_width + 2
        left_arm_rect = pygame.Rect(left_arm_x, arm_y, arm_width, arm_height)
        pygame.draw.rect(surface, clothing_color, left_arm_rect)

        # Hand
        pygame.draw.circle(surface, skin_color,
                         (left_arm_x + arm_width // 2, arm_y + arm_height + 3), 3)

        # Rechter Arm
        right_arm_x = body_x + body_width - 2
        right_arm_rect = pygame.Rect(right_arm_x, arm_y, arm_width, arm_height)
        pygame.draw.rect(surface, clothing_color, right_arm_rect)

        # Hand
        pygame.draw.circle(surface, skin_color,
                         (right_arm_x + arm_width // 2, arm_y + arm_height + 3), 3)

        # Spezielle Armpositionen
        if state == 'collecting':
            # Arm nach unten
            pygame.draw.line(surface, clothing_color,
                           (right_arm_x + arm_width // 2, arm_y + arm_height),
                           (right_arm_x + arm_width // 2 + 5, leg_y), 3)
        elif state == 'drinking':
            # Arm zum Mund
            pygame.draw.line(surface, clothing_color,
                           (right_arm_x + arm_width // 2, arm_y),
                           (center_x + 5, body_y - 5), 3)

        # Kopf
        head_y = body_y - head_size
        head_x = center_x

        # Hals
        neck_width = 6
        neck_height = 8
        pygame.draw.rect(surface, skin_color,
                        (center_x - neck_width // 2, body_y - neck_height,
                         neck_width, neck_height))

        # Kopf (Kreis)
        pygame.draw.circle(surface, skin_color, (head_x, head_y + head_size // 2), head_size // 2)

        # Haare
        hair_color = (40, 30, 20)
        hair_points = [
            (head_x - head_size // 2, head_y),
            (head_x, head_y - 5),
            (head_x + head_size // 2, head_y),
            (head_x + head_size // 2, head_y + head_size // 3),
            (head_x - head_size // 2, head_y + head_size // 3),
        ]
        pygame.draw.polygon(surface, hair_color, hair_points)

        # Gesicht
        face_y = head_y + head_size // 2

        # Augen
        eye_color = (255, 255, 255)
        pupil_color = (40, 40, 40)

        left_eye_x = head_x - 5
        right_eye_x = head_x + 5
        eye_y = face_y - 2

        # Augenform basierend auf Zustand
        if state == 'tired':
            # Halbgeschlossene Augen
            pygame.draw.line(surface, pupil_color,
                           (left_eye_x - 2, eye_y), (left_eye_x + 2, eye_y), 1)
            pygame.draw.line(surface, pupil_color,
                           (right_eye_x - 2, eye_y), (right_eye_x + 2, eye_y), 1)
        else:
            # Normale Augen
            pygame.draw.circle(surface, eye_color, (left_eye_x, eye_y), 2)
            pygame.draw.circle(surface, pupil_color, (left_eye_x, eye_y), 1)

            pygame.draw.circle(surface, eye_color, (right_eye_x, eye_y), 2)
            pygame.draw.circle(surface, pupil_color, (right_eye_x, eye_y), 1)

        # Mund
        mouth_y = face_y + 5

        if state == 'happy':
            # Lächeln
            pygame.draw.arc(surface, pupil_color,
                          (head_x - 6, mouth_y - 3, 12, 8), 0, 3.14, 1)
        elif state == 'sad':
            # Traurig
            pygame.draw.arc(surface, pupil_color,
                          (head_x - 6, mouth_y - 5, 12, 8), 3.14, 6.28, 1)
        else:
            # Neutral
            pygame.draw.line(surface, pupil_color,
                           (head_x - 4, mouth_y), (head_x + 4, mouth_y), 1)

        # Rucksack (optional)
        if clothing_style != 'dirty':
            backpack_color = self.darken_color(clothing_color, 0.8)
            backpack_width = body_width // 2
            backpack_height = body_height // 2
            backpack_x = body_x + (body_width - backpack_width) // 2
            backpack_y = body_y + 5

            # Nur Rückseite sichtbar (Streifen)
            pygame.draw.rect(surface, backpack_color,
                           (body_x, backpack_y, 2, backpack_height))
            pygame.draw.rect(surface, backpack_color,
                           (body_x + body_width - 2, backpack_y, 2, backpack_height))
