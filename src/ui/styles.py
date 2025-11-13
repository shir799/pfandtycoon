"""
UI Styles und Farbpaletten für Pfandtycoon
Düstere, atmosphärische Farbgebung mit guter Lesbarkeit
"""

import pygame


class Colors:
    """Farbpalette - düster und atmosphärisch"""

    # Hauptfarben - dunkle Töne
    BACKGROUND_DARK = (20, 20, 25)          # Sehr dunkles Grau-Blau
    BACKGROUND_MEDIUM = (30, 30, 40)        # Mittleres Dunkelgrau
    BACKGROUND_LIGHT = (45, 45, 60)         # Helleres Grau

    # UI Elemente
    PANEL_BG = (25, 25, 35, 240)            # Halbtransparent
    PANEL_BORDER = (60, 60, 80)             # Rahmen
    PANEL_HEADER = (35, 35, 50)             # Panel-Kopfzeile

    # Text
    TEXT_PRIMARY = (220, 220, 230)          # Haupttext - hell und lesbar
    TEXT_SECONDARY = (160, 160, 170)        # Sekundärtext
    TEXT_DISABLED = (80, 80, 90)            # Deaktiviert
    TEXT_HIGHLIGHT = (255, 220, 100)        # Hervorhebung - Gold

    # Status-Farben
    SUCCESS = (80, 200, 120)                # Grün
    WARNING = (220, 180, 60)                # Orange-Gold
    DANGER = (200, 60, 60)                  # Rot
    INFO = (80, 140, 200)                   # Blau

    # Buttons
    BUTTON_NORMAL = (50, 50, 70)
    BUTTON_HOVER = (70, 70, 90)
    BUTTON_ACTIVE = (90, 90, 110)
    BUTTON_DISABLED = (35, 35, 45)
    BUTTON_BORDER = (80, 80, 100)

    # Geld und Ressourcen
    MONEY_COLOR = (255, 215, 0)             # Gold
    ENERGY_COLOR = (100, 200, 255)          # Cyan
    TIME_COLOR = (200, 150, 255)            # Lila

    # Besondere UI-Elemente
    OVERLAY = (0, 0, 0, 180)                # Halbtransparentes Schwarz
    SELECTION = (100, 150, 200, 100)        # Auswahl-Highlight
    HOVER = (80, 80, 100, 100)              # Hover-Effekt

    # Inventar-Raritäten
    RARITY_COMMON = (160, 160, 160)         # Grau
    RARITY_UNCOMMON = (80, 200, 120)        # Grün
    RARITY_RARE = (80, 140, 200)            # Blau
    RARITY_EPIC = (160, 80, 200)            # Lila
    RARITY_LEGENDARY = (255, 165, 0)        # Orange


class Fonts:
    """Font-Definitionen"""

    # Font-Größen
    SIZE_SMALL = 14
    SIZE_NORMAL = 16
    SIZE_MEDIUM = 20
    SIZE_LARGE = 24
    SIZE_HUGE = 32
    SIZE_TITLE = 48

    # Font-Cache
    _fonts = {}

    @classmethod
    def init(cls):
        """Initialisiere Fonts"""
        pygame.font.init()

        # Standard-Fonts laden
        cls.MAIN = pygame.font.Font(None, cls.SIZE_NORMAL)
        cls.SMALL = pygame.font.Font(None, cls.SIZE_SMALL)
        cls.MEDIUM = pygame.font.Font(None, cls.SIZE_MEDIUM)
        cls.LARGE = pygame.font.Font(None, cls.SIZE_LARGE)
        cls.HUGE = pygame.font.Font(None, cls.SIZE_HUGE)
        cls.TITLE = pygame.font.Font(None, cls.SIZE_TITLE)

    @classmethod
    def get(cls, size=None, bold=False):
        """Hole Font aus Cache oder erstelle neu"""
        if size is None:
            size = cls.SIZE_NORMAL

        key = (size, bold)
        if key not in cls._fonts:
            font = pygame.font.Font(None, size)
            font.set_bold(bold)
            cls._fonts[key] = font

        return cls._fonts[key]


