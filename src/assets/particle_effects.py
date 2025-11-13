"""
Prozedurale Generierung von Partikel-Effekten
"""

import pygame
from typing import Tuple, List, Optional
from .sprite_generator import SpriteGenerator
import random
import math


class ParticleEffect:
    """Basis-Klasse für Partikel-Effekte"""

    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y
        self.particles: List['Particle'] = []
        self.active = True

    def update(self, dt: float):
        """Aktualisiert alle Partikel"""
        for particle in self.particles[:]:
            particle.update(dt)
            if not particle.alive:
                self.particles.remove(particle)

        if len(self.particles) == 0:
            self.active = False

    def draw(self, surface: pygame.Surface):
        """Zeichnet alle Partikel"""
        for particle in self.particles:
            particle.draw(surface)


class Particle:
    """Einzelnes Partikel"""

    def __init__(self, x: float, y: float, vx: float, vy: float,
                 color: Tuple[int, int, int], lifetime: float,
                 size: int = 2, gravity: float = 0):
        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy
        self.color = color
        self.lifetime = lifetime
        self.max_lifetime = lifetime
        self.size = size
        self.gravity = gravity
        self.alive = True

    def update(self, dt: float):
        """Aktualisiert das Partikel"""
        self.x += self.vx * dt
        self.y += self.vy * dt
        self.vy += self.gravity * dt

        self.lifetime -= dt

        if self.lifetime <= 0:
            self.alive = False

    def draw(self, surface: pygame.Surface):
        """Zeichnet das Partikel"""
        if not self.alive:
            return

        # Alpha basierend auf verbleibender Lebenszeit
        alpha = int(255 * (self.lifetime / self.max_lifetime))
        color = (*self.color, alpha)

        try:
            pygame.draw.circle(surface, color, (int(self.x), int(self.y)), self.size)
        except:
            pass  # Partikel außerhalb des Bildschirms


class RainEffect(ParticleEffect):
    """Regen-Effekt"""

    def __init__(self, width: int, height: int, intensity: float = 1.0):
        super().__init__(0, 0)
        self.width = width
        self.height = height
        self.intensity = intensity
        self.active = True  # Regen hört nicht auf

    def update(self, dt: float):
        """Aktualisiert Regen"""
        # Neue Regentropfen erzeugen
        num_drops = int(self.intensity * 5)

        for _ in range(num_drops):
            x = random.randint(0, self.width)
            y = -10
            vx = random.uniform(-20, 0)
            vy = random.uniform(300, 500)

            color = (150, 150, 200)
            lifetime = 2.0

            particle = RainDrop(x, y, vx, vy, color, lifetime)
            self.particles.append(particle)

        # Alte Partikel entfernen
        for particle in self.particles[:]:
            particle.update(dt)
            if not particle.alive or particle.y > self.height:
                self.particles.remove(particle)


class RainDrop(Particle):
    """Regentropfen"""

    def __init__(self, x: float, y: float, vx: float, vy: float,
                 color: Tuple[int, int, int], lifetime: float):
        super().__init__(x, y, vx, vy, color, lifetime, size=1, gravity=100)

    def draw(self, surface: pygame.Surface):
        """Zeichnet Regentropfen als Linie"""
        if not self.alive:
            return

        alpha = int(255 * (self.lifetime / self.max_lifetime))
        color = (*self.color, alpha)

        # Linie in Bewegungsrichtung
        length = 8
        end_x = self.x + self.vx * 0.02
        end_y = self.y + self.vy * 0.02

        try:
            pygame.draw.line(surface, color,
                           (int(self.x), int(self.y)),
                           (int(end_x), int(end_y)), 1)
        except:
            pass


