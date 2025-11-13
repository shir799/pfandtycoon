"""
UI-Widgets und Komponenten für Pfandtycoon
Wiederverwendbare UI-Elemente
"""

import pygame
from .styles import Colors, Fonts, UIStyle


class Widget:
    """Basis-Widget-Klasse"""

    def __init__(self, rect, visible=True, enabled=True):
        self.rect = pygame.Rect(rect)
        self.visible = visible
        self.enabled = enabled
        self.hovered = False

    def update(self, events):
        """Update Widget"""
        if not self.visible or not self.enabled:
            return

        mouse_pos = pygame.mouse.get_pos()
        self.hovered = self.rect.collidepoint(mouse_pos)

        for event in events:
            self.handle_event(event)

    def handle_event(self, event):
        """Handle einzelnes Event"""
        pass

    def draw(self, surface):
        """Zeichne Widget"""
        pass


class Button(Widget):
    """Button-Widget"""

    def __init__(self, rect, text, callback=None, style='normal'):
        super().__init__(rect)
        self.text = text
        self.callback = callback
        self.style = style
        self.pressed = False
        self.font = Fonts.MEDIUM

    def handle_event(self, event):
        if not self.enabled:
            return

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.hovered:
                self.pressed = True

        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            if self.pressed and self.hovered:
                if self.callback:
                    self.callback()
            self.pressed = False

    def draw(self, surface):
        if not self.visible:
            return

        # Bestimme Farbe basierend auf Zustand
        if not self.enabled:
            color = Colors.BUTTON_DISABLED
            text_color = Colors.TEXT_DISABLED
        elif self.pressed:
            color = Colors.BUTTON_ACTIVE
            text_color = Colors.TEXT_PRIMARY
        elif self.hovered:
            color = Colors.BUTTON_HOVER
            text_color = Colors.TEXT_PRIMARY
        else:
            color = Colors.BUTTON_NORMAL
            text_color = Colors.TEXT_PRIMARY

        # Spezial-Styles
        if self.style == 'success':
            color = tuple(min(c + 20, 255) if self.hovered else c for c in Colors.SUCCESS)
        elif self.style == 'danger':
            color = tuple(min(c + 20, 255) if self.hovered else c for c in Colors.DANGER)
        elif self.style == 'warning':
            color = tuple(min(c + 20, 255) if self.hovered else c for c in Colors.WARNING)

        # Schatten
        if self.enabled and not self.pressed:
            UIStyle.draw_shadow(surface, self.rect, offset=(2, 2))

        # Button-Hintergrund
        offset = 2 if self.pressed else 0
        button_rect = self.rect.move(offset, offset)
        pygame.draw.rect(surface, color, button_rect,
                        border_radius=UIStyle.CORNER_RADIUS_SMALL)

        # Rahmen
        pygame.draw.rect(surface, Colors.BUTTON_BORDER, button_rect,
                        UIStyle.BORDER_THIN,
                        border_radius=UIStyle.CORNER_RADIUS_SMALL)

        # Text
        text_surf = self.font.render(self.text, True, text_color)
        text_rect = text_surf.get_rect(center=button_rect.center)
        surface.blit(text_surf, text_rect)


class Label(Widget):
    """Text-Label"""

    def __init__(self, rect, text, font=None, color=None, align='left'):
        super().__init__(rect)
        self.text = text
        self.font = font or Fonts.MAIN
        self.color = color or Colors.TEXT_PRIMARY
        self.align = align

    def set_text(self, text):
        """Setze neuen Text"""
        self.text = text

    def draw(self, surface):
        if not self.visible:
            return

        text_surf = self.font.render(str(self.text), True, self.color)

        if self.align == 'left':
            text_rect = text_surf.get_rect(midleft=(self.rect.left, self.rect.centery))
        elif self.align == 'center':
            text_rect = text_surf.get_rect(center=self.rect.center)
        elif self.align == 'right':
            text_rect = text_surf.get_rect(midright=(self.rect.right, self.rect.centery))

        surface.blit(text_surf, text_rect)


