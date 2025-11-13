#!/usr/bin/env python3
"""
Pfandtycoon UI-System Demo
Zeigt alle UI-Funktionen und testet das System
"""

import pygame
import sys
from src.ui import UIManager, Colors


class UIDemo:
    """Demo-Anwendung für das UI-System"""

    def __init__(self):
        # Pygame initialisieren
        pygame.init()

        # Screen erstellen
        self.screen_width = 1280
        self.screen_height = 720
        self.screen = pygame.display.set_mode((self.screen_width, self.screen_height))
        pygame.display.set_caption("Pfandtycoon - UI Demo")

        # Clock für FPS
        self.clock = pygame.time.Clock()
        self.fps = 60
        self.running = True

        # UI-Manager
        self.ui_manager = UIManager(self.screen)

        # Demo-Daten
        self.demo_money = 100.50
        self.demo_energy = 75
        self.demo_max_energy = 100
        self.demo_time = (14, 30)  # 14:30
        self.demo_day = 1

        # Demo-Items
        self.demo_inventory = [
            {'name': 'Leere Bierflasche', 'category': 'Pfand', 'value': 0.08, 'deposit': 0.08},
            {'name': 'Cola-Dose', 'category': 'Pfand', 'value': 0.25, 'deposit': 0.25},
            {'name': 'Wasserflasche', 'category': 'Pfand', 'value': 0.25, 'deposit': 0.25},
        ]

        self.demo_shop_items = [
            {'name': 'Rucksack', 'price': 50.00, 'category': 'Equipment'},
            {'name': 'Handwagen', 'price': 150.00, 'category': 'Equipment'},
            {'name': 'Energydrink', 'price': 2.50, 'category': 'Consumable'},
        ]

        self.demo_upgrades = [
            'Größerer Rucksack (+5 Kapazität) - 75€',
            'Bessere Schuhe (+10% Geschwindigkeit) - 100€',
            'Taschenlampe (Nacht-Bonus) - 50€',
        ]

        # Simulation
        self.time_counter = 0
        self.demo_running = False

    def run(self):
        """Haupt-Loop"""

        while self.running:
            # Events
            events = pygame.event.get()
            for event in events:
                if event.type == pygame.QUIT:
                    self.running = False

                # Demo-Steuerung
                elif event.type == pygame.KEYDOWN:
                    self._handle_demo_keys(event.key)

            # Update
            dt = self.clock.tick(self.fps) / 1000.0
            self._update(events, dt)

            # Draw
            self._draw()

            # Display update
            pygame.display.flip()

        pygame.quit()
        sys.exit()

    def _handle_demo_keys(self, key):
        """Handle Demo-Tastatureingaben"""

        # Numerische Tasten für verschiedene Actions
        if key == pygame.K_1:
            # Test Notification
            self.ui_manager.notify("Test-Benachrichtigung!", 3000, 'info')

        elif key == pygame.K_2:
            # Test Success Notification
            self.ui_manager.notify("Pfandflasche gefunden! +0.25€", 3000, 'success')

        elif key == pygame.K_3:
            # Test Warning
            self.ui_manager.notify("Energie wird knapp!", 3000, 'warning')

        elif key == pygame.K_4:
            # Test Error
            self.ui_manager.notify("Inventar voll!", 3000, 'danger')

        elif key == pygame.K_5:
            # Test Message Dialog
            self.ui_manager.show_message(
                "Information",
                "Dies ist eine Test-Nachricht!",
                ["OK", "Abbrechen"]
            )

        elif key == pygame.K_6:
            # Test Confirm Dialog
            self.ui_manager.show_confirm(
                "Bestätigung",
                "Möchtest du dieses Item wirklich kaufen?",
                on_confirm=lambda: self.ui_manager.notify("Gekauft!", 2000, 'success'),
                on_cancel=lambda: self.ui_manager.notify("Abgebrochen", 2000, 'info')
            )

        elif key == pygame.K_7:
            # Test Conversation Dialog
            self.ui_manager.show_conversation(
                "Pfandautomat-Besitzer",
                "Hey! Möchtest du dein Pfand hier abgeben?",
                ["Ja, gerne!", "Nein, danke", "Was zahlst du?"]
            )

        elif key == pygame.K_8:
            # Toggle Demo-Simulation
            self.demo_running = not self.demo_running
            status = "gestartet" if self.demo_running else "gestoppt"
            self.ui_manager.notify(f"Demo-Simulation {status}", 2000, 'info')

        elif key == pygame.K_9:
            # Zeige Inventar
            self.ui_manager.toggle_menu('inventory')

        elif key == pygame.K_0:
            # Zeige Shop
            self.ui_manager.toggle_menu('shop')

        elif key == pygame.K_u:
            # Zeige Upgrades
            self.ui_manager.toggle_menu('upgrades')

    def _update(self, events, dt):
        """Update Demo"""

        # UI Update
        self.ui_manager.update(events, dt)

        # Demo-Simulation
        if self.demo_running and self.ui_manager.get_game_state() == 'playing':
            self._simulate_gameplay(dt)

        # Update HUD (wenn im Spiel)
        if self.ui_manager.get_game_state() == 'playing':
            self._update_hud()

        # Update Debug
        self.ui_manager.update_debug_fps(self.clock.get_fps())
        self.ui_manager.add_debug_info("State", self.ui_manager.get_game_state())
        self.ui_manager.add_debug_info("Money", f"{self.demo_money:.2f}€")
        self.ui_manager.add_debug_info("Energy", f"{self.demo_energy}/{self.demo_max_energy}")

    def _simulate_gameplay(self, dt):
        """Simuliere Gameplay"""

        # Zeit fortschreiten
        self.time_counter += dt
        if self.time_counter >= 1.0:  # Jede Sekunde
            self.time_counter = 0

            # Zeit erhöhen (1 Minute pro Sekunde)
            hours, minutes = self.demo_time
            minutes += 1
            if minutes >= 60:
                minutes = 0
                hours += 1
            if hours >= 24:
                hours = 0
                self.demo_day += 1

            self.demo_time = (hours, minutes)

            # Energie verringern
            self.demo_energy = max(0, self.demo_energy - 1)

            # Zufällig Geld finden
            import random
            if random.random() < 0.1:  # 10% Chance
                amount = random.choice([0.08, 0.25, 0.15])
                self.demo_money += amount
                self.ui_manager.notify(f"Pfandflasche gefunden! +{amount:.2f}€", 2000, 'success')

    def _update_hud(self):
        """Update HUD mit Demo-Daten"""

        self.ui_manager.update_hud_money(self.demo_money)
        self.ui_manager.update_hud_energy(self.demo_energy, self.demo_max_energy)
        self.ui_manager.update_hud_time(*self.demo_time, self.demo_day)
        self.ui_manager.update_hud_inventory(self.demo_inventory)
        self.ui_manager.update_hud_quest("Sammle 10 Pfandflaschen")

        # Update Menü-Daten
        self.ui_manager.set_inventory_items(self.demo_inventory)
        self.ui_manager.update_inventory_stats(
            len(self.demo_inventory),
            20,
            sum(item.get('value', 0) for item in self.demo_inventory)
        )

        self.ui_manager.set_shop_items(self.demo_shop_items)
        self.ui_manager.set_player_money(self.demo_money)

        self.ui_manager.set_upgrades(self.demo_upgrades)

        self.ui_manager.update_stats({
            'spielzeit': '2h 15m',
            'gesammeltes_pfand': 47,
            'verdientes_geld': self.demo_money,
            'verkaufte_items': 23,
            'achievements': 3
        })

    def _draw(self):
        """Zeichne Demo"""

        # Hintergrund (nur wenn im Spiel)
        if self.ui_manager.get_game_state() == 'playing':
            # Simuliere Spiel-Welt (einfacher Gradient)
            for y in range(0, self.screen_height, 5):
                color_value = int(30 + (y / self.screen_height) * 40)
                color = (color_value, color_value, color_value + 10)
                pygame.draw.line(self.screen, color, (0, y), (self.screen_width, y), 5)

            # Platzhalter-Text
            font = pygame.font.Font(None, 24)
            help_texts = [
                "=== PFANDTYCOON UI DEMO ===",
                "",
                "Tastenbelegung:",
                "1-4: Verschiedene Notifications",
                "5-7: Verschiedene Dialoge",
                "8: Demo-Simulation starten/stoppen",
                "9: Inventar öffnen",
                "0: Shop öffnen",
                "U: Upgrades öffnen",
                "I: Inventar (auch während Demo)",
                "TAB: Statistiken",
                "ESC: Pause-Menü",
                "F3: Debug-Overlay",
            ]

            y_offset = 100
            for text in help_texts:
                text_surf = font.render(text, True, Colors.TEXT_SECONDARY)
                self.screen.blit(text_surf, (50, y_offset))
                y_offset += 25

        # UI zeichnen
        self.ui_manager.draw()


def main():
    """Hauptfunktion"""
    demo = UIDemo()
    demo.run()


if __name__ == "__main__":
    main()
