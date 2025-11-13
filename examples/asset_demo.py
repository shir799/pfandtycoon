#!/usr/bin/env python3
"""
Demonstriert das Asset-System von Pfandtycoon
Zeigt wie prozedurale Grafiken generiert und verwendet werden
"""

import sys
import os

# Füge src-Verzeichnis zum Python-Path hinzu
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

import pygame
from src.assets import (
    initialize_asset_system,
    get_bottle_sprite,
    get_character_sprite,
    get_cannabis_sprite,
    get_ui_icon,
    get_background,
    RainEffect,
    SnowEffect,
    SmokeEffect,
    CollectionEffect,
    LevelUpEffect,
)


def main():
    """Hauptfunktion"""
    pygame.init()

    # Fenster erstellen
    screen_width = 1200
    screen_height = 800
    screen = pygame.display.set_mode((screen_width, screen_height))
    pygame.display.set_caption("Pfandtycoon Asset-System Demo")

    # Asset-System initialisieren
    asset_manager = initialize_asset_system()

    # Clock für FPS
    clock = pygame.time.Clock()
    running = True

    # Demo-Modus
    demo_mode = 0
    max_demo_modes = 7

    # Partikel-Effekte
    particle_effects = []

    # Info-Text
    font = pygame.font.Font(None, 24)

    while running:
        dt = clock.tick(60) / 1000.0  # Delta time in Sekunden

        # Events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_SPACE:
                    demo_mode = (demo_mode + 1) % max_demo_modes
                    particle_effects.clear()
                elif event.key == pygame.K_r:
                    # Regen hinzufügen
                    particle_effects.append(RainEffect(screen_width, screen_height, intensity=1.0))
                elif event.key == pygame.K_s:
                    # Schnee hinzufügen
                    particle_effects.append(SnowEffect(screen_width, screen_height, intensity=1.0))
                elif event.key == pygame.K_c:
                    # Partikel löschen
                    particle_effects.clear()

        # Hintergrund
        screen.fill((30, 30, 35))

        # Demo-Modi
        if demo_mode == 0:
            demo_bottles(screen, screen_width, screen_height)
            info_text = "Demo 1/7: Pfandflaschen (verschiedene Typen)"

        elif demo_mode == 1:
            demo_characters(screen, screen_width, screen_height)
            info_text = "Demo 2/7: Charakter-Sprites (verschiedene Zustände)"

        elif demo_mode == 2:
            demo_cannabis(screen, screen_width, screen_height)
            info_text = "Demo 3/7: Cannabis-Pflanzen (Wachstumsstadien)"

        elif demo_mode == 3:
            demo_ui_icons(screen, screen_width, screen_height)
            info_text = "Demo 4/7: UI-Icons"

        elif demo_mode == 4:
            demo_backgrounds(screen, screen_width, screen_height)
            info_text = "Demo 5/7: Hintergründe (verschiedene Locations)"

        elif demo_mode == 5:
            demo_weather_effects(screen, screen_width, screen_height, particle_effects, dt)
            info_text = "Demo 6/7: Wetter-Effekte (R=Regen, S=Schnee, C=Clear)"

        elif demo_mode == 6:
            demo_particle_effects(screen, screen_width, screen_height, particle_effects, dt)
            info_text = "Demo 7/7: Partikel-Effekte"

        # UI-Text
        info_surface = font.render(info_text, True, (220, 220, 220))
        screen.blit(info_surface, (20, 20))

        help_surface = font.render("LEERTASTE = Nächste Demo | ESC = Beenden", True, (180, 180, 180))
        screen.blit(help_surface, (20, screen_height - 40))

        # Cache-Info
        cache_info = asset_manager.get_cache_info()
        cache_text = f"Cache: {cache_info['size']} Assets | Hit-Rate: {cache_info['hit_rate']:.1f}%"
        cache_surface = font.render(cache_text, True, (150, 150, 150))
        screen.blit(cache_surface, (screen_width - 300, 20))

        # Display aktualisieren
        pygame.display.flip()

    pygame.quit()


def demo_bottles(screen, width, height):
    """Demonstriert Flaschen-Sprites"""
    bottle_types = ['einweg_plastik', 'mehrweg_glas', 'mehrweg_plastik', 'dose', 'bier_flasche']

    x_start = 150
    y_pos = height // 2
    spacing = 200

    font = pygame.font.Font(None, 20)

    for i, bottle_type in enumerate(bottle_types):
        x = x_start + i * spacing

        # Perfekte Flasche
        bottle = get_bottle_sprite(bottle_type, size=(64, 96), condition=1.0)
        screen.blit(bottle, (x - 32, y_pos - 120))

        # Beschädigte Flasche
        bottle_damaged = get_bottle_sprite(bottle_type, size=(64, 96), condition=0.4)
        screen.blit(bottle_damaged, (x - 32, y_pos + 20))

        # Label
        label = font.render(bottle_type.replace('_', ' ').title(), True, (200, 200, 200))
        label_rect = label.get_rect(center=(x, y_pos - 150))
        screen.blit(label, label_rect)

        # Zustand
        cond_label = font.render("Perfekt", True, (100, 200, 100))
        screen.blit(cond_label, (x - 25, y_pos - 140))

        cond_label2 = font.render("Beschädigt", True, (200, 100, 100))
        screen.blit(cond_label2, (x - 35, y_pos))


