#!/usr/bin/env python3
"""
Pfandtycoon - Game Launcher
Schöner Launcher mit Optionen und Konfiguration

Dieser Launcher bietet:
- Einfache Spielauswahl
- Grafikeinstellungen
- Sound-Einstellungen
- Speicherstand-Verwaltung
- Update-Check
"""

import pygame
import sys
import os
import json
from typing import Dict, Optional, List
from datetime import datetime

# Konfiguration
LAUNCHER_WIDTH = 800
LAUNCHER_HEIGHT = 600
LAUNCHER_TITLE = "Pfandtycoon Launcher"

# Farben
COLOR_BG = (30, 30, 40)
COLOR_PANEL = (45, 45, 60)
COLOR_ACCENT = (100, 200, 100)
COLOR_TEXT = (240, 240, 240)
COLOR_TEXT_DIM = (150, 150, 150)
COLOR_BUTTON = (60, 120, 180)
COLOR_BUTTON_HOVER = (80, 150, 220)
COLOR_DANGER = (200, 60, 60)


class LauncherConfig:
    """Verwaltet Launcher-Konfiguration"""

    CONFIG_FILE = "launcher_config.json"

    DEFAULT_CONFIG = {
        "graphics": {
            "fullscreen": False,
            "vsync": True,
            "fps_cap": 60,
            "resolution": "1200x800"
        },
        "audio": {
            "master_volume": 0.7,
            "music_volume": 0.5,
            "sfx_volume": 0.8,
            "muted": False
        },
        "gameplay": {
            "difficulty": "normal",
            "autosave": True,
            "autosave_interval": 5,
            "tutorial": True
        },
        "advanced": {
            "debug_mode": False,
            "performance_stats": False,
            "log_level": "info"
        }
    }

    @classmethod
    def load(cls) -> Dict:
        """Lädt Konfiguration"""
        if os.path.exists(cls.CONFIG_FILE):
            try:
                with open(cls.CONFIG_FILE, 'r') as f:
                    config = json.load(f)
                # Merge mit Defaults
                return cls._merge_config(cls.DEFAULT_CONFIG, config)
            except Exception as e:
                print(f"Fehler beim Laden der Config: {e}")

        return cls.DEFAULT_CONFIG.copy()

    @classmethod
    def save(cls, config: Dict):
        """Speichert Konfiguration"""
        try:
            with open(cls.CONFIG_FILE, 'w') as f:
                json.dump(config, f, indent=2)
            return True
        except Exception as e:
            print(f"Fehler beim Speichern der Config: {e}")
            return False

    @classmethod
    def _merge_config(cls, default: Dict, loaded: Dict) -> Dict:
        """Merged geladene Config mit Defaults"""
        result = default.copy()
        for key, value in loaded.items():
            if key in result and isinstance(value, dict):
                result[key] = cls._merge_config(result[key], value)
            else:
                result[key] = value
        return result