class UIStyle:
    """UI-Element Styles"""

    # Abstände und Größen
    PADDING_SMALL = 5
    PADDING_MEDIUM = 10
    PADDING_LARGE = 20

    BORDER_THIN = 1
    BORDER_MEDIUM = 2
    BORDER_THICK = 3

    BUTTON_HEIGHT = 40
    BUTTON_WIDTH_SMALL = 100
    BUTTON_WIDTH_MEDIUM = 150
    BUTTON_WIDTH_LARGE = 200

    # Animationen
    ANIMATION_SPEED = 5
    FADE_SPEED = 10

    # Schatten
    SHADOW_OFFSET = (3, 3)
    SHADOW_COLOR = (0, 0, 0, 100)

    # Runden
    CORNER_RADIUS_SMALL = 3
    CORNER_RADIUS_MEDIUM = 5
    CORNER_RADIUS_LARGE = 10

    @staticmethod
    def draw_shadow(surface, rect, offset=(3, 3), color=(0, 0, 0, 100)):
        """Zeichne Schatten für Rechteck"""
        shadow_rect = rect.copy()
        shadow_rect.x += offset[0]
        shadow_rect.y += offset[1]

        shadow_surf = pygame.Surface((rect.width, rect.height), pygame.SRCALPHA)
        pygame.draw.rect(shadow_surf, color, shadow_surf.get_rect(),
                        border_radius=UIStyle.CORNER_RADIUS_MEDIUM)
        surface.blit(shadow_surf, shadow_rect)

    @staticmethod
    def draw_panel(surface, rect, with_border=True, with_shadow=True):
        """Zeichne UI-Panel"""
        if with_shadow:
            UIStyle.draw_shadow(surface, rect)

        # Hintergrund
        panel_surf = pygame.Surface((rect.width, rect.height), pygame.SRCALPHA)
        pygame.draw.rect(panel_surf, Colors.PANEL_BG, panel_surf.get_rect(),
                        border_radius=UIStyle.CORNER_RADIUS_MEDIUM)
        surface.blit(panel_surf, rect)

        # Rahmen
        if with_border:
            pygame.draw.rect(surface, Colors.PANEL_BORDER, rect,
                           UIStyle.BORDER_MEDIUM,
                           border_radius=UIStyle.CORNER_RADIUS_MEDIUM)

    @staticmethod
    def draw_header(surface, rect, text, font=None):
        """Zeichne Panel-Header"""
        if font is None:
            font = Fonts.LARGE

        # Header-Hintergrund
        pygame.draw.rect(surface, Colors.PANEL_HEADER, rect,
                        border_top_left_radius=UIStyle.CORNER_RADIUS_MEDIUM,
                        border_top_right_radius=UIStyle.CORNER_RADIUS_MEDIUM)

        # Trennlinie
        line_y = rect.bottom - 1
        pygame.draw.line(surface, Colors.PANEL_BORDER,
                        (rect.left, line_y), (rect.right, line_y), 2)

        # Text
        text_surf = font.render(text, True, Colors.TEXT_PRIMARY)
        text_rect = text_surf.get_rect(center=rect.center)
        surface.blit(text_surf, text_rect)

    @staticmethod
    def format_money(amount):
        """Formatiere Geldanzeige"""
        return f"{amount:.2f} €"

    @staticmethod
    def format_energy(energy, max_energy):
        """Formatiere Energie-Anzeige"""
        return f"{energy}/{max_energy}"

    @staticmethod
    def format_time(hours, minutes):
        """Formatiere Zeit-Anzeige"""
        return f"{hours:02d}:{minutes:02d}"


# Initialisiere Fonts beim Import
Fonts.init()
