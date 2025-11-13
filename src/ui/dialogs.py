"""
Dialog-Boxen und Benachrichtigungen für Pfandtycoon
Modale Dialoge, Bestätigungen, Notifications
"""

import pygame
from .styles import Colors, Fonts, UIStyle
from .widgets import Button, Label


class Dialog:
    """Basis Dialog-Klasse"""

    def __init__(self, width, height, title=""):
        self.width = width
        self.height = height
        self.title = title
        self.active = False
        self.result = None

        # Zentriere Dialog
        screen = pygame.display.get_surface()
        screen_rect = screen.get_rect()
        self.rect = pygame.Rect(0, 0, width, height)
        self.rect.center = screen_rect.center

        # Widgets
        self.widgets = []

    def show(self):
        """Zeige Dialog"""
        self.active = True
        self.result = None

    def close(self):
        """Schließe Dialog"""
        self.active = False

    def update(self, events):
        """Update Dialog"""
        if not self.active:
            return

        for widget in self.widgets:
            widget.update(events)

    def draw(self, surface):
        """Zeichne Dialog"""
        if not self.active:
            return

        # Overlay (abdunkeln)
        overlay = pygame.Surface(surface.get_size(), pygame.SRCALPHA)
        overlay.fill(Colors.OVERLAY)
        surface.blit(overlay, (0, 0))

        # Dialog-Panel
        UIStyle.draw_panel(surface, self.rect, with_border=True, with_shadow=True)

        # Header
        if self.title:
            header_rect = pygame.Rect(self.rect.x, self.rect.y,
                                     self.rect.width, 50)
            UIStyle.draw_header(surface, header_rect, self.title)

        # Widgets
        for widget in self.widgets:
            widget.draw(surface)


class MessageDialog(Dialog):
    """Einfache Nachrichten-Dialog"""

    def __init__(self, title, message, buttons=None):
        super().__init__(400, 250, title)

        self.message = message
        self.buttons = buttons or ["OK"]

        # Message-Label
        header_height = 50 if self.title else 0
        message_rect = pygame.Rect(
            self.rect.x + UIStyle.PADDING_LARGE,
            self.rect.y + header_height + UIStyle.PADDING_LARGE,
            self.rect.width - 2 * UIStyle.PADDING_LARGE,
            100
        )
        self.message_label = Label(message_rect, message,
                                   font=Fonts.MEDIUM,
                                   align='center')
        self.widgets.append(self.message_label)

        # Buttons
        button_width = 120
        button_spacing = 20
        total_width = len(self.buttons) * button_width + (len(self.buttons) - 1) * button_spacing
        start_x = self.rect.centerx - total_width // 2

        button_y = self.rect.bottom - UIStyle.PADDING_LARGE - UIStyle.BUTTON_HEIGHT

        for i, button_text in enumerate(self.buttons):
            button_x = start_x + i * (button_width + button_spacing)
            button_rect = pygame.Rect(button_x, button_y, button_width, UIStyle.BUTTON_HEIGHT)

            button = Button(button_rect, button_text,
                          callback=lambda bt=button_text: self._on_button_click(bt))
            self.widgets.append(button)

    def _on_button_click(self, button_text):
        """Button geklickt"""
        self.result = button_text
        self.close()


class ConfirmDialog(MessageDialog):
    """Bestätigungs-Dialog"""

    def __init__(self, title, message, on_confirm=None, on_cancel=None):
        super().__init__(title, message, buttons=["Ja", "Nein"])
        self.on_confirm = on_confirm
        self.on_cancel = on_cancel

    def _on_button_click(self, button_text):
        """Button geklickt"""
        self.result = button_text

        if button_text == "Ja" and self.on_confirm:
            self.on_confirm()
        elif button_text == "Nein" and self.on_cancel:
            self.on_cancel()

        self.close()


