"""
Menü-Screens für Pfandtycoon
Hauptmenü, Inventar, Shop, Upgrades, Statistiken, Pause-Menü
"""

import pygame
from .styles import Colors, Fonts, UIStyle
from .widgets import Button, Label, ScrollableList, ProgressBar, Checkbox, Slider
from .dialogs import ItemDetailsDialog


class Menu:
    """Basis-Menü-Klasse"""

    def __init__(self):
        self.active = False
        self.widgets = []
        self.screen_width = pygame.display.get_surface().get_width()
        self.screen_height = pygame.display.get_surface().get_height()

    def show(self):
        """Zeige Menü"""
        self.active = True

    def hide(self):
        """Verstecke Menü"""
        self.active = False

    def toggle(self):
        """Toggle Menü"""
        self.active = not self.active

    def update(self, events):
        """Update Menü"""
        if not self.active:
            return

        for widget in self.widgets:
            widget.update(events)

    def draw(self, surface):
        """Zeichne Menü"""
        if not self.active:
            return


class MainMenu(Menu):
    """Hauptmenü"""

    def __init__(self, on_new_game=None, on_load_game=None, on_options=None,
                 on_credits=None, on_quit=None):
        super().__init__()

        # Titel
        title_y = 150
        self.title_text = "PFANDTYCOON"
        self.subtitle_text = "Vom Tellerwäscher zum Pfand-Millionär"

        # Buttons
        button_width = 300
        button_height = 50
        button_spacing = 20
        start_y = 300

        buttons_data = [
            ("Neues Spiel", on_new_game),
            ("Spiel Laden", on_load_game),
            ("Optionen", on_options),
            ("Credits", on_credits),
            ("Beenden", on_quit)
        ]

        for i, (text, callback) in enumerate(buttons_data):
            button_rect = pygame.Rect(
                self.screen_width // 2 - button_width // 2,
                start_y + i * (button_height + button_spacing),
                button_width,
                button_height
            )
            button = Button(button_rect, text, callback)
            self.widgets.append(button)

    def draw(self, surface):
        """Zeichne Hauptmenü"""
        if not self.active:
            return

        # Dunkler Hintergrund
        surface.fill(Colors.BACKGROUND_DARK)

        # Titel
        title_surf = Fonts.TITLE.render(self.title_text, True, Colors.TEXT_HIGHLIGHT)
        title_rect = title_surf.get_rect(center=(self.screen_width // 2, 150))
        surface.blit(title_surf, title_rect)

        # Untertitel
        subtitle_surf = Fonts.MEDIUM.render(self.subtitle_text, True, Colors.TEXT_SECONDARY)
        subtitle_rect = subtitle_surf.get_rect(center=(self.screen_width // 2, 200))
        surface.blit(subtitle_surf, subtitle_rect)

        # Version
        version_surf = Fonts.SMALL.render("v0.1.0 Alpha", True, Colors.TEXT_DISABLED)
        version_rect = version_surf.get_rect(bottomright=(self.screen_width - 20, self.screen_height - 10))
        surface.blit(version_surf, version_rect)

        # Widgets
        for widget in self.widgets:
            widget.draw(surface)


class PauseMenu(Menu):
    """Pause-Menü"""

    def __init__(self, on_resume=None, on_save=None, on_options=None, on_main_menu=None):
        super().__init__()

        # Panel
        panel_width = 400
        panel_height = 450
        self.panel_rect = pygame.Rect(
            self.screen_width // 2 - panel_width // 2,
            self.screen_height // 2 - panel_height // 2,
            panel_width,
            panel_height
        )

        # Buttons
        button_width = 300
        button_height = 50
        button_spacing = 15
        start_y = self.panel_rect.y + 100

        buttons_data = [
            ("Weiterspielen", on_resume, 'success'),
            ("Speichern", on_save, 'normal'),
            ("Optionen", on_options, 'normal'),
            ("Hauptmenü", on_main_menu, 'danger')
        ]

        for i, (text, callback, style) in enumerate(buttons_data):
            button_rect = pygame.Rect(
                self.panel_rect.centerx - button_width // 2,
                start_y + i * (button_height + button_spacing),
                button_width,
                button_height
            )
            button = Button(button_rect, text, callback, style=style)
            self.widgets.append(button)

    def draw(self, surface):
        """Zeichne Pause-Menü"""
        if not self.active:
            return

        # Overlay
        overlay = pygame.Surface(surface.get_size(), pygame.SRCALPHA)
        overlay.fill(Colors.OVERLAY)
        surface.blit(overlay, (0, 0))

        # Panel
        UIStyle.draw_panel(surface, self.panel_rect, with_border=True, with_shadow=True)

        # Header
        header_rect = pygame.Rect(
            self.panel_rect.x,
            self.panel_rect.y,
            self.panel_rect.width,
            60
        )
        UIStyle.draw_header(surface, header_rect, "PAUSE")

        # Widgets
        for widget in self.widgets:
            widget.draw(surface)


class InventoryMenu(Menu):
    """Inventar-Menü"""

    def __init__(self, on_close=None):
        super().__init__()

        # Panel
        panel_width = 700
        panel_height = 600
        self.panel_rect = pygame.Rect(
            self.screen_width // 2 - panel_width // 2,
            self.screen_height // 2 - panel_height // 2,
            panel_width,
            panel_height
        )

        # Item-Liste
        list_rect = pygame.Rect(
            self.panel_rect.x + 20,
            self.panel_rect.y + 80,
            300,
            panel_height - 140
        )
        self.item_list = ScrollableList(
            list_rect,
            items=[],
            callback=self._on_item_selected
        )
        self.widgets.append(self.item_list)

        # Details-Bereich
        self.details_rect = pygame.Rect(
            self.panel_rect.x + 340,
            self.panel_rect.y + 80,
            340,
            panel_height - 140
        )

        # Ausgewähltes Item
        self.selected_item = None
        self.item_dialog = None

        # Buttons
        button_width = 150
        button_y = self.panel_rect.bottom - 60

        use_button_rect = pygame.Rect(
            self.panel_rect.x + 340,
            button_y,
            button_width,
            40
        )
        self.use_button = Button(use_button_rect, "Benutzen", self._on_use_item)
        self.widgets.append(self.use_button)

        drop_button_rect = pygame.Rect(
            self.panel_rect.x + 340 + button_width + 10,
            button_y,
            button_width,
            40
        )
        self.drop_button = Button(drop_button_rect, "Ablegen", self._on_drop_item, style='danger')
        self.widgets.append(self.drop_button)

        # Schließen-Button
        close_button_rect = pygame.Rect(
            self.panel_rect.right - 120,
            self.panel_rect.y + 15,
            100,
            35
        )
        self.close_button = Button(close_button_rect, "Schließen", on_close or self.hide)
        self.widgets.append(self.close_button)

        # Stats
        self.inventory_stats = {
            'capacity': 0,
            'max_capacity': 20,
            'total_value': 0.0
        }

    def set_items(self, items):
        """Setze Inventar-Items"""
        self.item_list.clear()
        for item in items:
            self.item_list.add_item(item)

    def update_stats(self, capacity, max_capacity, total_value):
        """Update Inventar-Stats"""
        self.inventory_stats['capacity'] = capacity
        self.inventory_stats['max_capacity'] = max_capacity
        self.inventory_stats['total_value'] = total_value

    def _on_item_selected(self, item, index):
        """Item wurde ausgewählt"""
        self.selected_item = item

    def _on_use_item(self):
        """Item benutzen"""
        if self.selected_item:
            # Hier Item-Use-Logik
            pass

    def _on_drop_item(self):
        """Item ablegen"""
        if self.selected_item:
            # Hier Drop-Logik
            pass

    def draw(self, surface):
        """Zeichne Inventar-Menü"""
        if not self.active:
            return

        # Overlay
        overlay = pygame.Surface(surface.get_size(), pygame.SRCALPHA)
        overlay.fill(Colors.OVERLAY)
        surface.blit(overlay, (0, 0))

        # Panel
        UIStyle.draw_panel(surface, self.panel_rect, with_border=True, with_shadow=True)

        # Header
        header_rect = pygame.Rect(
            self.panel_rect.x,
            self.panel_rect.y,
            self.panel_rect.width,
            60
        )
        UIStyle.draw_header(surface, header_rect, "INVENTAR")

        # Kapazitäts-Anzeige
        capacity_text = f"{self.inventory_stats['capacity']}/{self.inventory_stats['max_capacity']} Items"
        capacity_surf = Fonts.SMALL.render(capacity_text, True, Colors.TEXT_SECONDARY)
        surface.blit(capacity_surf, (self.panel_rect.x + 20, self.panel_rect.y + 65))

        # Gesamtwert
        value_text = f"Wert: {UIStyle.format_money(self.inventory_stats['total_value'])}"
        value_surf = Fonts.SMALL.render(value_text, True, Colors.MONEY_COLOR)
        surface.blit(value_surf, (self.panel_rect.x + 200, self.panel_rect.y + 65))

        # Details-Bereich
        pygame.draw.rect(surface, Colors.BACKGROUND_LIGHT, self.details_rect)
        pygame.draw.rect(surface, Colors.PANEL_BORDER, self.details_rect, 2)

        if self.selected_item:
            self._draw_item_details(surface)
        else:
            # Placeholder
            placeholder = Fonts.MAIN.render("Kein Item ausgewählt", True, Colors.TEXT_DISABLED)
            placeholder_rect = placeholder.get_rect(center=self.details_rect.center)
            surface.blit(placeholder, placeholder_rect)

        # Widgets
        for widget in self.widgets:
            widget.draw(surface)

    def _draw_item_details(self, surface):
        """Zeichne Item-Details"""
        item = self.selected_item
        x = self.details_rect.x + 20
        y = self.details_rect.y + 20

        # Item-Name
        name = item if isinstance(item, str) else item.get('name', 'Item')
        name_surf = Fonts.LARGE.render(name, True, Colors.TEXT_PRIMARY)
        surface.blit(name_surf, (x, y))
        y += 40

        # Details (wenn dict)
        if isinstance(item, dict):
            details = [
                ("Kategorie", item.get('category', 'Unbekannt')),
                ("Wert", UIStyle.format_money(item.get('value', 0))),
                ("Pfand", UIStyle.format_money(item.get('deposit', 0))),
            ]

            for label, value in details:
                label_surf = Fonts.SMALL.render(f"{label}:", True, Colors.TEXT_SECONDARY)
                surface.blit(label_surf, (x, y))

                value_surf = Fonts.SMALL.render(str(value), True, Colors.TEXT_PRIMARY)
                surface.blit(value_surf, (x + 100, y))
                y += 25


class ShopMenu(Menu):
    """Shop-Interface"""

    def __init__(self, on_close=None):
        super().__init__()

        # Panel
        panel_width = 800
        panel_height = 600
        self.panel_rect = pygame.Rect(
            self.screen_width // 2 - panel_width // 2,
            self.screen_height // 2 - panel_height // 2,
            panel_width,
            panel_height
        )

        # Tabs
        self.current_tab = 'buy'  # 'buy' oder 'sell'

        # Buy-Tab Button
        buy_tab_rect = pygame.Rect(
            self.panel_rect.x + 20,
            self.panel_rect.y + 70,
            150,
            40
        )
        self.buy_tab_button = Button(buy_tab_rect, "Kaufen", lambda: self._switch_tab('buy'))
        self.widgets.append(self.buy_tab_button)

        # Sell-Tab Button
        sell_tab_rect = pygame.Rect(
            self.panel_rect.x + 180,
            self.panel_rect.y + 70,
            150,
            40
        )
        self.sell_tab_button = Button(sell_tab_rect, "Verkaufen", lambda: self._switch_tab('sell'))
        self.widgets.append(self.sell_tab_button)

        # Item-Liste
        list_rect = pygame.Rect(
            self.panel_rect.x + 20,
            self.panel_rect.y + 120,
            350,
            panel_height - 180
        )
        self.item_list = ScrollableList(list_rect, items=[], callback=self._on_item_selected)
        self.widgets.append(self.item_list)

        # Details-Bereich
        self.details_rect = pygame.Rect(
            self.panel_rect.x + 390,
            self.panel_rect.y + 120,
            390,
            panel_height - 240
        )

        # Ausgewähltes Item
        self.selected_item = None

        # Kauf/Verkauf-Button
        action_button_rect = pygame.Rect(
            self.panel_rect.x + 390,
            self.panel_rect.bottom - 100,
            390,
            50
        )
        self.action_button = Button(action_button_rect, "Kaufen", self._on_action)
        self.widgets.append(self.action_button)

        # Schließen-Button
        close_button_rect = pygame.Rect(
            self.panel_rect.right - 120,
            self.panel_rect.y + 15,
            100,
            35
        )
        self.close_button = Button(close_button_rect, "Schließen", on_close or self.hide)
        self.widgets.append(self.close_button)

        # Player Money
        self.player_money = 0.0

    def set_shop_items(self, items):
        """Setze Shop-Items"""
        self.item_list.clear()
        for item in items:
            self.item_list.add_item(item)

    def set_player_money(self, money):
        """Setze Spieler-Geld"""
        self.player_money = money

    def _switch_tab(self, tab):
        """Wechsle Tab"""
        self.current_tab = tab
        self.action_button.text = "Kaufen" if tab == 'buy' else "Verkaufen"
        self.selected_item = None

    def _on_item_selected(self, item, index):
        """Item ausgewählt"""
        self.selected_item = item

    def _on_action(self):
        """Kaufen/Verkaufen"""
        if self.selected_item:
            # Hier Shop-Logik
            pass

    def draw(self, surface):
        """Zeichne Shop-Menü"""
        if not self.active:
            return

        # Overlay
        overlay = pygame.Surface(surface.get_size(), pygame.SRCALPHA)
        overlay.fill(Colors.OVERLAY)
        surface.blit(overlay, (0, 0))

        # Panel
        UIStyle.draw_panel(surface, self.panel_rect, with_border=True, with_shadow=True)

        # Header
        header_rect = pygame.Rect(
            self.panel_rect.x,
            self.panel_rect.y,
            self.panel_rect.width,
            60
        )
        UIStyle.draw_header(surface, header_rect, "SHOP")

        # Player Money
        money_text = f"Geld: {UIStyle.format_money(self.player_money)}"
        money_surf = Fonts.MEDIUM.render(money_text, True, Colors.MONEY_COLOR)
        surface.blit(money_surf, (self.panel_rect.right - 250, self.panel_rect.y + 75))

        # Details-Bereich
        pygame.draw.rect(surface, Colors.BACKGROUND_LIGHT, self.details_rect)
        pygame.draw.rect(surface, Colors.PANEL_BORDER, self.details_rect, 2)

        if self.selected_item:
            self._draw_item_details(surface)
        else:
            placeholder = Fonts.MAIN.render("Kein Item ausgewählt", True, Colors.TEXT_DISABLED)
            placeholder_rect = placeholder.get_rect(center=self.details_rect.center)
            surface.blit(placeholder, placeholder_rect)

        # Widgets
        for widget in self.widgets:
            widget.draw(surface)

        # Tab-Highlighting
        if self.current_tab == 'buy':
            pygame.draw.rect(surface, Colors.SUCCESS, self.buy_tab_button.rect, 3,
                           border_radius=UIStyle.CORNER_RADIUS_SMALL)
        else:
            pygame.draw.rect(surface, Colors.SUCCESS, self.sell_tab_button.rect, 3,
                           border_radius=UIStyle.CORNER_RADIUS_SMALL)

    def _draw_item_details(self, surface):
        """Zeichne Item-Details"""
        item = self.selected_item
        x = self.details_rect.x + 20
        y = self.details_rect.y + 20

        # Item-Name
        name = item if isinstance(item, str) else item.get('name', 'Item')
        name_surf = Fonts.LARGE.render(name, True, Colors.TEXT_PRIMARY)
        surface.blit(name_surf, (x, y))
        y += 40

        if isinstance(item, dict):
            price = item.get('price', 0)
            price_text = f"Preis: {UIStyle.format_money(price)}"
            price_surf = Fonts.MEDIUM.render(price_text, True, Colors.MONEY_COLOR)
            surface.blit(price_surf, (x, y))


class UpgradeMenu(Menu):
    """Upgrade-Menü"""

    def __init__(self, on_close=None):
        super().__init__()

        # Panel
        panel_width = 700
        panel_height = 600
        self.panel_rect = pygame.Rect(
            self.screen_width // 2 - panel_width // 2,
            self.screen_height // 2 - panel_height // 2,
            panel_width,
            panel_height
        )

        # Upgrade-Liste
        list_rect = pygame.Rect(
            self.panel_rect.x + 20,
            self.panel_rect.y + 80,
            660,
            panel_height - 140
        )
        self.upgrade_list = ScrollableList(list_rect, items=[], callback=self._on_upgrade_selected)
        self.widgets.append(self.upgrade_list)

        # Schließen-Button
        close_button_rect = pygame.Rect(
            self.panel_rect.right - 120,
            self.panel_rect.y + 15,
            100,
            35
        )
        self.close_button = Button(close_button_rect, "Schließen", on_close or self.hide)
        self.widgets.append(self.close_button)

        self.upgrades = []
        self.player_money = 0.0

    def set_upgrades(self, upgrades):
        """Setze verfügbare Upgrades"""
        self.upgrades = upgrades
        self.upgrade_list.clear()
        for upgrade in upgrades:
            self.upgrade_list.add_item(upgrade)

    def set_player_money(self, money):
        """Setze Spieler-Geld"""
        self.player_money = money

    def _on_upgrade_selected(self, upgrade, index):
        """Upgrade ausgewählt"""
        # Hier Upgrade kaufen
        pass

    def draw(self, surface):
        """Zeichne Upgrade-Menü"""
        if not self.active:
            return

        # Overlay
        overlay = pygame.Surface(surface.get_size(), pygame.SRCALPHA)
        overlay.fill(Colors.OVERLAY)
        surface.blit(overlay, (0, 0))

        # Panel
        UIStyle.draw_panel(surface, self.panel_rect, with_border=True, with_shadow=True)

        # Header
        header_rect = pygame.Rect(
            self.panel_rect.x,
            self.panel_rect.y,
            self.panel_rect.width,
            60
        )
        UIStyle.draw_header(surface, header_rect, "UPGRADES")

        # Widgets
        for widget in self.widgets:
            widget.draw(surface)


class StatsMenu(Menu):
    """Statistiken-Menü"""

    def __init__(self, on_close=None):
        super().__init__()

        # Panel
        panel_width = 700
        panel_height = 600
        self.panel_rect = pygame.Rect(
            self.screen_width // 2 - panel_width // 2,
            self.screen_height // 2 - panel_height // 2,
            panel_width,
            panel_height
        )

        # Schließen-Button
        close_button_rect = pygame.Rect(
            self.panel_rect.right - 120,
            self.panel_rect.y + 15,
            100,
            35
        )
        self.close_button = Button(close_button_rect, "Schließen", on_close or self.hide)
        self.widgets.append(self.close_button)

        # Stats-Daten
        self.stats = {
            'spielzeit': '0h 0m',
            'gesammeltes_pfand': 0,
            'verdientes_geld': 0.0,
            'verkaufte_items': 0,
            'achievements': 0
        }

    def update_stats(self, stats):
        """Update Statistiken"""
        self.stats.update(stats)

    def draw(self, surface):
        """Zeichne Statistiken-Menü"""
        if not self.active:
            return

        # Overlay
        overlay = pygame.Surface(surface.get_size(), pygame.SRCALPHA)
        overlay.fill(Colors.OVERLAY)
        surface.blit(overlay, (0, 0))

        # Panel
        UIStyle.draw_panel(surface, self.panel_rect, with_border=True, with_shadow=True)

        # Header
        header_rect = pygame.Rect(
            self.panel_rect.x,
            self.panel_rect.y,
            self.panel_rect.width,
            60
        )
        UIStyle.draw_header(surface, header_rect, "STATISTIKEN")

        # Stats anzeigen
        x = self.panel_rect.x + 50
        y = self.panel_rect.y + 100

        stat_labels = [
            ("Spielzeit", self.stats['spielzeit']),
            ("Gesammeltes Pfand", f"{self.stats['gesammeltes_pfand']} Flaschen"),
            ("Verdientes Geld", UIStyle.format_money(self.stats['verdientes_geld'])),
            ("Verkaufte Items", str(self.stats['verkaufte_items'])),
            ("Achievements", f"{self.stats['achievements']}/20")
        ]

        for label, value in stat_labels:
            # Label
            label_surf = Fonts.MEDIUM.render(f"{label}:", True, Colors.TEXT_SECONDARY)
            surface.blit(label_surf, (x, y))

            # Value
            value_surf = Fonts.MEDIUM.render(str(value), True, Colors.TEXT_PRIMARY)
            surface.blit(value_surf, (x + 300, y))

            y += 50

        # Widgets
        for widget in self.widgets:
            widget.draw(surface)


class OptionsMenu(Menu):
    """Optionen-Menü"""

    def __init__(self, on_close=None):
        super().__init__()

        # Panel
        panel_width = 600
        panel_height = 500
        self.panel_rect = pygame.Rect(
            self.screen_width // 2 - panel_width // 2,
            self.screen_height // 2 - panel_height // 2,
            panel_width,
            panel_height
        )

        y_offset = 100

        # Volume-Slider
        volume_label_rect = pygame.Rect(
            self.panel_rect.x + 50,
            self.panel_rect.y + y_offset,
            200,
            30
        )
        self.widgets.append(Label(volume_label_rect, "Lautstärke", font=Fonts.MEDIUM))

        volume_slider_rect = pygame.Rect(
            self.panel_rect.x + 250,
            self.panel_rect.y + y_offset,
            300,
            30
        )
        self.volume_slider = Slider(volume_slider_rect, value=0.5, callback=self._on_volume_change)
        self.widgets.append(self.volume_slider)

        y_offset += 60

        # Fullscreen-Checkbox
        fullscreen_rect = pygame.Rect(
            self.panel_rect.x + 50,
            self.panel_rect.y + y_offset,
            300,
            30
        )
        self.fullscreen_checkbox = Checkbox(fullscreen_rect, "Vollbild", callback=self._on_fullscreen_toggle)
        self.widgets.append(self.fullscreen_checkbox)

        # Schließen-Button
        close_button_rect = pygame.Rect(
            self.panel_rect.centerx - 75,
            self.panel_rect.bottom - 80,
            150,
            50
        )
        self.close_button = Button(close_button_rect, "Schließen", on_close or self.hide)
        self.widgets.append(self.close_button)

    def _on_volume_change(self, value):
        """Volume geändert"""
        # Hier Volume setzen
        pass

    def _on_fullscreen_toggle(self, checked):
        """Fullscreen toggle"""
        # Hier Fullscreen setzen
        pass

    def draw(self, surface):
        """Zeichne Optionen-Menü"""
        if not self.active:
            return

        # Overlay
        overlay = pygame.Surface(surface.get_size(), pygame.SRCALPHA)
        overlay.fill(Colors.OVERLAY)
        surface.blit(overlay, (0, 0))

        # Panel
        UIStyle.draw_panel(surface, self.panel_rect, with_border=True, with_shadow=True)

        # Header
        header_rect = pygame.Rect(
            self.panel_rect.x,
            self.panel_rect.y,
            self.panel_rect.width,
            60
        )
        UIStyle.draw_header(surface, header_rect, "OPTIONEN")

        # Widgets
        for widget in self.widgets:
            widget.draw(surface)