class ProgressBar(Widget):
    """Fortschrittsbalken"""

    def __init__(self, rect, value=0, max_value=100, color=None):
        super().__init__(rect)
        self.value = value
        self.max_value = max_value
        self.color = color or Colors.SUCCESS

    def set_value(self, value):
        """Setze Wert"""
        self.value = max(0, min(value, self.max_value))

    def draw(self, surface):
        if not self.visible:
            return

        # Hintergrund
        pygame.draw.rect(surface, Colors.BACKGROUND_MEDIUM, self.rect,
                        border_radius=UIStyle.CORNER_RADIUS_SMALL)

        # Fortschritt
        if self.value > 0:
            progress = self.value / self.max_value
            fill_width = int(self.rect.width * progress)
            fill_rect = pygame.Rect(self.rect.x, self.rect.y,
                                   fill_width, self.rect.height)
            pygame.draw.rect(surface, self.color, fill_rect,
                           border_radius=UIStyle.CORNER_RADIUS_SMALL)

        # Rahmen
        pygame.draw.rect(surface, Colors.PANEL_BORDER, self.rect,
                        UIStyle.BORDER_THIN,
                        border_radius=UIStyle.CORNER_RADIUS_SMALL)

        # Text
        text = f"{int(self.value)}/{int(self.max_value)}"
        text_surf = Fonts.SMALL.render(text, True, Colors.TEXT_PRIMARY)
        text_rect = text_surf.get_rect(center=self.rect.center)
        surface.blit(text_surf, text_rect)


class Checkbox(Widget):
    """Checkbox-Widget"""

    def __init__(self, rect, label, checked=False, callback=None):
        super().__init__(rect)
        self.label = label
        self.checked = checked
        self.callback = callback
        self.box_size = 20

    def handle_event(self, event):
        if not self.enabled:
            return

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.hovered:
                self.checked = not self.checked
                if self.callback:
                    self.callback(self.checked)

    def draw(self, surface):
        if not self.visible:
            return

        # Checkbox-Box
        box_rect = pygame.Rect(self.rect.x, self.rect.y, self.box_size, self.box_size)

        color = Colors.BUTTON_HOVER if self.hovered else Colors.BUTTON_NORMAL
        pygame.draw.rect(surface, color, box_rect,
                        border_radius=UIStyle.CORNER_RADIUS_SMALL)
        pygame.draw.rect(surface, Colors.BUTTON_BORDER, box_rect,
                        UIStyle.BORDER_THIN,
                        border_radius=UIStyle.CORNER_RADIUS_SMALL)

        # Checkmark
        if self.checked:
            check_points = [
                (box_rect.left + 4, box_rect.centery),
                (box_rect.centerx - 1, box_rect.bottom - 5),
                (box_rect.right - 4, box_rect.top + 4)
            ]
            pygame.draw.lines(surface, Colors.SUCCESS, False, check_points, 3)

        # Label
        text_surf = Fonts.MAIN.render(self.label, True,
                                     Colors.TEXT_PRIMARY if self.enabled else Colors.TEXT_DISABLED)
        text_rect = text_surf.get_rect(midleft=(box_rect.right + 10, box_rect.centery))
        surface.blit(text_surf, text_rect)


