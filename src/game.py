"""
Pfandtycoon - Haupt-Spielklasse
Enthält die Game Loop und das komplette Spielmanagement
"""

import pygame
import sys
from datetime import datetime, timedelta
from player import Player
from locations import LocationManager
from config import *


class GameTime:
    """
    Verwaltet die Spielzeit mit Tag/Nacht-Zyklus
    """

    def __init__(self):
        """
        Initialisiert die Spielzeit
        """
        self.current_time = datetime(2024, 1, 1, 8, 0)  # Start am Montag, 8:00 Uhr
        self.time_speed = MINUTES_PER_SECOND  # Spielminuten pro echte Sekunde

    def update(self, delta_time):
        """
        Aktualisiert die Zeit

        Args:
            delta_time (float): Vergangene Zeit in Sekunden
        """
        minutes_passed = delta_time * self.time_speed
        self.current_time += timedelta(minutes=minutes_passed)

    def get_hour(self):
        """Gibt die aktuelle Stunde zurück (0-23)"""
        return self.current_time.hour

    def get_minute(self):
        """Gibt die aktuelle Minute zurück (0-59)"""
        return self.current_time.minute

    def get_day_of_week(self):
        """Gibt den Wochentag zurück (0=Montag, 6=Sonntag)"""
        return self.current_time.weekday()

    def get_day_name(self):
        """Gibt den Namen des Wochentags zurück"""
        return DAYS_OF_WEEK[self.get_day_of_week()]

    def is_weekend(self):
        """Prüft ob Wochenende ist (Samstag oder Sonntag)"""
        return self.get_day_of_week() >= 5

    def is_night(self):
        """Prüft ob es Nacht ist (22:00 - 6:00)"""
        hour = self.get_hour()
        return hour >= 22 or hour < 6

    def is_dawn(self):
        """Prüft ob es Morgen-/Abenddämmerung ist"""
        hour = self.get_hour()
        return hour in [6, 7, 20, 21]

    def get_time_string(self):
        """Gibt die Zeit als String zurück"""
        return self.current_time.strftime("%H:%M")

    def get_date_string(self):
        """Gibt das Datum als String zurück"""
        return self.current_time.strftime("%d.%m.%Y")

    def advance_to_next_day(self):
        """Springt zum nächsten Tag, 8:00 Uhr"""
        next_day = self.current_time + timedelta(days=1)
        self.current_time = next_day.replace(hour=8, minute=0, second=0)

    def get_sky_color(self):
        """Gibt die Himmelsfarbe basierend auf der Tageszeit zurück"""
        if self.is_night():
            return COLOR_NIGHT_SKY
        elif self.is_dawn():
            return COLOR_DAWN_SKY
        else:
            return COLOR_DAY_SKY


class Message:
    """
    Repräsentiert eine temporäre Nachricht auf dem Bildschirm
    """

    def __init__(self, text, color=COLOR_WHITE, duration=MESSAGE_DISPLAY_TIME):
        self.text = text
        self.color = color
        self.duration = duration
        self.creation_time = pygame.time.get_ticks()

    def is_expired(self):
        """Prüft ob die Nachricht abgelaufen ist"""
        return pygame.time.get_ticks() - self.creation_time > self.duration


class Button:
    """
    Einfache Button-Klasse für UI-Interaktionen
    """

    def __init__(self, x, y, width, height, text, color, hover_color, text_color=COLOR_WHITE):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.color = color
        self.hover_color = hover_color
        self.text_color = text_color
        self.hovered = False

    def draw(self, screen, font):
        """Zeichnet den Button"""
        color = self.hover_color if self.hovered else self.color
        pygame.draw.rect(screen, color, self.rect, border_radius=5)
        pygame.draw.rect(screen, COLOR_WHITE, self.rect, 2, border_radius=5)

        text_surface = font.render(self.text, True, self.text_color)
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)

    def handle_event(self, event):
        """Behandelt Events für den Button"""
        if event.type == pygame.MOUSEMOTION:
            self.hovered = self.rect.collidepoint(event.pos)
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if self.hovered:
                return True
        return False


