"""
UI-Manager für Pfandtycoon
Zentrale Verwaltung aller UI-Komponenten
"""

import pygame
from .styles import Colors, Fonts
from .hud import HUD, DebugOverlay
from .menus import (
    MainMenu, PauseMenu, InventoryMenu, ShopMenu,
    UpgradeMenu, StatsMenu, OptionsMenu
)
from .dialogs import (
    MessageDialog, ConfirmDialog, ConversationDialog,
    NotificationManager
)


class UIManager:
    """Zentrale UI-Verwaltung"""

    def __init__(self, screen):
        self.screen = screen
        self.screen_width = screen.get_width()
        self.screen_height = screen.get_height()

        # UI-Komponenten
        self.hud = HUD()
        self.debug_overlay = DebugOverlay()
        self.notification_manager = NotificationManager()

        # Menüs
        self.menus = {}
        self.active_menu = None

        # Dialoge
        self.dialogs = []
        self.active_dialog = None

        # State
        self.game_state = 'main_menu'  # 'main_menu', 'playing', 'paused'

        # Initialisiere Menüs
        self._init_menus()

    def _init_menus(self):
        """Initialisiere alle Menüs"""

        # Hauptmenü
        self.menus['main'] = MainMenu(
            on_new_game=self._on_new_game,
            on_load_game=self._on_load_game,
            on_options=lambda: self.show_menu('options'),
            on_credits=self._on_credits,
            on_quit=self._on_quit
        )

        # Pause-Menü
        self.menus['pause'] = PauseMenu(
            on_resume=self._on_resume,
            on_save=self._on_save_game,
            on_options=lambda: self.show_menu('options'),
            on_main_menu=self._on_main_menu
        )

        # Inventar
        self.menus['inventory'] = InventoryMenu(
            on_close=lambda: self.hide_menu('inventory')
        )

        # Shop
        self.menus['shop'] = ShopMenu(
            on_close=lambda: self.hide_menu('shop')
        )

        # Upgrades
        self.menus['upgrades'] = UpgradeMenu(
            on_close=lambda: self.hide_menu('upgrades')
        )

        # Statistiken
        self.menus['stats'] = StatsMenu(
            on_close=lambda: self.hide_menu('stats')
        )

        # Optionen
        self.menus['options'] = OptionsMenu(
            on_close=lambda: self.hide_menu('options')
        )

        # Zeige Hauptmenü beim Start
        self.show_menu('main')

    def show_menu(self, menu_name):
        """Zeige Menü"""
        if menu_name in self.menus:
            # Verstecke aktuelles Menü
            if self.active_menu:
                self.menus[self.active_menu].hide()

            # Zeige neues Menü
            self.menus[menu_name].show()
            self.active_menu = menu_name

    def hide_menu(self, menu_name=None):
        """Verstecke Menü"""
        if menu_name is None:
            menu_name = self.active_menu

        if menu_name and menu_name in self.menus:
            self.menus[menu_name].hide()
            if self.active_menu == menu_name:
                self.active_menu = None

    def toggle_menu(self, menu_name):
        """Toggle Menü"""
        if menu_name in self.menus:
            if self.active_menu == menu_name:
                self.hide_menu(menu_name)
            else:
                self.show_menu(menu_name)

    def show_dialog(self, dialog):
        """Zeige Dialog"""
        dialog.show()
        self.dialogs.append(dialog)
        self.active_dialog = dialog

    def close_active_dialog(self):
        """Schließe aktiven Dialog"""
        if self.active_dialog:
            self.active_dialog.close()
            if self.active_dialog in self.dialogs:
                self.dialogs.remove(self.active_dialog)
            self.active_dialog = None

    def show_message(self, title, message, buttons=None):
        """Zeige Nachricht-Dialog"""
        dialog = MessageDialog(title, message, buttons)
        self.show_dialog(dialog)
        return dialog

    def show_confirm(self, title, message, on_confirm=None, on_cancel=None):
        """Zeige Bestätigungs-Dialog"""
        dialog = ConfirmDialog(title, message, on_confirm, on_cancel)
        self.show_dialog(dialog)
        return dialog

    def show_conversation(self, npc_name, dialogue_text, choices=None):
        """Zeige Konversations-Dialog"""
        dialog = ConversationDialog(npc_name, dialogue_text, choices)
        self.show_dialog(dialog)
        return dialog

    def notify(self, message, duration=3000, notification_type='info'):
        """Zeige Notification"""
        self.notification_manager.add(message, duration, notification_type)

    def update(self, events, dt):
        """Update UI"""

        # Handle ESC-Key für Pause-Menü
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self._handle_escape()
                elif event.key == pygame.K_F3:
                    self.debug_overlay.toggle()
                elif event.key == pygame.K_i and self.game_state == 'playing':
                    self.toggle_menu('inventory')
                elif event.key == pygame.K_TAB and self.game_state == 'playing':
                    self.toggle_menu('stats')

        # Update aktiven Dialog
        if self.active_dialog:
            self.active_dialog.update(events)
            # Automatisch schließen wenn inaktiv
            if not self.active_dialog.active:
                self.close_active_dialog()

        # Update aktives Menü
        if self.active_menu:
            self.menus[self.active_menu].update(events)

        # Update HUD (nur im Spiel)
        if self.game_state == 'playing':
            self.hud.update(events)

        # Update Notifications
        self.notification_manager.update()

    def draw(self):
        """Zeichne UI"""

        # HUD (nur im Spiel und nicht pausiert)
        if self.game_state == 'playing' and self.active_menu != 'pause':
            self.hud.draw(self.screen)

        # Aktives Menü
        if self.active_menu:
            self.menus[self.active_menu].draw(self.screen)

        # Dialoge
        for dialog in self.dialogs:
            dialog.draw(self.screen)

        # Notifications (immer oben)
        self.notification_manager.draw(self.screen)

        # Debug-Overlay
        self.debug_overlay.draw(self.screen)

    def _handle_escape(self):
        """Handle ESC-Taste"""
        # Schließe Dialog falls offen
        if self.active_dialog:
            self.close_active_dialog()
            return

        # Toggle Pause-Menü falls im Spiel
        if self.game_state == 'playing':
            if self.active_menu == 'pause':
                self._on_resume()
            elif self.active_menu:
                # Schließe anderes Menü
                self.hide_menu()
            else:
                # Öffne Pause-Menü
                self.toggle_pause()

    def toggle_pause(self):
        """Toggle Pause-Menü"""
        if self.game_state == 'playing':
            self.toggle_menu('pause')

    # Game State Callbacks
    def _on_new_game(self):
        """Neues Spiel starten"""
        self.hide_menu('main')
        self.game_state = 'playing'
        self.hud.show()
        self.notify("Willkommen beim Pfandtycoon!", 4000, 'success')
        # Hier Game-Start-Logik

    def _on_load_game(self):
        """Spiel laden"""
        self.show_message("Laden", "Lade-Funktion noch nicht implementiert", ["OK"])

    def _on_save_game(self):
        """Spiel speichern"""
        self.notify("Spiel gespeichert!", 2000, 'success')
        # Hier Save-Logik

    def _on_resume(self):
        """Spiel fortsetzen"""
        self.hide_menu('pause')

    def _on_main_menu(self):
        """Zurück zum Hauptmenü"""
        def confirm_action():
            self.hide_menu('pause')
            self.game_state = 'main_menu'
            self.hud.hide()
            self.show_menu('main')

        self.show_confirm(
            "Hauptmenü",
            "Möchtest du wirklich zum Hauptmenü zurückkehren?\n(Nicht gespeicherte Fortschritte gehen verloren)",
            on_confirm=confirm_action
        )

    def _on_credits(self):
        """Credits anzeigen"""
        credits_text = (
            "PFANDTYCOON\n\n"
            "Ein Spiel über das Sammeln von Pfandflaschen\n\n"
            "Entwickelt mit Python & Pygame\n\n"
            "Version 0.1.0 Alpha"
        )
        self.show_message("Credits", credits_text, ["Zurück"])

    def _on_quit(self):
        """Spiel beenden"""
        def confirm_quit():
            pygame.event.post(pygame.event.Event(pygame.QUIT))

        self.show_confirm(
            "Beenden",
            "Möchtest du das Spiel wirklich beenden?",
            on_confirm=confirm_quit
        )

    # HUD Update-Funktionen
    def update_hud_money(self, amount):
        """Update HUD Geld"""
        self.hud.update_money(amount)

    def update_hud_energy(self, energy, max_energy=None):
        """Update HUD Energie"""
        self.hud.update_energy(energy, max_energy)

    def update_hud_time(self, hours, minutes, day=None):
        """Update HUD Zeit"""
        self.hud.update_time(hours, minutes, day)

    def update_hud_inventory(self, items):
        """Update HUD Inventar"""
        self.hud.update_inventory(items)

    def update_hud_quest(self, quest_text):
        """Update HUD Quest"""
        self.hud.update_quest(quest_text)

    # Inventar-Menü Funktionen
    def set_inventory_items(self, items):
        """Setze Inventar-Items"""
        self.menus['inventory'].set_items(items)

    def update_inventory_stats(self, capacity, max_capacity, total_value):
        """Update Inventar-Stats"""
        self.menus['inventory'].update_stats(capacity, max_capacity, total_value)

    # Shop-Menü Funktionen
    def set_shop_items(self, items):
        """Setze Shop-Items"""
        self.menus['shop'].set_shop_items(items)

    def set_player_money(self, money):
        """Setze Spieler-Geld für Shop"""
        self.menus['shop'].set_player_money(money)
        self.menus['upgrades'].set_player_money(money)

    # Upgrade-Menü Funktionen
    def set_upgrades(self, upgrades):
        """Setze verfügbare Upgrades"""
        self.menus['upgrades'].set_upgrades(upgrades)

    # Stats-Menü Funktionen
    def update_stats(self, stats):
        """Update Spieler-Statistiken"""
        self.menus['stats'].update_stats(stats)

    # Debug-Funktionen
    def update_debug_fps(self, fps):
        """Update Debug-FPS"""
        self.debug_overlay.update_fps(fps)

    def add_debug_info(self, key, value):
        """Füge Debug-Info hinzu"""
        self.debug_overlay.add_info(key, value)

    # Utility
    def is_menu_active(self):
        """Prüfe ob ein Menü aktiv ist"""
        return self.active_menu is not None

    def is_dialog_active(self):
        """Prüfe ob ein Dialog aktiv ist"""
        return self.active_dialog is not None

    def is_ui_blocking(self):
        """Prüfe ob UI Game-Input blockiert"""
        return self.is_menu_active() or self.is_dialog_active()

    def get_game_state(self):
        """Hole aktuellen Game State"""
        return self.game_state

    def set_game_state(self, state):
        """Setze Game State"""
        self.game_state = state

        if state == 'playing':
            self.hud.show()
        elif state == 'main_menu':
            self.hud.hide()
            self.show_menu('main')