class Slider(Widget):
    """Slider-Widget"""

    def __init__(self, rect, value=0.5, min_value=0, max_value=1, callback=None):
        super().__init__(rect)
        self.value = value
        self.min_value = min_value
        self.max_value = max_value
        self.callback = callback
        self.dragging = False
        self.handle_radius = 8

    def handle_event(self, event):
        if not self.enabled:
            return

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.hovered:
                self.dragging = True
                self._update_value_from_mouse()

        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            self.dragging = False

        elif event.type == pygame.MOUSEMOTION:
            if self.dragging:
                self._update_value_from_mouse()

    def _update_value_from_mouse(self):
        """Update Wert basierend auf Maus-Position"""
        mouse_x = pygame.mouse.get_pos()[0]
        relative_x = mouse_x - self.rect.x
        progress = max(0, min(1, relative_x / self.rect.width))

        self.value = self.min_value + (self.max_value - self.min_value) * progress

        if self.callback:
            self.callback(self.value)

    def draw(self, surface):
        if not self.visible:
            return

        # Slider-Linie
        line_y = self.rect.centery
        pygame.draw.line(surface, Colors.PANEL_BORDER,
                        (self.rect.left, line_y),
                        (self.rect.right, line_y), 4)

        # Fortschritt
        progress = (self.value - self.min_value) / (self.max_value - self.min_value)
        progress_x = self.rect.x + int(self.rect.width * progress)
        pygame.draw.line(surface, Colors.INFO,
                        (self.rect.left, line_y),
                        (progress_x, line_y), 4)

        # Handle
        handle_color = Colors.BUTTON_HOVER if self.hovered or self.dragging else Colors.BUTTON_NORMAL
        pygame.draw.circle(surface, handle_color,
                          (progress_x, line_y), self.handle_radius)
        pygame.draw.circle(surface, Colors.PANEL_BORDER,
                          (progress_x, line_y), self.handle_radius, 2)