class ConversationDialog(Dialog):
    """Dialog für Konversationen mit NPCs"""

    def __init__(self, npc_name, dialogue_text, choices=None):
        super().__init__(600, 400, npc_name)

        self.dialogue_text = dialogue_text
        self.choices = choices or []
        self.selected_choice = None

        # NPC-Text
        header_height = 50
        text_rect = pygame.Rect(
            self.rect.x + UIStyle.PADDING_LARGE,
            self.rect.y + header_height + UIStyle.PADDING_LARGE,
            self.rect.width - 2 * UIStyle.PADDING_LARGE,
            150
        )

        # Mehrzeiliger Text
        self._draw_multiline_text_rect = text_rect
        self._wrapped_lines = self._wrap_text(dialogue_text, text_rect.width)

        # Antwort-Buttons
        if self.choices:
            button_y = self.rect.y + header_height + 200
            button_width = self.rect.width - 2 * UIStyle.PADDING_LARGE

            for i, choice in enumerate(self.choices):
                button_rect = pygame.Rect(
                    self.rect.x + UIStyle.PADDING_LARGE,
                    button_y + i * (UIStyle.BUTTON_HEIGHT + 10),
                    button_width,
                    UIStyle.BUTTON_HEIGHT
                )
                button = Button(button_rect, choice,
                              callback=lambda c=choice: self._on_choice(c))
                self.widgets.append(button)
        else:
            # "Weiter" Button
            button_rect = pygame.Rect(
                self.rect.centerx - 60,
                self.rect.bottom - UIStyle.PADDING_LARGE - UIStyle.BUTTON_HEIGHT,
                120,
                UIStyle.BUTTON_HEIGHT
            )
            button = Button(button_rect, "Weiter", callback=self.close)
            self.widgets.append(button)

    def _wrap_text(self, text, max_width):
        """Umbreche Text in mehrere Zeilen"""
        words = text.split(' ')
        lines = []
        current_line = []

        for word in words:
            test_line = ' '.join(current_line + [word])
            text_surf = Fonts.MAIN.render(test_line, True, Colors.TEXT_PRIMARY)

            if text_surf.get_width() <= max_width:
                current_line.append(word)
            else:
                if current_line:
                    lines.append(' '.join(current_line))
                current_line = [word]

        if current_line:
            lines.append(' '.join(current_line))

        return lines

    def _on_choice(self, choice):
        """Antwort ausgewählt"""
        self.selected_choice = choice
        self.result = choice
        self.close()

    def draw(self, surface):
        """Zeichne Dialog"""
        super().draw(surface)

        if not self.active:
            return

        # Zeichne mehrzeiligen Text
        y = self._draw_multiline_text_rect.y
        for line in self._wrapped_lines:
            text_surf = Fonts.MAIN.render(line, True, Colors.TEXT_PRIMARY)
            surface.blit(text_surf, (self._draw_multiline_text_rect.x, y))
            y += Fonts.MAIN.get_height() + 5


class ItemDetailsDialog(Dialog):
    """Dialog für Item-Details"""

    def __init__(self, item_data):
        super().__init__(450, 500, item_data.get('name', 'Item'))

        self.item_data = item_data

        y_offset = 70  # Nach Header

        # Bild/Icon-Bereich
        self.image_rect = pygame.Rect(
            self.rect.centerx - 50,
            self.rect.y + y_offset,
            100, 100
        )
        y_offset += 120

        # Details
        details = [
            ("Kategorie", item_data.get('category', 'Unbekannt')),
            ("Wert", f"{item_data.get('value', 0):.2f} €"),
            ("Pfand", f"{item_data.get('deposit', 0):.2f} €"),
            ("Zustand", item_data.get('condition', 'Normal')),
        ]

        label_width = self.rect.width - 2 * UIStyle.PADDING_LARGE

        for label, value in details:
            label_rect = pygame.Rect(
                self.rect.x + UIStyle.PADDING_LARGE,
                self.rect.y + y_offset,
                label_width // 2,
                30
            )
            value_rect = pygame.Rect(
                self.rect.x + UIStyle.PADDING_LARGE + label_width // 2,
                self.rect.y + y_offset,
                label_width // 2,
                30
            )

            self.widgets.append(Label(label_rect, label, font=Fonts.MAIN,
                                     color=Colors.TEXT_SECONDARY))
            self.widgets.append(Label(value_rect, value, font=Fonts.MAIN,
                                     color=Colors.TEXT_PRIMARY, align='right'))

            y_offset += 35

        # Beschreibung
        if 'description' in item_data:
            y_offset += 10
            desc_rect = pygame.Rect(
                self.rect.x + UIStyle.PADDING_LARGE,
                self.rect.y + y_offset,
                label_width,
                80
            )
            self._description_rect = desc_rect
            self._description = item_data['description']

        # Schließen-Button
        button_rect = pygame.Rect(
            self.rect.centerx - 60,
            self.rect.bottom - UIStyle.PADDING_LARGE - UIStyle.BUTTON_HEIGHT,
            120,
            UIStyle.BUTTON_HEIGHT
        )
        self.widgets.append(Button(button_rect, "Schließen", callback=self.close))

    def draw(self, surface):
        """Zeichne Dialog"""
        super().draw(surface)

        if not self.active:
            return

        # Item-Icon/Platzhalter
        pygame.draw.rect(surface, Colors.BACKGROUND_LIGHT, self.image_rect)
        pygame.draw.rect(surface, Colors.PANEL_BORDER, self.image_rect, 2)

        # Icon-Text
        icon_text = Fonts.LARGE.render("?", True, Colors.TEXT_SECONDARY)
        icon_rect = icon_text.get_rect(center=self.image_rect.center)
        surface.blit(icon_text, icon_rect)

        # Beschreibung
        if hasattr(self, '_description'):
            wrapped = self._wrap_text(self._description, self._description_rect.width)
            y = self._description_rect.y
            for line in wrapped[:3]:  # Max 3 Zeilen
                text_surf = Fonts.SMALL.render(line, True, Colors.TEXT_SECONDARY)
                surface.blit(text_surf, (self._description_rect.x, y))
                y += Fonts.SMALL.get_height() + 3

    def _wrap_text(self, text, max_width):
        """Umbreche Text"""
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