def demo_characters(screen, width, height):
    """Demonstriert Charakter-Sprites"""
    states = ['idle', 'walking', 'collecting', 'drinking', 'tired', 'happy', 'sad']

    x_start = 100
    y_pos = height // 2
    spacing = 150

    font = pygame.font.Font(None, 20)

    for i, state in enumerate(states):
        x = x_start + i * spacing

        # Charakter
        character = get_character_sprite(state=state, size=(48, 72), skin_tone=i % 6)
        screen.blit(character, (x - 24, y_pos - 36))

        # Label
        label = font.render(state.title(), True, (200, 200, 200))
        label_rect = label.get_rect(center=(x, y_pos + 50))
        screen.blit(label, label_rect)


def demo_cannabis(screen, width, height):
    """Demonstriert Cannabis-Pflanzen"""
    stages = ['seed', 'seedling', 'vegetative', 'flowering', 'mature']
    colors = ['green', 'purple', 'yellow']

    y_start = 150
    x_start = 150
    spacing_x = 220
    spacing_y = 200

    font = pygame.font.Font(None, 20)

    for i, stage in enumerate(stages):
        x = x_start + i * spacing_x

        for j, color in enumerate(colors):
            y = y_start + j * spacing_y

            # Pflanze
            plant = get_cannabis_sprite(stage=stage, size=(72, 96),
                                       health=1.0, strain_color=color)
            screen.blit(plant, (x - 36, y - 48))

            # Label (nur bei erster Reihe)
            if j == 0:
                label = font.render(stage.title(), True, (200, 200, 200))
                label_rect = label.get_rect(center=(x, y - 70))
                screen.blit(label, label_rect)

        # Farblabel
        for j, color in enumerate(colors):
            y = y_start + j * spacing_y
            label = font.render(color.title(), True, (200, 200, 200))
            screen.blit(label, (50, y - 10))


def demo_ui_icons(screen, width, height):
    """Demonstriert UI-Icons"""
    icons = [
        'money', 'bottle', 'cannabis', 'health', 'energy', 'time',
        'warning', 'info', 'success', 'error', 'settings', 'inventory',
        'map', 'plus', 'minus', 'close', 'menu'
    ]

    x_start = 100
    y_start = 100
    spacing = 100
    cols = 8

    font = pygame.font.Font(None, 16)

    for i, icon_type in enumerate(icons):
        col = i % cols
        row = i // cols

        x = x_start + col * spacing
        y = y_start + row * spacing

        # Icon (groß)
        icon = get_ui_icon(icon_type, size=(48, 48), color=(220, 220, 220), background='circle')
        screen.blit(icon, (x - 24, y - 24))

        # Label
        label = font.render(icon_type, True, (180, 180, 180))
        label_rect = label.get_rect(center=(x, y + 35))
        screen.blit(label, label_rect)


def demo_backgrounds(screen, width, height):
    """Demonstriert Hintergründe"""
    locations = ['street', 'park', 'supermarket', 'trainstation']
    current_time = pygame.time.get_ticks() // 2000 % len(locations)

    location = locations[current_time]

    # Hintergrund (skaliert)
    bg = get_background(location, size=(width, height), time_of_day='day')
    screen.blit(bg, (0, 0))

    # Label
    font = pygame.font.Font(None, 36)
    label = font.render(f"Location: {location.title()}", True, (255, 255, 255))

    # Schwarzer Hintergrund für bessere Lesbarkeit
    label_rect = label.get_rect(center=(width // 2, 60))
    bg_rect = label_rect.inflate(40, 20)
    pygame.draw.rect(screen, (0, 0, 0, 180), bg_rect)
    screen.blit(label, label_rect)


def demo_weather_effects(screen, width, height, particle_effects, dt):
    """Demonstriert Wetter-Effekte"""
    # Hintergrund
    bg = get_background('street', size=(width, height), time_of_day='day')
    screen.blit(bg, (0, 0))

    # Partikel-Effekte updaten und zeichnen
    for effect in particle_effects[:]:
        effect.update(dt)
        effect.draw(screen)

        if not effect.active and not isinstance(effect, (RainEffect, SnowEffect)):
            particle_effects.remove(effect)


def demo_particle_effects(screen, width, height, particle_effects, dt):
    """Demonstriert verschiedene Partikel-Effekte"""
    # Regelmäßig neue Effekte spawnen
    if pygame.time.get_ticks() % 1000 < 50:
        import random

        x = random.randint(100, width - 100)
        y = random.randint(100, height - 100)

        effect_type = random.choice(['smoke', 'collection', 'levelup'])

        if effect_type == 'smoke':
            particle_effects.append(SmokeEffect(x, y))
        elif effect_type == 'collection':
            particle_effects.append(CollectionEffect(x, y))
        elif effect_type == 'levelup':
            particle_effects.append(LevelUpEffect(x, y))

    # Partikel-Effekte updaten und zeichnen
    for effect in particle_effects[:]:
        effect.update(dt)
        effect.draw(screen)

        if not effect.active:
            particle_effects.remove(effect)


if __name__ == '__main__':
    main()