class ScrollableList(Widget):
    """Scrollbare Liste"""

    def __init__(self, rect, items=None, item_height=40, callback=None):
        super().__init__(rect)
        self.items = items or []
        self.item_height = item_height
        self.callback = callback
        self.scroll_offset = 0
        self.selected_index = -1
        self.max_visible = self.rect.height // self.item_height

    def add_item(self, item):
        """Füge Item hinzu"""
        self.items.append(item)

    def clear(self):
        """Lösche alle Items"""
        self.items.clear()
        self.scroll_offset = 0
        self.selected_index = -1

    def handle_event(self, event):
        if not self.enabled:
            return

        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.hovered:
                if event.button == 1:  # Linksklick
                    # Bestimme geklicktes Item
                    relative_y = event.pos[1] - self.rect.y
                    index = (relative_y // self.item_height) + self.scroll_offset

                    if 0 <= index < len(self.items):
                        self.selected_index = index
                        if self.callback:
                            self.callback(self.items[index], index)

                elif event.button == 4:  # Scroll up
                    self.scroll_offset = max(0, self.scroll_offset - 1)

                elif event.button == 5:  # Scroll down
                    max_scroll = max(0, len(self.items) - self.max_visible)
                    self.scroll_offset = min(max_scroll, self.scroll_offset + 1)

    def draw(self, surface):
        if not self.visible:
            return

        # Hintergrund
        pygame.draw.rect(surface, Colors.BACKGROUND_DARK, self.rect)
        pygame.draw.rect(surface, Colors.PANEL_BORDER, self.rect, UIStyle.BORDER_THIN)

        # Clip auf Liste
        surface.set_clip(self.rect)

        # Zeichne sichtbare Items
        y = self.rect.y
        for i in range(self.scroll_offset, min(len(self.items), self.scroll_offset + self.max_visible + 1)):
            item_rect = pygame.Rect(self.rect.x, y, self.rect.width, self.item_height)

            # Hintergrund für ausgewähltes/gehovertes Item
            if i == self.selected_index:
                pygame.draw.rect(surface, Colors.SELECTION, item_rect)
            elif item_rect.collidepoint(pygame.mouse.get_pos()):
                pygame.draw.rect(surface, Colors.HOVER, item_rect)

            # Item-Text
            item_text = str(self.items[i])
            text_surf = Fonts.MAIN.render(item_text, True, Colors.TEXT_PRIMARY)
            text_rect = text_surf.get_rect(midleft=(item_rect.x + UIStyle.PADDING_MEDIUM,
                                                    item_rect.centery))
            surface.blit(text_surf, text_rect)

            y += self.item_height

        # Entferne Clip
        surface.set_clip(None)

        # Scrollbar
        if len(self.items) > self.max_visible:
            self._draw_scrollbar(surface)

    def _draw_scrollbar(self, surface):
        """Zeichne Scrollbar"""
        scrollbar_width = 10
        scrollbar_x = self.rect.right - scrollbar_width - 2
        scrollbar_rect = pygame.Rect(scrollbar_x, self.rect.y + 2,
                                     scrollbar_width, self.rect.height - 4)

        # Scrollbar-Hintergrund
        pygame.draw.rect(surface, Colors.BACKGROUND_MEDIUM, scrollbar_rect,
                        border_radius=UIStyle.CORNER_RADIUS_SMALL)

        # Scrollbar-Handle
        handle_height = max(20, int(scrollbar_rect.height * (self.max_visible / len(self.items))))
        max_scroll = len(self.items) - self.max_visible
        handle_y = scrollbar_rect.y + int((scrollbar_rect.height - handle_height) * (self.scroll_offset / max_scroll))

        handle_rect = pygame.Rect(scrollbar_x, handle_y, scrollbar_width, handle_height)
        pygame.draw.rect(surface, Colors.BUTTON_NORMAL, handle_rect,
                        border_radius=UIStyle.CORNER_RADIUS_SMALL)


class InputBox(Widget):
    """Text-Eingabe-Widget"""

    def __init__(self, rect, placeholder="", max_length=50, callback=None):
        super().__init__(rect)
        self.text = ""
        self.placeholder = placeholder
        self.max_length = max_length
        self.callback = callback
        self.active = False
        self.cursor_visible = True
        self.cursor_timer = 0
        self.font = Fonts.MAIN

    def handle_event(self, event):
        if not self.enabled:
            return

        if event.type == pygame.MOUSEBUTTONDOWN:
            self.active = self.hovered

        elif event.type == pygame.KEYDOWN and self.active:
            if event.key == pygame.K_RETURN:
                if self.callback:
                    self.callback(self.text)
            elif event.key == pygame.K_BACKSPACE:
                self.text = self.text[:-1]
            elif len(self.text) < self.max_length:
                self.text += event.unicode

    def update(self, events):
        super().update(events)

        # Cursor blinken
        self.cursor_timer += 1
        if self.cursor_timer >= 30:
            self.cursor_visible = not self.cursor_visible
            self.cursor_timer = 0

    def draw(self, surface):
        if not self.visible:
            return

        # Hintergrund
        color = Colors.BUTTON_HOVER if self.active else Colors.BUTTON_NORMAL
        pygame.draw.rect(surface, color, self.rect,
                        border_radius=UIStyle.CORNER_RADIUS_SMALL)

        # Rahmen
        border_color = Colors.INFO if self.active else Colors.PANEL_BORDER
        pygame.draw.rect(surface, border_color, self.rect, UIStyle.BORDER_MEDIUM,
                        border_radius=UIStyle.CORNER_RADIUS_SMALL)

        # Text
        display_text = self.text if self.text else self.placeholder
        text_color = Colors.TEXT_PRIMARY if self.text else Colors.TEXT_SECONDARY

        text_surf = self.font.render(display_text, True, text_color)
        text_rect = text_surf.get_rect(midleft=(self.rect.x + UIStyle.PADDING_MEDIUM,
                                                self.rect.centery))
        surface.blit(text_surf, text_rect)

        # Cursor
        if self.active and self.cursor_visible and self.text:
            cursor_x = text_rect.right + 2
            cursor_y1 = self.rect.centery - 10
            cursor_y2 = self.rect.centery + 10
            pygame.draw.line(surface, Colors.TEXT_PRIMARY,
                           (cursor_x, cursor_y1), (cursor_x, cursor_y2), 2)
