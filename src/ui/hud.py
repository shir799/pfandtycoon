"""
HUD (Heads-Up Display) für Pfandtycoon
Anzeige von Geld, Energie, Zeit, Inventar während des Spiels
"""

import pygame
from .styles import Colors, Fonts, UIStyle
from .widgets import ProgressBar, Label


class HUD:
    """Haupt-HUD-Klasse"""

    def __init__(self):
        self.visible = True

        # Screen-Größe
        screen = pygame.display.get_surface()
        self.screen_width = screen.get_width()
        self.screen_height = screen.get_height()

        # HUD-Komponenten
        self._create_components()

    def _create_components(self):
        """Erstelle HUD-Komponenten"""

        # Obere Leiste - Stats
        top_bar_height = 60
        self.top_bar_rect = pygame.Rect(0, 0, self.screen_width, top_bar_height)

        # Geld-Anzeige (links oben)
        money_x = 20
        money_y = 15
        self.money_icon_rect = pygame.Rect(money_x, money_y, 30, 30)
        self.money_label = Label(
            pygame.Rect(money_x + 40, money_y, 200, 30),
            "0.00 €",
            font=Fonts.LARGE,
            color=Colors.MONEY_COLOR
        )

        # Zeit-Anzeige (mitte oben)
        time_x = self.screen_width // 2 - 100
        time_y = 15
        self.time_icon_rect = pygame.Rect(time_x, time_y, 30, 30)
        self.time_label = Label(
            pygame.Rect(time_x + 40, time_y, 150, 30),
            "00:00",
            font=Fonts.LARGE,
            color=Colors.TIME_COLOR,
            align='center'
        )
        self.date_label = Label(
            pygame.Rect(time_x + 190, time_y, 100, 30),
            "Tag 1",
            font=Fonts.MAIN,
            color=Colors.TEXT_SECONDARY,
            align='left'
        )

        # Energie-Anzeige (rechts oben)
        energy_x = self.screen_width - 320
        energy_y = 20
        self.energy_bar = ProgressBar(
            pygame.Rect(energy_x, energy_y, 200, 25),
            value=100,
            max_value=100,
            color=Colors.ENERGY_COLOR
        )
        self.energy_label = Label(
            pygame.Rect(energy_x - 80, energy_y, 70, 25),
            "Energie",
            font=Fonts.MAIN,
            color=Colors.TEXT_SECONDARY,
            align='right'
        )

        # Inventar-Schnellanzeige (rechts unten)
        inv_width = 250
        inv_height = 150
        inv_x = self.screen_width - inv_width - 20
        inv_y = self.screen_height - inv_height - 20
        self.inventory_panel_rect = pygame.Rect(inv_x, inv_y, inv_width, inv_height)

        # Quest/Ziel-Anzeige (links unten)
        quest_width = 300
        quest_height = 120
        quest_x = 20
        quest_y = self.screen_height - quest_height - 20
        self.quest_panel_rect = pygame.Rect(quest_x, quest_y, quest_width, quest_height)

        # Minimap (optional, rechts oben unter Energie)
        minimap_size = 150
        minimap_x = self.screen_width - minimap_size - 20
        minimap_y = 80
        self.minimap_rect = pygame.Rect(minimap_x, minimap_y, minimap_size, minimap_size)

        # Daten
        self.current_money = 0.0
        self.current_energy = 100
        self.max_energy = 100
        self.current_time = (8, 0)  # (Stunden, Minuten)
        self.current_day = 1
        self.inventory_items = []
        self.current_quest = None

    def update_money(self, amount):
        """Update Geld-Anzeige"""
        self.current_money = amount
        self.money_label.set_text(UIStyle.format_money(amount))

    def update_energy(self, energy, max_energy=None):
        """Update Energie-Anzeige"""
        self.current_energy = energy
        if max_energy is not None:
            self.max_energy = max_energy

        self.energy_bar.max_value = self.max_energy
        self.energy_bar.set_value(energy)

    def update_time(self, hours, minutes, day=None):
        """Update Zeit-Anzeige"""
        self.current_time = (hours, minutes)
        self.time_label.set_text(UIStyle.format_time(hours, minutes))

        if day is not None:
            self.current_day = day
            self.date_label.set_text(f"Tag {day}")

    def update_inventory(self, items):
        """Update Inventar-Schnellanzeige"""
        self.inventory_items = items[:5]  # Nur ersten 5 Items

    def update_quest(self, quest_text):
        """Update aktuelle Quest"""
        self.current_quest = quest_text

    def update(self, events):
        """Update HUD"""
        if not self.visible:
            return

        # Update Komponenten
        self.money_label.update(events)
        self.time_label.update(events)
        self.date_label.update(events)
        self.energy_bar.update(events)
        self.energy_label.update(events)

    def draw(self, surface):
        """Zeichne HUD"""
        if not self.visible:
            return

        # Obere Leiste
        self._draw_top_bar(surface)

        # Inventar-Panel
        self._draw_inventory_panel(surface)

        # Quest-Panel
        if self.current_quest:
            self._draw_quest_panel(surface)

        # Minimap (optional)
        # self._draw_minimap(surface)

    def _draw_top_bar(self, surface):
        """Zeichne obere Status-Leiste"""
        # Halbtransparenter Hintergrund
        bar_surf = pygame.Surface((self.top_bar_rect.width, self.top_bar_rect.height),
                                 pygame.SRCALPHA)
        bar_surf.fill((*Colors.BACKGROUND_DARK, 200))
        surface.blit(bar_surf, self.top_bar_rect)

        # Untere Trennlinie
        pygame.draw.line(surface, Colors.PANEL_BORDER,
                        (0, self.top_bar_rect.bottom - 1),
                        (self.screen_width, self.top_bar_rect.bottom - 1), 2)

        # Geld-Icon
        pygame.draw.circle(surface, Colors.MONEY_COLOR,
                          self.money_icon_rect.center, 15)
        pygame.draw.circle(surface, Colors.PANEL_BORDER,
                          self.money_icon_rect.center, 15, 2)
        # Euro-Symbol
        euro_text = Fonts.MEDIUM.render("€", True, Colors.BACKGROUND_DARK)
        euro_rect = euro_text.get_rect(center=self.money_icon_rect.center)
        surface.blit(euro_text, euro_rect)

        self.money_label.draw(surface)

        # Zeit-Icon
        pygame.draw.circle(surface, Colors.TIME_COLOR,
                          self.time_icon_rect.center, 15)
        pygame.draw.circle(surface, Colors.PANEL_BORDER,
                          self.time_icon_rect.center, 15, 2)
        # Uhr-Symbol (vereinfacht)
        center = self.time_icon_rect.center
        pygame.draw.line(surface, Colors.BACKGROUND_DARK,
                        center, (center[0], center[1] - 8), 2)
        pygame.draw.line(surface, Colors.BACKGROUND_DARK,
                        center, (center[0] + 6, center[1]), 2)

        self.time_label.draw(surface)
        self.date_label.draw(surface)

        # Energie
        self.energy_label.draw(surface)
        self.energy_bar.draw(surface)

    def _draw_inventory_panel(self, surface):
        """Zeichne Inventar-Schnellanzeige"""
        # Panel
        UIStyle.draw_panel(surface, self.inventory_panel_rect,
                          with_border=True, with_shadow=False)

        # Header
        header_rect = pygame.Rect(
            self.inventory_panel_rect.x,
            self.inventory_panel_rect.y,
            self.inventory_panel_rect.width,
            30
        )
        pygame.draw.rect(surface, Colors.PANEL_HEADER, header_rect,
                        border_top_left_radius=UIStyle.CORNER_RADIUS_MEDIUM,
                        border_top_right_radius=UIStyle.CORNER_RADIUS_MEDIUM)

        header_text = Fonts.MAIN.render("Inventar", True, Colors.TEXT_PRIMARY)
        header_text_rect = header_text.get_rect(center=header_rect.center)
        surface.blit(header_text, header_text_rect)

        # Items
        if self.inventory_items:
            item_y = self.inventory_panel_rect.y + 40
            for i, item in enumerate(self.inventory_items):
                item_rect = pygame.Rect(
                    self.inventory_panel_rect.x + UIStyle.PADDING_MEDIUM,
                    item_y + i * 20,
                    self.inventory_panel_rect.width - 2 * UIStyle.PADDING_MEDIUM,
                    18
                )

                # Item-Name
                item_name = str(item) if isinstance(item, str) else item.get('name', 'Item')
                text_surf = Fonts.SMALL.render(item_name, True, Colors.TEXT_SECONDARY)
                surface.blit(text_surf, (item_rect.x, item_rect.y))
        else:
            # Leer-Text
            empty_text = Fonts.SMALL.render("(leer)", True, Colors.TEXT_DISABLED)
            empty_rect = empty_text.get_rect(
                center=(self.inventory_panel_rect.centerx,
                       self.inventory_panel_rect.centery + 15)
            )
            surface.blit(empty_text, empty_rect)

    def _draw_quest_panel(self, surface):
        """Zeichne Quest/Ziel-Panel"""
        # Panel
        UIStyle.draw_panel(surface, self.quest_panel_rect,
                          with_border=True, with_shadow=False)

        # Header
        header_rect = pygame.Rect(
            self.quest_panel_rect.x,
            self.quest_panel_rect.y,
            self.quest_panel_rect.width,
            30
        )
        pygame.draw.rect(surface, Colors.PANEL_HEADER, header_rect,
                        border_top_left_radius=UIStyle.CORNER_RADIUS_MEDIUM,
                        border_top_right_radius=UIStyle.CORNER_RADIUS_MEDIUM)

        header_text = Fonts.MAIN.render("Aktuelles Ziel", True, Colors.TEXT_PRIMARY)
        header_text_rect = header_text.get_rect(center=header_rect.center)
        surface.blit(header_text, header_text_rect)

        # Quest-Text (mehrzeilig)
        if self.current_quest:
            lines = self._wrap_quest_text(self.current_quest)
            y = self.quest_panel_rect.y + 40

            for line in lines[:3]:  # Max 3 Zeilen
                text_surf = Fonts.SMALL.render(line, True, Colors.TEXT_SECONDARY)
                surface.blit(text_surf, (self.quest_panel_rect.x + UIStyle.PADDING_MEDIUM, y))
                y += Fonts.SMALL.get_height() + 3

    def _wrap_quest_text(self, text):
        """Umbreche Quest-Text"""
        max_width = self.quest_panel_rect.width - 2 * UIStyle.PADDING_MEDIUM
        words = text.split(' ')
        lines = []
        current_line = []

        for word in words:
            test_line = ' '.join(current_line + [word])
            text_surf = Fonts.SMALL.render(test_line, True, Colors.TEXT_PRIMARY)

            if text_surf.get_width() <= max_width:
                current_line.append(word)
            else:
                if current_line:
                    lines.append(' '.join(current_line))
                current_line = [word]

        if current_line:
            lines.append(' '.join(current_line))

        return lines

    def _draw_minimap(self, surface):
        """Zeichne Minimap (optional)"""
        # Panel
        UIStyle.draw_panel(surface, self.minimap_rect,
                          with_border=True, with_shadow=False)

        # Platzhalter-Grid
        grid_size = 10
        for x in range(0, self.minimap_rect.width, grid_size):
            pygame.draw.line(surface, Colors.PANEL_BORDER,
                           (self.minimap_rect.x + x, self.minimap_rect.y),
                           (self.minimap_rect.x + x, self.minimap_rect.bottom))

        for y in range(0, self.minimap_rect.height, grid_size):
            pygame.draw.line(surface, Colors.PANEL_BORDER,
                           (self.minimap_rect.x, self.minimap_rect.y + y),
                           (self.minimap_rect.right, self.minimap_rect.y + y))

        # Spieler-Position (Mitte)
        player_pos = self.minimap_rect.center
        pygame.draw.circle(surface, Colors.SUCCESS, player_pos, 4)

    def toggle_visibility(self):
        """Toggle HUD Sichtbarkeit"""
        self.visible = not self.visible

    def show(self):
        """Zeige HUD"""
        self.visible = True

    def hide(self):
        """Verstecke HUD"""
        self.visible = False


