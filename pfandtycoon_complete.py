#!/usr/bin/env python3
"""
Pfandtycoon - Complete Edition
Das vollständig integrierte Hauptspiel

Sammle Flaschen, baue Cannabis an, interagiere mit NPCs,
erlebe eine spannende Story und werde zum Pfand-Tycoon!

Version: 1.0.0
"""

import pygame
import sys
import os
from typing import Optional

# Füge src zum Python-Pfad hinzu
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.config import *
from src.game_controller import GameController, GameState
from src.game_integration import (
    SystemIntegrator, EventBridge, DataSynchronizer,
    BalanceManager, AchievementIntegration, TutorialIntegration
)
from src.ui.ui_manager import UIManager
from src.ui.menus import MainMenu, PauseMenu
from src.ui.hud import HUD
from src.ui.dialogs import DialogBox


class PfandtycoonComplete:
    """
    Hauptspiel-Klasse mit vollständiger Integration aller Systeme
    """

    def __init__(self):
        """Initialisiert das komplette Spiel"""
        # Pygame initialisieren
        pygame.init()
        pygame.mixer.init()

        # Display
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption(f"{TITLE} - Complete Edition v1.0")
        pygame.display.set_icon(self._create_icon())

        # Clock
        self.clock = pygame.time.Clock()

        # Fonts
        self.fonts = {
            "large": pygame.font.Font(None, FONT_SIZE_LARGE),
            "medium": pygame.font.Font(None, FONT_SIZE_MEDIUM),
            "small": pygame.font.Font(None, FONT_SIZE_SMALL),
            "tiny": pygame.font.Font(None, FONT_SIZE_TINY)
        }

        # Game Controller
        self.controller = GameController()
        self.controller.initialize_ui(self.screen)

        # Integration Systems
        self.integrator = SystemIntegrator(self.controller)
        self.balance_manager = BalanceManager(self.controller)
        self.achievement_integration = AchievementIntegration(self.controller)
        self.tutorial_integration = TutorialIntegration(self.controller)

        # UI Components
        self.main_menu = MainMenu(self.screen, self.fonts)
        self.pause_menu = PauseMenu(self.screen, self.fonts)
        self.hud = HUD(self.screen, self.fonts)
        self.dialog_box = DialogBox(self.screen, self.fonts)

        # Game State
        self.running = True
        self.show_tutorial = False

        # Performance
        self.frame_count = 0
        self.fps_display = True

    def _create_icon(self) -> pygame.Surface:
        """Erstellt ein einfaches Spiel-Icon"""
        icon = pygame.Surface((32, 32))
        icon.fill(COLOR_GREEN)
        pygame.draw.circle(icon, COLOR_GOLD, (16, 16), 12)
        return icon

    def run(self):
        """Haupt-Game-Loop"""
        print("=" * 60)
        print("PFANDTYCOON - COMPLETE EDITION")
        print("=" * 60)
        print("Drücke ESC für Pause | F1 für Hilfe | F5 für Quicksave")
        print("=" * 60)

        while self.running:
            # Delta Time
            dt = self.clock.tick(FPS) / 1000.0
            self.frame_count += 1

            # Events
            self.handle_events()

            # Update
            self.update(dt)

            # Draw
            self.draw()

            # FPS anzeigen
            if self.fps_display:
                pygame.display.set_caption(
                    f"{TITLE} - FPS: {int(self.clock.get_fps())}"
                )

        # Cleanup
        self.quit()

    def handle_events(self):
        """Behandelt alle Events"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            # Tastatur
            elif event.type == pygame.KEYDOWN:
                self._handle_keydown(event.key)

            # Maus
            elif event.type == pygame.MOUSEBUTTONDOWN:
                self._handle_mouse_click(event.pos, event.button)

            elif event.type == pygame.MOUSEMOTION:
                self._handle_mouse_motion(event.pos)

            # Delegate to current state
            if self.controller.game_state.current_state == GameState.MENU:
                self.main_menu.handle_event(event)

            elif self.controller.game_state.current_state == GameState.PAUSED:
                self.pause_menu.handle_event(event)

            elif self.controller.game_state.current_state == GameState.PLAYING:
                self.hud.handle_event(event)

    def _handle_keydown(self, key: int):
        """Behandelt Tastendruck"""
        # Global Shortcuts
        if key == pygame.K_ESCAPE:
            self._toggle_pause()

        elif key == pygame.K_F1:
            self._show_help()

        elif key == pygame.K_F5:
            self._quicksave()

        elif key == pygame.K_F9:
            self._quickload()

        elif key == pygame.K_F11:
            self._toggle_fullscreen()

        elif key == pygame.K_F12:
            self._take_screenshot()

        # Game-specific
        elif self.controller.game_state.current_state == GameState.PLAYING:
            if key == pygame.K_i:
                self._open_inventory()
            elif key == pygame.K_m:
                self._open_map()
            elif key == pygame.K_c:
                self._open_cannabis_menu()
            elif key == pygame.K_n:
                self._open_npc_menu()
            elif key == pygame.K_s:
                self._open_skills()
            elif key == pygame.K_t:
                self.show_tutorial = not self.show_tutorial

    def _handle_mouse_click(self, pos: tuple, button: int):
        """Behandelt Mausklick"""
        if button == 1:  # Left Click
            if self.controller.game_state.current_state == GameState.MENU:
                action = self.main_menu.handle_click(pos)
                self._handle_menu_action(action)

            elif self.controller.game_state.current_state == GameState.PAUSED:
                action = self.pause_menu.handle_click(pos)
                self._handle_pause_action(action)

            elif self.controller.game_state.current_state == GameState.PLAYING:
                self.hud.handle_click(pos)

    def _handle_mouse_motion(self, pos: tuple):
        """Behandelt Mausbewegung"""
        if self.controller.game_state.current_state == GameState.MENU:
            self.main_menu.handle_hover(pos)
        elif self.controller.game_state.current_state == GameState.PAUSED:
            self.pause_menu.handle_hover(pos)

    def _handle_menu_action(self, action: Optional[str]):
        """Behandelt Menü-Aktion"""
        if action == "new_game":
            self._start_new_game()
        elif action == "load_game":
            self._load_game()
        elif action == "settings":
            self._open_settings()
        elif action == "quit":
            self.running = False

    def _handle_pause_action(self, action: Optional[str]):
        """Behandelt Pause-Menü-Aktion"""
        if action == "resume":
            self.controller.game_state.change_state(GameState.PLAYING)
        elif action == "save":
            self.controller.save_game()
        elif action == "load":
            self._load_game()
        elif action == "settings":
            self._open_settings()
        elif action == "main_menu":
            self.controller.game_state.change_state(GameState.MENU)
        elif action == "quit":
            self.running = False

    def update(self, dt: float):
        """Aktualisiert das Spiel"""
        state = self.controller.game_state.current_state

        if state == GameState.PLAYING:
            # Controller Update
            self.controller.update(dt)

            # Integration Updates
            self._update_integrations()

            # Balance
            if self.frame_count % 600 == 0:  # Jede 10 Sekunden
                self.balance_manager.adjust_difficulty_dynamically()

            # Achievements
            if self.frame_count % 300 == 0:  # Jede 5 Sekunden
                new_achievements = self.achievement_integration.check_achievements()
                for achievement_id in new_achievements:
                    self._show_achievement(achievement_id)

            # Tutorial
            if self.show_tutorial:
                tutorial_step = self.tutorial_integration.update()
                if tutorial_step:
                    self._show_tutorial_step(tutorial_step)

            # HUD Update
            self.hud.update(dt, self.controller)

        elif state == GameState.MENU:
            self.main_menu.update(dt)

        elif state == GameState.PAUSED:
            self.pause_menu.update(dt)

    def _update_integrations(self):
        """Aktualisiert alle Integrationen"""
        # Bottle-Progression Integration
        # (wird in den einzelnen Aktionen aufgerufen)

        # Cannabis-Story Integration
        self.integrator.integrate_cannabis_with_story()

        # NPC-Event Integration
        self.integrator.integrate_npcs_with_events()

        # Progression-Integration
        self.integrator.integrate_progression_with_all()

        # Data Synchronization
        if self.controller.player:
            DataSynchronizer.sync_player_data(
                self.controller.player,
                self.controller.level_system,
                self.controller.skill_tree
            )

            if self.controller.cannabis_system.started:
                DataSynchronizer.sync_cannabis_with_police(
                    self.controller.cannabis_system,
                    self.controller.cannabis_system.police_system
                )

    def draw(self):
        """Zeichnet alles"""
        state = self.controller.game_state.current_state

        if state == GameState.MENU:
            self._draw_menu()

        elif state == GameState.PLAYING:
            self._draw_game()

        elif state == GameState.PAUSED:
            self._draw_paused()

        elif state == GameState.STORY:
            self._draw_story()

        elif state == GameState.CANNABIS:
            self._draw_cannabis()

        elif state == GameState.NPC_INTERACTION:
            self._draw_npc_interaction()

        # FPS Counter
        if self.fps_display:
            self._draw_fps()

        # Update Display
        pygame.display.flip()

    def _draw_menu(self):
        """Zeichnet Hauptmenü"""
        self.screen.fill(COLOR_DARK_GRAY)
        self.main_menu.draw()

        # Title
        title = self.fonts["large"].render("PFANDTYCOON", True, COLOR_GOLD)
        subtitle = self.fonts["medium"].render("Complete Edition", True, COLOR_WHITE)

        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, 100))
        subtitle_rect = subtitle.get_rect(center=(SCREEN_WIDTH // 2, 150))

        self.screen.blit(title, title_rect)
        self.screen.blit(subtitle, subtitle_rect)

    def _draw_game(self):
        """Zeichnet Spielbildschirm"""
        # Hintergrund (Himmel basierend auf Tageszeit)
        if self.controller.game_time.is_night():
            self.screen.fill(COLOR_NIGHT_SKY)
        else:
            self.screen.fill(COLOR_DAY_SKY)

        # HUD
        self.hud.draw(self.controller)

        # Messages
        self._draw_messages()

        # Tutorial
        if self.show_tutorial:
            self._draw_tutorial()

    def _draw_paused(self):
        """Zeichnet Pause-Bildschirm"""
        # Spiel im Hintergrund (leicht verdunkelt)
        self._draw_game()

        # Overlay
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(128)
        overlay.fill(COLOR_BLACK)
        self.screen.blit(overlay, (0, 0))

        # Pause Menu
        self.pause_menu.draw()

        # PAUSED Text
        text = self.fonts["large"].render("PAUSED", True, COLOR_GOLD)
        text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, 100))
        self.screen.blit(text, text_rect)

    def _draw_story(self):
        """Zeichnet Story-Bildschirm"""
        self.screen.fill(COLOR_BLACK)

        # Story Content
        if self.controller.story_engine.current_event:
            event = self.controller.story_engine.current_event
            self.dialog_box.draw(event.title, event.text)

    def _draw_cannabis(self):
        """Zeichnet Cannabis-Menü"""
        self.screen.fill(COLOR_DARK_GRAY)

        # Cannabis UI
        y = 50
        title = self.fonts["large"].render("Cannabis System", True, COLOR_GREEN)
        self.screen.blit(title, (50, y))

        y += 80

        # Status
        status = self.controller.cannabis_system.get_full_status()
        for line in status.split('\n')[:20]:  # Erste 20 Zeilen
            text = self.fonts["small"].render(line, True, COLOR_WHITE)
            self.screen.blit(text, (50, y))
            y += 25

    def _draw_npc_interaction(self):
        """Zeichnet NPC-Interaktion"""
        self.screen.fill(COLOR_DARK_GRAY)

        # NPC Dialog
        # TODO: Implementiere NPC Dialog-System
        text = self.fonts["medium"].render("NPC Interaction", True, COLOR_WHITE)
        self.screen.blit(text, (SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT // 2))

    def _draw_messages(self):
        """Zeichnet Nachrichten"""
        y = SCREEN_HEIGHT - 150
        for i, message in enumerate(self.controller.messages[-3:]):
            alpha = 255
            time_left = message.duration - (pygame.time.get_ticks() - message.creation_time)
            if time_left < 500:
                alpha = int((time_left / 500) * 255)

            text = self.fonts["medium"].render(message.text, True, message.color)
            text.set_alpha(alpha)
            self.screen.blit(text, (30, y + i * 35))

    def _draw_tutorial(self):
        """Zeichnet Tutorial"""
        step = self.tutorial_integration.tutorial_steps[
            self.tutorial_integration.current_step
        ]

        # Tutorial Box
        box_rect = pygame.Rect(
            SCREEN_WIDTH - 320, 20, 300, 150
        )

        pygame.draw.rect(self.screen, COLOR_DARK_GRAY, box_rect, border_radius=10)
        pygame.draw.rect(self.screen, COLOR_GOLD, box_rect, 3, border_radius=10)

        # Title
        title = self.fonts["medium"].render(step["title"], True, COLOR_GOLD)
        self.screen.blit(title, (box_rect.x + 10, box_rect.y + 10))

        # Text
        text = step["text"]
        words = text.split()
        lines = []
        current_line = ""

        for word in words:
            test_line = current_line + word + " "
            if self.fonts["small"].size(test_line)[0] < 280:
                current_line = test_line
            else:
                lines.append(current_line)
                current_line = word + " "
        lines.append(current_line)

        y = box_rect.y + 50
        for line in lines[:3]:  # Max 3 Zeilen
            text_surf = self.fonts["small"].render(line, True, COLOR_WHITE)
            self.screen.blit(text_surf, (box_rect.x + 10, y))
            y += 25

    def _draw_fps(self):
        """Zeichnet FPS"""
        fps_text = self.fonts["tiny"].render(
            f"FPS: {int(self.clock.get_fps())}",
            True, COLOR_WHITE
        )
        self.screen.blit(fps_text, (SCREEN_WIDTH - 80, 10))

    def _show_achievement(self, achievement_id: str):
        """Zeigt Achievement-Benachrichtigung"""
        achievement = self.achievement_integration.achievements.get(achievement_id)
        if achievement:
            self.controller.add_message(
                f"Achievement: {achievement['name']}!",
                COLOR_GOLD
            )

    def _show_tutorial_step(self, step: dict):
        """Zeigt Tutorial-Schritt"""
        # Wird in _draw_tutorial angezeigt
        pass

    def _toggle_pause(self):
        """Pausiert/Entpausiert das Spiel"""
        if self.controller.game_state.current_state == GameState.PLAYING:
            self.controller.game_state.change_state(GameState.PAUSED)
        elif self.controller.game_state.current_state == GameState.PAUSED:
            self.controller.game_state.change_state(GameState.PLAYING)

    def _show_help(self):
        """Zeigt Hilfe"""
        self.show_tutorial = not self.show_tutorial

    def _quicksave(self):
        """Quicksave"""
        if self.controller.game_state.current_state == GameState.PLAYING:
            success = self.controller.save_game(save_slot=99)  # Quicksave Slot
            if success:
                self.controller.add_message("Quicksave erfolgreich!", COLOR_GREEN)

    def _quickload(self):
        """Quickload"""
        success = self.controller.load_game(save_slot=99)
        if success:
            self.controller.add_message("Quickload erfolgreich!", COLOR_GREEN)

    def _toggle_fullscreen(self):
        """Wechselt Fullscreen-Modus"""
        pygame.display.toggle_fullscreen()

    def _take_screenshot(self):
        """Macht Screenshot"""
        from datetime import datetime
        filename = f"screenshot_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        pygame.image.save(self.screen, filename)
        self.controller.add_message(f"Screenshot: {filename}", COLOR_GREEN)

    def _start_new_game(self):
        """Startet neues Spiel"""
        self.controller.start_new_game()
        self.show_tutorial = True

    def _load_game(self):
        """Lädt Spiel"""
        success = self.controller.load_game()
        if not success:
            self.controller.add_message("Kein Speicherstand gefunden!", COLOR_RED)

    def _open_settings(self):
        """Öffnet Einstellungen"""
        # TODO: Implementiere Settings-Menü
        pass

    def _open_inventory(self):
        """Öffnet Inventar"""
        self.controller.game_state.change_state(GameState.INVENTORY)

    def _open_map(self):
        """Öffnet Karte"""
        # TODO: Implementiere Karte
        pass

    def _open_cannabis_menu(self):
        """Öffnet Cannabis-Menü"""
        if self.controller.cannabis_system.started:
            self.controller.game_state.change_state(GameState.CANNABIS)
        else:
            self.controller.add_message(
                "Cannabis-System noch nicht freigeschaltet!",
                COLOR_RED
            )

    def _open_npc_menu(self):
        """Öffnet NPC-Menü"""
        # TODO: Implementiere NPC-Menü
        pass

    def _open_skills(self):
        """Öffnet Skill-Menü"""
        # TODO: Implementiere Skill-Menü
        pass

    def quit(self):
        """Beendet das Spiel"""
        print("\n" + "=" * 60)
        print("SPIEL BEENDET")
        print("=" * 60)

        # Statistiken
        if self.controller.player:
            print("\nDeine Statistiken:")
            stats = self.controller.player.get_stats()
            for key, value in stats.items():
                print(f"  {key}: {value}")

        print("\nDanke fürs Spielen!")
        print("=" * 60)

        pygame.quit()
        sys.exit()


def main():
    """Hauptfunktion"""
    try:
        game = PfandtycoonComplete()
        game.run()
    except KeyboardInterrupt:
        print("\n\nSpiel durch Benutzer abgebrochen.")
        pygame.quit()
        sys.exit(0)
    except Exception as e:
        print(f"\nFEHLER: {e}")
        import traceback
        traceback.print_exc()
        pygame.quit()
        sys.exit(1)


if __name__ == "__main__":
    main()