class Game:
    """
    Haupt-Spielklasse mit Game Loop
    """

    def __init__(self):
        """
        Initialisiert das Spiel
        """
        # Pygame initialisieren
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption(TITLE)
        self.clock = pygame.time.Clock()

        # Fonts
        self.font_large = pygame.font.Font(None, FONT_SIZE_LARGE)
        self.font_medium = pygame.font.Font(None, FONT_SIZE_MEDIUM)
        self.font_small = pygame.font.Font(None, FONT_SIZE_SMALL)
        self.font_tiny = pygame.font.Font(None, FONT_SIZE_TINY)

        # Spielobjekte
        self.player = Player()
        self.location_manager = LocationManager()
        self.game_time = GameTime()

        # UI-Zustand
        self.messages = []
        self.running = True
        self.paused = False

        # Buttons
        self.setup_buttons()

    def setup_buttons(self):
        """Erstellt alle Buttons für die UI"""
        self.buttons = {}
        button_y = 150

        # Locations
        locations = ["Zuhause", "Park", "Innenstadt", "Bahnhof", "Strand", "Festival-Gelände", "Pfandautomat"]
        for i, location in enumerate(locations):
            self.buttons[location] = Button(
                50, button_y + i * 60, 300, 50,
                location, COLOR_BLUE, COLOR_PURPLE
            )

        # Aktionen
        self.buttons["Suchen"] = Button(
            400, 200, 250, 50,
            "Nach Flaschen suchen", COLOR_GREEN, COLOR_YELLOW, COLOR_BLACK
        )

        self.buttons["Schlafen"] = Button(
            400, 270, 250, 50,
            "Schlafen (nächster Tag)", COLOR_ORANGE, COLOR_YELLOW, COLOR_BLACK
        )

        self.buttons["Abgeben"] = Button(
            400, 340, 250, 50,
            "Flaschen abgeben", COLOR_GOLD, COLOR_YELLOW, COLOR_BLACK
        )

        self.buttons["Beenden"] = Button(
            SCREEN_WIDTH - 170, SCREEN_HEIGHT - 70, 150, 50,
            "Spiel beenden", COLOR_RED, COLOR_ORANGE
        )

    def add_message(self, text, color=COLOR_WHITE):
        """Fügt eine temporäre Nachricht hinzu"""
        self.messages.append(Message(text, color))

    def handle_events(self):
        """Behandelt alle pygame Events"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            # Tastatur
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                elif event.key == pygame.K_SPACE:
                    self.paused = not self.paused

            # Button-Events
            for name, button in self.buttons.items():
                if button.handle_event(event):
                    self.handle_button_click(name)

    def handle_button_click(self, button_name):
        """
        Behandelt Button-Klicks

        Args:
            button_name (str): Name des geklickten Buttons
        """
        # Location-Buttons
        if button_name in self.location_manager.get_location_names():
            self.travel_to_location(button_name)

        # Aktions-Buttons
        elif button_name == "Suchen":
            self.search_for_bottles()

        elif button_name == "Schlafen":
            self.sleep()

        elif button_name == "Abgeben":
            self.return_bottles()

        elif button_name == "Beenden":
            self.running = False

    def travel_to_location(self, location_name):
        """Reist zu einer Location"""
        success, message = self.location_manager.travel_to(location_name, self.player)

        if success:
            self.add_message(message, COLOR_GREEN)
            # Energie verbrauchen
            self.player.use_energy(ENERGY_COST_TRAVEL)
        else:
            self.add_message(message, COLOR_RED)

    def search_for_bottles(self):
        """Sucht nach Flaschen an der aktuellen Location"""
        location = self.location_manager.get_location(self.player.current_location)

        if not location or not location.search_enabled:
            self.add_message("Hier kann man nicht nach Flaschen suchen!", COLOR_RED)
            return

        if not self.player.has_energy(ENERGY_COST_SEARCH):
            self.add_message("Nicht genug Energie zum Suchen!", COLOR_RED)
            return

        # Energie verbrauchen
        self.player.use_energy(ENERGY_COST_SEARCH)

        # Suchen
        success, bottles, msg = self.location_manager.search_current_location(
            self.player, self.game_time.is_weekend()
        )

        if not success:
            self.add_message(msg, COLOR_RED)
            return

        if len(bottles) == 0:
            self.add_message("Keine Flaschen gefunden!", COLOR_ORANGE)
            return

        # Flaschen zum Inventar hinzufügen
        added, not_added = self.player.collect_bottles(bottles)

        if added > 0:
            total_value = sum(b.value for b in bottles[:added])
            self.add_message(
                f"{added} Flaschen gefunden! Wert: {total_value:.2f}€",
                COLOR_GREEN
            )

        if not_added > 0:
            self.add_message(
                f"{not_added} Flaschen nicht aufgehoben - Inventar voll!",
                COLOR_ORANGE
            )

    def sleep(self):
        """Lässt den Spieler schlafen"""
        if self.player.current_location != "Zuhause":
            self.add_message("Du kannst nur Zuhause schlafen!", COLOR_RED)
            return

        # Schlafe und regeneriere Energie
        self.player.sleep()
        self.game_time.advance_to_next_day()
        self.player.increment_day()

        self.add_message(
            f"Guten Morgen! Neuer Tag: {self.game_time.get_day_name()}",
            COLOR_GREEN
        )

    def return_bottles(self):
        """Gibt Flaschen am Pfandautomaten ab"""
        if self.player.current_location != "Pfandautomat":
            self.add_message("Du musst am Pfandautomaten sein!", COLOR_RED)
            return

        if self.player.inventory.is_empty():
            self.add_message("Keine Flaschen zum Abgeben!", COLOR_ORANGE)
            return

        # Flaschen abgeben
        count, money = self.player.return_bottles()

        self.add_message(
            f"{count} Flaschen abgegeben! +{money:.2f}€ erhalten!",
            COLOR_GOLD
        )

    def update(self, delta_time):
        """
        Aktualisiert den Spielzustand

        Args:
            delta_time (float): Vergangene Zeit in Sekunden
        """
        if self.paused:
            return

        # Zeit aktualisieren
        self.game_time.update(delta_time)

        # Nachrichten aktualisieren (abgelaufene entfernen)
        self.messages = [msg for msg in self.messages if not msg.is_expired()]

    def draw_ui_panel(self, x, y, width, height, title):
        """Zeichnet ein UI-Panel mit Rahmen"""
        # Hintergrund
        panel_rect = pygame.Rect(x, y, width, height)
        pygame.draw.rect(self.screen, COLOR_DARK_GRAY, panel_rect, border_radius=10)
        pygame.draw.rect(self.screen, COLOR_LIGHT_GRAY, panel_rect, 3, border_radius=10)

        # Titel
        if title:
            title_surface = self.font_medium.render(title, True, COLOR_WHITE)
            self.screen.blit(title_surface, (x + 10, y + 10))

        return y + 45  # Rückgabe der Y-Position für Inhalte

    def draw_player_info(self):
        """Zeichnet Spielerinformationen"""
        y_pos = self.draw_ui_panel(700, 20, 480, 250, "Spieler-Info")

        info_lines = [
            f"Geld: {self.player.money:.2f} EUR",
            f"Energie: {self.player.energy}/{self.player.max_energy}",
            f"Flaschen: {self.player.inventory.get_count()}/{self.player.inventory.max_size}",
            f"Inventar-Wert: {self.player.inventory.get_total_value():.2f} EUR",
            f"",
            f"Gesammelt gesamt: {self.player.total_bottles_collected}",
            f"Verdient gesamt: {self.player.total_money_earned:.2f} EUR",
            f"Tage gespielt: {self.player.days_played}"
        ]

        for i, line in enumerate(info_lines):
            text = self.font_small.render(line, True, COLOR_WHITE)
            self.screen.blit(text, (720, y_pos + i * 25))

        # Energie-Balken
        bar_x, bar_y = 720, y_pos + 35
        bar_width, bar_height = 440, 20
        energy_percent = self.player.get_energy_percentage() / 100

        pygame.draw.rect(self.screen, COLOR_RED, (bar_x, bar_y, bar_width, bar_height))
        pygame.draw.rect(self.screen, COLOR_GREEN, (bar_x, bar_y, bar_width * energy_percent, bar_height))
        pygame.draw.rect(self.screen, COLOR_WHITE, (bar_x, bar_y, bar_width, bar_height), 2)

    def draw_time_info(self):
        """Zeichnet Zeit-Informationen"""
        y_pos = self.draw_ui_panel(700, 290, 480, 180, "Zeit & Datum")

        time_lines = [
            f"Uhrzeit: {self.game_time.get_time_string()}",
            f"Datum: {self.game_time.get_date_string()}",
            f"Wochentag: {self.game_time.get_day_name()}",
            f"",
            f"Tageszeit: {'Nacht' if self.game_time.is_night() else 'Tag'}",
            f"Wochenende: {'Ja' if self.game_time.is_weekend() else 'Nein'}"
        ]

        for i, line in enumerate(time_lines):
            text = self.font_small.render(line, True, COLOR_WHITE)
            self.screen.blit(text, (720, y_pos + i * 25))

    def draw_location_info(self):
        """Zeichnet Informationen über die aktuelle Location"""
        location = self.location_manager.get_location(self.player.current_location)
        y_pos = self.draw_ui_panel(20, 20, 650, 110, f"Aktueller Ort: {location.name}")

        # Beschreibung
        desc_text = self.font_small.render(location.description, True, COLOR_LIGHT_GRAY)
        self.screen.blit(desc_text, (40, y_pos))

        # Aktionen verfügbar
        actions = []
        if location.search_enabled:
            actions.append("Suchen")
        if location.can_sleep:
            actions.append("Schlafen")
        if location.can_return_bottles:
            actions.append("Flaschen abgeben")

        if actions:
            action_text = self.font_small.render(f"Aktionen: {', '.join(actions)}", True, COLOR_YELLOW)
            self.screen.blit(action_text, (40, y_pos + 30))

    def draw_inventory(self):
        """Zeichnet das Inventar"""
        y_pos = self.draw_ui_panel(700, 490, 480, 290, "Inventar")

        if self.player.inventory.is_empty():
            empty_text = self.font_small.render("Inventar ist leer", True, COLOR_GRAY)
            self.screen.blit(empty_text, (720, y_pos))
        else:
            # Zeige Flaschen-Zusammenfassung
            summary = self.player.inventory.get_bottle_summary()
            for i, (bottle_type, count) in enumerate(summary.items()):
                text = self.font_tiny.render(f"{count}x {bottle_type}", True, COLOR_WHITE)
                self.screen.blit(text, (720, y_pos + i * 20))

    def draw_messages(self):
        """Zeichnet temporäre Nachrichten"""
        y_offset = SCREEN_HEIGHT - 150
        for i, message in enumerate(self.messages[-3:]):  # Zeige nur die letzten 3
            alpha = 255
            # Fade-out Effekt
            time_left = message.duration - (pygame.time.get_ticks() - message.creation_time)
            if time_left < 500:
                alpha = int((time_left / 500) * 255)

            text_surface = self.font_medium.render(message.text, True, message.color)
            text_surface.set_alpha(alpha)
            self.screen.blit(text_surface, (30, y_offset + i * 35))

    def draw(self):
        """Zeichnet alles auf den Bildschirm"""
        # Hintergrund (Himmelfarbe basierend auf Tageszeit)
        self.screen.fill(self.game_time.get_sky_color())

        # UI-Panels
        self.draw_location_info()
        self.draw_player_info()
        self.draw_time_info()
        self.draw_inventory()

        # Buttons
        for button in self.buttons.values():
            button.draw(self.screen, self.font_small)

        # Nachrichten
        self.draw_messages()

        # Pause-Indikator
        if self.paused:
            pause_text = self.font_large.render("PAUSE", True, COLOR_RED)
            pause_rect = pause_text.get_rect(center=(SCREEN_WIDTH // 2, 50))
            self.screen.blit(pause_text, pause_rect)

        # FPS
        fps_text = self.font_tiny.render(f"FPS: {int(self.clock.get_fps())}", True, COLOR_WHITE)
        self.screen.blit(fps_text, (SCREEN_WIDTH - 80, 10))

        pygame.display.flip()

    def run(self):
        """
        Haupt-Game-Loop
        """
        self.add_message("Willkommen bei Pfandtycoon! Sammle Flaschen und werde reich!", COLOR_GOLD)

        while self.running:
            # Delta time berechnen
            delta_time = self.clock.tick(FPS) / 1000.0

            # Events
            self.handle_events()

            # Update
            self.update(delta_time)

            # Draw
            self.draw()

        # Beenden
        self.quit()

    def quit(self):
        """Beendet das Spiel ordnungsgemäß"""
        print("\n=== Spiel-Statistiken ===")
        stats = self.player.get_stats()
        for key, value in stats.items():
            print(f"{key}: {value}")

        pygame.quit()
        sys.exit()