class SnowEffect(ParticleEffect):
    """Schnee-Effekt"""

    def __init__(self, width: int, height: int, intensity: float = 1.0):
        super().__init__(0, 0)
        self.width = width
        self.height = height
        self.intensity = intensity
        self.active = True

    def update(self, dt: float):
        """Aktualisiert Schnee"""
        # Neue Schneeflocken erzeugen
        num_flakes = int(self.intensity * 3)

        for _ in range(num_flakes):
            x = random.randint(0, self.width)
            y = -10
            vx = random.uniform(-30, 30)
            vy = random.uniform(30, 80)

            color = (240, 240, 255)
            lifetime = 10.0
            size = random.randint(2, 4)

            particle = Snowflake(x, y, vx, vy, color, lifetime, size)
            self.particles.append(particle)

        # Alte Partikel entfernen
        for particle in self.particles[:]:
            particle.update(dt)
            if not particle.alive or particle.y > self.height:
                self.particles.remove(particle)


class Snowflake(Particle):
    """Schneeflocke"""

    def __init__(self, x: float, y: float, vx: float, vy: float,
                 color: Tuple[int, int, int], lifetime: float, size: int):
        super().__init__(x, y, vx, vy, color, lifetime, size, gravity=5)
        self.wobble = random.uniform(0, 2 * math.pi)
        self.wobble_speed = random.uniform(2, 5)

    def update(self, dt: float):
        """Aktualisiert Schneeflocke mit Wabbeleffekt"""
        self.wobble += self.wobble_speed * dt
        wobble_offset = math.sin(self.wobble) * 10

        self.x += self.vx * dt + wobble_offset * dt
        self.y += self.vy * dt
        self.vy += self.gravity * dt

        self.lifetime -= dt

        if self.lifetime <= 0:
            self.alive = False


class SmokeEffect(ParticleEffect):
    """Rauch-Effekt"""

    def __init__(self, x: int, y: int, color: Tuple[int, int, int] = (100, 100, 100),
                 duration: float = 2.0):
        super().__init__(x, y)
        self.color = color
        self.duration = duration
        self.time_alive = 0

        # Initial Partikel erzeugen
        for _ in range(10):
            self._emit_particle()

    def update(self, dt: float):
        """Aktualisiert Rauch"""
        self.time_alive += dt

        # Neue Partikel erzeugen (wenn noch aktiv)
        if self.time_alive < self.duration:
            if random.random() < 0.3:
                self._emit_particle()

        # Partikel aktualisieren
        super().update(dt)

    def _emit_particle(self):
        """Erzeugt ein neues Rauch-Partikel"""
        vx = random.uniform(-20, 20)
        vy = random.uniform(-80, -40)
        lifetime = random.uniform(1.0, 2.0)
        size = random.randint(3, 8)

        particle = Particle(self.x, self.y, vx, vy, self.color, lifetime, size)
        self.particles.append(particle)


class SparkEffect(ParticleEffect):
    """Funken-Effekt"""

    def __init__(self, x: int, y: int, color: Tuple[int, int, int] = (255, 200, 100)):
        super().__init__(x, y)

        # Viele Funken in alle Richtungen
        for _ in range(20):
            angle = random.uniform(0, 2 * math.pi)
            speed = random.uniform(50, 200)

            vx = math.cos(angle) * speed
            vy = math.sin(angle) * speed

            lifetime = random.uniform(0.3, 0.8)
            size = random.randint(1, 3)

            particle = Particle(x, y, vx, vy, color, lifetime, size, gravity=200)
            self.particles.append(particle)


class MoneyEffect(ParticleEffect):
    """Geld-Effekt (für Transaktionen)"""

    def __init__(self, x: int, y: int, amount: float, positive: bool = True):
        super().__init__(x, y)

        color = (100, 200, 100) if positive else (200, 100, 100)

        # Aufsteigende/Absteigende Zahlen-Partikel
        for _ in range(5):
            vx = random.uniform(-30, 30)
            vy = random.uniform(-100, -50) if positive else random.uniform(50, 100)

            lifetime = 1.5
            size = 4

            particle = Particle(x, y, vx, vy, color, lifetime, size)
            self.particles.append(particle)