class Button:
    """Launcher Button"""

    def __init__(self, x: int, y: int, width: int, height: int,
                 text: str, color=COLOR_BUTTON, hover_color=COLOR_BUTTON_HOVER):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.color = color
        self.hover_color = hover_color
        self.hovered = False
        self.enabled = True

    def draw(self, screen: pygame.Surface, font: pygame.font.Font):
        """Zeichnet Button"""
        color = self.hover_color if self.hovered and self.enabled else self.color

        if not self.enabled:
            color = tuple(c // 2 for c in color)

        pygame.draw.rect(screen, color, self.rect, border_radius=8)
        pygame.draw.rect(screen, COLOR_ACCENT, self.rect, 2, border_radius=8)

        text_surf = font.render(self.text, True, COLOR_TEXT)
        text_rect = text_surf.get_rect(center=self.rect.center)
        screen.blit(text_surf, text_rect)

    def handle_event(self, event: pygame.event.Event) -> bool:
        """Behandelt Event"""
        if event.type == pygame.MOUSEMOTION:
            self.hovered = self.rect.collidepoint(event.pos)
        elif event.type == pygame.MOUSEBUTTONDOWN and self.enabled:
            if self.hovered:
                return True
        return False


class Checkbox:
    """Checkbox Widget"""

    def __init__(self, x: int, y: int, label: str, checked: bool = False):
        self.rect = pygame.Rect(x, y, 20, 20)
        self.label = label
        self.checked = checked
        self.hovered = False

    def draw(self, screen: pygame.Surface, font: pygame.font.Font):
        """Zeichnet Checkbox"""
        color = COLOR_BUTTON_HOVER if self.hovered else COLOR_BUTTON
        pygame.draw.rect(screen, color, self.rect, border_radius=4)
        pygame.draw.rect(screen, COLOR_ACCENT, self.rect, 2, border_radius=4)

        if self.checked:
            pygame.draw.line(screen, COLOR_ACCENT,
                           (self.rect.x + 4, self.rect.y + 10),
                           (self.rect.x + 8, self.rect.y + 16), 3)
            pygame.draw.line(screen, COLOR_ACCENT,
                           (self.rect.x + 8, self.rect.y + 16),
                           (self.rect.x + 16, self.rect.y + 4), 3)

        text_surf = font.render(self.label, True, COLOR_TEXT)
        screen.blit(text_surf, (self.rect.x + 30, self.rect.y))

    def handle_event(self, event: pygame.event.Event) -> bool:
        """Behandelt Event"""
        if event.type == pygame.MOUSEMOTION:
            self.hovered = self.rect.collidepoint(event.pos)
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if self.hovered:
                self.checked = not self.checked
                return True
        return False


class Slider:
    """Slider Widget"""

    def __init__(self, x: int, y: int, width: int, label: str,
                 min_val: float = 0.0, max_val: float = 1.0, value: float = 0.5):
        self.rect = pygame.Rect(x, y, width, 20)
        self.label = label
        self.min_val = min_val
        self.max_val = max_val
        self.value = value
        self.dragging = False

    def draw(self, screen: pygame.Surface, font: pygame.font.Font):
        """Zeichnet Slider"""
        # Label
        text = font.render(f"{self.label}: {int(self.value * 100)}%", True, COLOR_TEXT)
        screen.blit(text, (self.rect.x, self.rect.y - 25))

        # Track
        pygame.draw.rect(screen, COLOR_BUTTON, self.rect, border_radius=10)

        # Handle
        handle_x = self.rect.x + int((self.value - self.min_val) /
                                     (self.max_val - self.min_val) * self.rect.width)
        handle_rect = pygame.Rect(handle_x - 10, self.rect.y - 5, 20, 30)
        pygame.draw.rect(screen, COLOR_ACCENT, handle_rect, border_radius=5)

    def handle_event(self, event: pygame.event.Event) -> bool:
        """Behandelt Event"""
        if event.type == pygame.MOUSEBUTTONDOWN:
            handle_x = self.rect.x + int((self.value - self.min_val) /
                                         (self.max_val - self.min_val) * self.rect.width)
            handle_rect = pygame.Rect(handle_x - 10, self.rect.y - 5, 20, 30)

            if handle_rect.collidepoint(event.pos):
                self.dragging = True
                return True

        elif event.type == pygame.MOUSEBUTTONUP:
            self.dragging = False

        elif event.type == pygame.MOUSEMOTION and self.dragging:
            rel_x = event.pos[0] - self.rect.x
            self.value = self.min_val + (rel_x / self.rect.width) * (self.max_val - self.min_val)
            self.value = max(self.min_val, min(self.max_val, self.value))
            return True

        return False


class SaveSlot:
    """Speicherstand-Slot"""

    def __init__(self, slot_id: int, data: Optional[Dict] = None):
        self.slot_id = slot_id
        self.data = data
        self.exists = data is not None

    def get_info(self) -> str:
        """Gibt Info-String zurück"""
        if not self.exists:
            return "Leer"

        player_name = self.data.get("player", {}).get("name", "Unbekannt")
        money = self.data.get("player", {}).get("money", 0)
        level = self.data.get("progression", {}).get("level", {}).get("current_level", 1)
        timestamp = self.data.get("timestamp", "")

        if timestamp:
            dt = datetime.fromisoformat(timestamp)
            time_str = dt.strftime("%d.%m.%Y %H:%M")
        else:
            time_str = "Unbekannt"

        return f"{player_name} | Level {level} | {money:.2f}€ | {time_str}"


class GameLauncher:
    """Haupt-Launcher-Klasse"""

    def __init__(self):
        pygame.init()

        self.screen = pygame.display.set_mode((LAUNCHER_WIDTH, LAUNCHER_HEIGHT))
        pygame.display.set_caption(LAUNCHER_TITLE)

        self.clock = pygame.time.Clock()
        self.running = True

        # Fonts
        self.font_title = pygame.font.Font(None, 48)
        self.font_large = pygame.font.Font(None, 32)
        self.font_medium = pygame.font.Font(None, 24)
        self.font_small = pygame.font.Font(None, 18)

        # Config
        self.config = LauncherConfig.load()

        # State
        self.current_screen = "main"  # main, settings, saves

        # UI Elements
        self._create_ui_elements()

    def _create_ui_elements(self):
        """Erstellt UI-Elemente"""
        # Main Screen Buttons
        self.btn_play = Button(250, 200, 300, 60, "SPIEL STARTEN", COLOR_ACCENT)
        self.btn_settings = Button(250, 280, 300, 50, "Einstellungen")
        self.btn_saves = Button(250, 350, 300, 50, "Speicherstände")
        self.btn_quit = Button(250, 420, 300, 50, "Beenden", COLOR_DANGER)

        # Settings Screen
        self.chk_fullscreen = Checkbox(50, 150, "Vollbild",
                                      self.config["graphics"]["fullscreen"])
        self.chk_vsync = Checkbox(50, 190, "VSync",
                                 self.config["graphics"]["vsync"])
        self.chk_autosave = Checkbox(50, 230, "Autosave",
                                    self.config["gameplay"]["autosave"])
        self.chk_tutorial = Checkbox(50, 270, "Tutorial anzeigen",
                                    self.config["gameplay"]["tutorial"])

        self.sld_master = Slider(50, 330, 300, "Lautstärke",
                                value=self.config["audio"]["master_volume"])
        self.sld_music = Slider(50, 390, 300, "Musik",
                               value=self.config["audio"]["music_volume"])
        self.sld_sfx = Slider(50, 450, 300, "Sound-Effekte",
                             value=self.config["audio"]["sfx_volume"])

        self.btn_back = Button(600, 500, 150, 50, "Zurück")
        self.btn_save_settings = Button(430, 500, 150, 50, "Speichern", COLOR_ACCENT)

    def run(self):
        """Haupt-Loop"""
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(60)

        pygame.quit()

    def handle_events(self):
        """Behandelt Events"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    if self.current_screen == "main":
                        self.running = False
                    else:
                        self.current_screen = "main"

            # Screen-spezifische Events
            if self.current_screen == "main":
                self._handle_main_events(event)
            elif self.current_screen == "settings":
                self._handle_settings_events(event)
            elif self.current_screen == "saves":
                self._handle_saves_events(event)

    def _handle_main_events(self, event):
        """Behandelt Main-Screen Events"""
        if self.btn_play.handle_event(event):
            self._launch_game()

        if self.btn_settings.handle_event(event):
            self.current_screen = "settings"

        if self.btn_saves.handle_event(event):
            self.current_screen = "saves"

        if self.btn_quit.handle_event(event):
            self.running = False

    def _handle_settings_events(self, event):
        """Behandelt Settings-Screen Events"""
        changed = False

        if self.chk_fullscreen.handle_event(event):
            self.config["graphics"]["fullscreen"] = self.chk_fullscreen.checked
            changed = True

        if self.chk_vsync.handle_event(event):
            self.config["graphics"]["vsync"] = self.chk_vsync.checked
            changed = True

        if self.chk_autosave.handle_event(event):
            self.config["gameplay"]["autosave"] = self.chk_autosave.checked
            changed = True

        if self.chk_tutorial.handle_event(event):
            self.config["gameplay"]["tutorial"] = self.chk_tutorial.checked
            changed = True

        if self.sld_master.handle_event(event):
            self.config["audio"]["master_volume"] = self.sld_master.value
            changed = True

        if self.sld_music.handle_event(event):
            self.config["audio"]["music_volume"] = self.sld_music.value
            changed = True

        if self.sld_sfx.handle_event(event):
            self.config["audio"]["sfx_volume"] = self.sld_sfx.value
            changed = True

        if self.btn_save_settings.handle_event(event):
            LauncherConfig.save(self.config)
            print("Einstellungen gespeichert!")

        if self.btn_back.handle_event(event):
            self.current_screen = "main"

    def _handle_saves_events(self, event):
        """Behandelt Saves-Screen Events"""
        if self.btn_back.handle_event(event):
            self.current_screen = "main"

    def update(self):
        """Aktualisiert Launcher"""
        pass

    def draw(self):
        """Zeichnet Launcher"""
        self.screen.fill(COLOR_BG)

        if self.current_screen == "main":
            self._draw_main_screen()
        elif self.current_screen == "settings":
            self._draw_settings_screen()
        elif self.current_screen == "saves":
            self._draw_saves_screen()

        pygame.display.flip()

    def _draw_main_screen(self):
        """Zeichnet Main-Screen"""
        # Title
        title = self.font_title.render("PFANDTYCOON", True, COLOR_ACCENT)
        title_rect = title.get_rect(center=(LAUNCHER_WIDTH // 2, 80))
        self.screen.blit(title, title_rect)

        subtitle = self.font_medium.render("Complete Edition v1.0", True, COLOR_TEXT)
        subtitle_rect = subtitle.get_rect(center=(LAUNCHER_WIDTH // 2, 130))
        self.screen.blit(subtitle, subtitle_rect)

        # Buttons
        self.btn_play.draw(self.screen, self.font_large)
        self.btn_settings.draw(self.screen, self.font_medium)
        self.btn_saves.draw(self.screen, self.font_medium)
        self.btn_quit.draw(self.screen, self.font_medium)

        # Version Info
        version_text = self.font_small.render(
            "Python Pygame Edition | 2024",
            True, COLOR_TEXT_DIM
        )
        self.screen.blit(version_text, (20, LAUNCHER_HEIGHT - 30))

    def _draw_settings_screen(self):
        """Zeichnet Settings-Screen"""
        # Title
        title = self.font_large.render("Einstellungen", True, COLOR_ACCENT)
        self.screen.blit(title, (50, 50))

        # Sections
        graphics_label = self.font_medium.render("Grafik", True, COLOR_TEXT)
        self.screen.blit(graphics_label, (50, 120))

        self.chk_fullscreen.draw(self.screen, self.font_small)
        self.chk_vsync.draw(self.screen, self.font_small)

        gameplay_label = self.font_medium.render("Gameplay", True, COLOR_TEXT)
        self.screen.blit(gameplay_label, (400, 120))

        self.chk_autosave.draw(self.screen, self.font_small)
        self.chk_tutorial.draw(self.screen, self.font_small)

        audio_label = self.font_medium.render("Audio", True, COLOR_TEXT)
        self.screen.blit(audio_label, (50, 300))

        self.sld_master.draw(self.screen, self.font_small)
        self.sld_music.draw(self.screen, self.font_small)
        self.sld_sfx.draw(self.screen, self.font_small)

        # Buttons
        self.btn_save_settings.draw(self.screen, self.font_medium)
        self.btn_back.draw(self.screen, self.font_medium)

    def _draw_saves_screen(self):
        """Zeichnet Saves-Screen"""
        # Title
        title = self.font_large.render("Speicherstände", True, COLOR_ACCENT)
        self.screen.blit(title, (50, 50))

        # Load saves
        saves = self._load_save_slots()

        y = 120
        for i, save_slot in enumerate(saves):
            # Slot Box
            slot_rect = pygame.Rect(50, y, LAUNCHER_WIDTH - 100, 60)
            pygame.draw.rect(self.screen, COLOR_PANEL, slot_rect, border_radius=8)
            pygame.draw.rect(self.screen, COLOR_ACCENT, slot_rect, 2, border_radius=8)

            # Slot Number
            slot_num = self.font_medium.render(f"Slot {i+1}", True, COLOR_ACCENT)
            self.screen.blit(slot_num, (70, y + 10))

            # Slot Info
            info = save_slot.get_info()
            info_text = self.font_small.render(info, True, COLOR_TEXT)
            self.screen.blit(info_text, (70, y + 35))

            y += 80

        self.btn_back.draw(self.screen, self.font_medium)

    def _load_save_slots(self) -> List[SaveSlot]:
        """Lädt Speicherstand-Slots"""
        slots = []
        for i in range(5):  # 5 Slots
            save_file = f"saves/save_{i}.json"
            if os.path.exists(save_file):
                try:
                    with open(save_file, 'r') as f:
                        data = json.load(f)
                    slots.append(SaveSlot(i, data))
                except:
                    slots.append(SaveSlot(i, None))
            else:
                slots.append(SaveSlot(i, None))
        return slots

    def _launch_game(self):
        """Startet das Spiel"""
        print("\n" + "=" * 60)
        print("Starte Pfandtycoon...")
        print("=" * 60)

        # Speichere Config
        LauncherConfig.save(self.config)

        # Schließe Launcher
        pygame.quit()

        # Starte Spiel
        try:
            import pfandtycoon_complete
            pfandtycoon_complete.main()
        except ImportError:
            print("FEHLER: pfandtycoon_complete.py nicht gefunden!")
            print("Stelle sicher dass die Datei im gleichen Verzeichnis ist.")
            sys.exit(1)
        except Exception as e:
            print(f"FEHLER beim Starten: {e}")
            import traceback
            traceback.print_exc()
            sys.exit(1)


def main():
    """Hauptfunktion"""
    try:
        launcher = GameLauncher()
        launcher.run()
    except KeyboardInterrupt:
        print("\nLauncher geschlossen.")
        pygame.quit()
        sys.exit(0)
    except Exception as e:
        print(f"FEHLER: {e}")
        import traceback
        traceback.print_exc()
        pygame.quit()
        sys.exit(1)


if __name__ == "__main__":
    main()