class DebugOverlay:
    """Debug-Overlay für Entwicklung"""

    def __init__(self):
        self.visible = False
        self.fps = 0
        self.debug_info = {}

    def toggle(self):
        """Toggle Debug-Overlay"""
        self.visible = not self.visible

    def update_fps(self, fps):
        """Update FPS-Anzeige"""
        self.fps = fps

    def add_info(self, key, value):
        """Füge Debug-Info hinzu"""
        self.debug_info[key] = value

    def draw(self, surface):
        """Zeichne Debug-Overlay"""
        if not self.visible:
            return

        # Debug-Panel (links oben, unter HUD)
        panel_width = 250
        panel_height = 30 + len(self.debug_info) * 20
        panel_rect = pygame.Rect(10, 70, panel_width, panel_height)

        # Halbtransparenter Hintergrund
        debug_surf = pygame.Surface((panel_width, panel_height), pygame.SRCALPHA)
        debug_surf.fill((*Colors.BACKGROUND_DARK, 200))
        surface.blit(debug_surf, panel_rect)

        pygame.draw.rect(surface, Colors.PANEL_BORDER, panel_rect, 1)

        # FPS
        y = panel_rect.y + 5
        fps_text = Fonts.SMALL.render(f"FPS: {int(self.fps)}", True, Colors.TEXT_HIGHLIGHT)
        surface.blit(fps_text, (panel_rect.x + 5, y))
        y += 20

        # Debug-Infos
        for key, value in self.debug_info.items():
            info_text = Fonts.SMALL.render(f"{key}: {value}", True, Colors.TEXT_SECONDARY)
            surface.blit(info_text, (panel_rect.x + 5, y))
            y += 20