class CollectionEffect(ParticleEffect):
    """Sammel-Effekt (beim Aufheben von Items)"""

    def __init__(self, x: int, y: int, item_color: Tuple[int, int, int] = (100, 150, 200)):
        super().__init__(x, y)

        # Kreisförmig nach außen
        num_particles = 12
        for i in range(num_particles):
            angle = (i / num_particles) * 2 * math.pi
            speed = random.uniform(50, 100)

            vx = math.cos(angle) * speed
            vy = math.sin(angle) * speed

            lifetime = random.uniform(0.5, 1.0)
            size = random.randint(2, 4)

            particle = Particle(x, y, vx, vy, item_color, lifetime, size, gravity=50)
            self.particles.append(particle)


class LevelUpEffect(ParticleEffect):
    """Level-Up-Effekt"""

    def __init__(self, x: int, y: int):
        super().__init__(x, y)

        # Goldene aufsteigende Partikel
        color = (255, 215, 0)

        for _ in range(30):
            angle = random.uniform(0, 2 * math.pi)
            radius = random.uniform(0, 50)

            start_x = x + math.cos(angle) * radius
            start_y = y + math.sin(angle) * radius

            vx = random.uniform(-20, 20)
            vy = random.uniform(-150, -80)

            lifetime = random.uniform(1.0, 2.0)
            size = random.randint(2, 5)

            particle = Particle(start_x, start_y, vx, vy, color, lifetime, size)
            self.particles.append(particle)


class ParticleEffectGenerator(SpriteGenerator):
    """Generator für Partikel-Effekt-Texturen"""

    def generate(self, asset_id: str, size: Optional[Tuple[int, int]],
                **kwargs) -> pygame.Surface:
        """Generiert eine Textur für ein Partikel"""
        effect_type = kwargs.get('effect_type', 'circle')

        if size is None:
            size = (8, 8)

        surface = self.create_surface(size, transparent=True)

        if effect_type == 'circle':
            self._draw_circle_particle(surface, size)
        elif effect_type == 'star':
            self._draw_star_particle(surface, size)
        elif effect_type == 'square':
            self._draw_square_particle(surface, size)
        elif effect_type == 'spark':
            self._draw_spark_particle(surface, size)

        return surface

    def _draw_circle_particle(self, surface: pygame.Surface, size: Tuple[int, int]):
        """Zeichnet ein kreisförmiges Partikel"""
        center = (size[0] // 2, size[1] // 2)
        radius = min(size) // 2

        # Gradient von innen nach außen
        for r in range(radius, 0, -1):
            alpha = int(255 * (r / radius))
            color = (255, 255, 255, alpha)
            pygame.draw.circle(surface, color, center, r)

    def _draw_star_particle(self, surface: pygame.Surface, size: Tuple[int, int]):
        """Zeichnet ein sternförmiges Partikel"""
        center_x, center_y = size[0] // 2, size[1] // 2
        outer_radius = min(size) // 2
        inner_radius = outer_radius // 2

        points = []
        num_points = 5

        for i in range(num_points * 2):
            angle = (i / (num_points * 2)) * math.pi * 2 - math.pi / 2
            radius = outer_radius if i % 2 == 0 else inner_radius

            x = center_x + int(math.cos(angle) * radius)
            y = center_y + int(math.sin(angle) * radius)
            points.append((x, y))

        pygame.draw.polygon(surface, (255, 255, 255), points)

    def _draw_square_particle(self, surface: pygame.Surface, size: Tuple[int, int]):
        """Zeichnet ein quadratisches Partikel"""
        margin = 1
        pygame.draw.rect(surface, (255, 255, 255),
                        (margin, margin, size[0] - 2*margin, size[1] - 2*margin))

    def _draw_spark_particle(self, surface: pygame.Surface, size: Tuple[int, int]):
        """Zeichnet ein Funken-Partikel (Raute)"""
        center_x, center_y = size[0] // 2, size[1] // 2

        points = [
            (center_x, 0),
            (size[0] - 1, center_y),
            (center_x, size[1] - 1),
            (0, center_y),
        ]

        pygame.draw.polygon(surface, (255, 255, 255), points)