class Notification:
    """Toast-Benachrichtigung"""

    def __init__(self, message, duration=3000, notification_type='info'):
        self.message = message
        self.duration = duration
        self.notification_type = notification_type
        self.timer = 0
        self.active = True
        self.alpha = 255

        # Position (rechts oben)
        screen = pygame.display.get_surface()
        self.width = 300
        self.height = 60
        self.rect = pygame.Rect(
            screen.get_width() - self.width - 20,
            20,
            self.width,
            self.height
        )

        # Farbe je nach Typ
        if notification_type == 'success':
            self.color = Colors.SUCCESS
        elif notification_type == 'warning':
            self.color = Colors.WARNING
        elif notification_type == 'danger':
            self.color = Colors.DANGER
        else:
            self.color = Colors.INFO

    def update(self):
        """Update Notification"""
        if not self.active:
            return

        self.timer += 16  # ~60 FPS

        # Fade-out in letzten 500ms
        if self.timer > self.duration - 500:
            fade_progress = (self.timer - (self.duration - 500)) / 500
            self.alpha = int(255 * (1 - fade_progress))

        if self.timer >= self.duration:
            self.active = False

    def draw(self, surface):
        """Zeichne Notification"""
        if not self.active:
            return

        # Notification-Surface mit Alpha
        notif_surf = pygame.Surface((self.width, self.height), pygame.SRCALPHA)

        # Hintergrund
        bg_color = (*Colors.PANEL_BG[:3], min(self.alpha, Colors.PANEL_BG[3]))
        pygame.draw.rect(notif_surf, bg_color, notif_surf.get_rect(),
                        border_radius=UIStyle.CORNER_RADIUS_MEDIUM)

        # Farbiger Balken links
        bar_rect = pygame.Rect(0, 0, 5, self.height)
        bar_color = (*self.color, self.alpha)
        pygame.draw.rect(notif_surf, bar_color, bar_rect,
                        border_top_left_radius=UIStyle.CORNER_RADIUS_MEDIUM,
                        border_bottom_left_radius=UIStyle.CORNER_RADIUS_MEDIUM)

        # Text
        text_color = (*Colors.TEXT_PRIMARY, self.alpha)
        text_surf = Fonts.MAIN.render(self.message, True, text_color)
        text_rect = text_surf.get_rect(
            midleft=(15, self.height // 2)
        )
        notif_surf.blit(text_surf, text_rect)

        # Rahmen
        border_color = (*Colors.PANEL_BORDER, self.alpha)
        pygame.draw.rect(notif_surf, border_color, notif_surf.get_rect(),
                        2, border_radius=UIStyle.CORNER_RADIUS_MEDIUM)

        surface.blit(notif_surf, self.rect)


class NotificationManager:
    """Manager für Notifications"""

    def __init__(self):
        self.notifications = []
        self.spacing = 70

    def add(self, message, duration=3000, notification_type='info'):
        """Füge Notification hinzu"""
        notif = Notification(message, duration, notification_type)

        # Verschiebe Position nach unten für jede existierende Notification
        notif.rect.y = 20 + len(self.notifications) * self.spacing

        self.notifications.append(notif)

    def update(self):
        """Update alle Notifications"""
        # Update und entferne inaktive
        self.notifications = [n for n in self.notifications if n.active]

        for notif in self.notifications:
            notif.update()

        # Repositioniere
        for i, notif in enumerate(self.notifications):
            target_y = 20 + i * self.spacing
            # Smooth scroll
            if notif.rect.y != target_y:
                diff = target_y - notif.rect.y
                notif.rect.y += diff // 3 or (1 if diff > 0 else -1)

    def draw(self, surface):
        """Zeichne alle Notifications"""
        for notif in self.notifications:
            notif.draw(surface)

    def clear(self):
        """Lösche alle Notifications"""
        self.notifications.clear()
