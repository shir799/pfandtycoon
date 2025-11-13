# Pfandtycoon UI-System

Ein vollständiges, modulares UI-Framework für das Pfandtycoon-Spiel, entwickelt mit Pygame.

## Übersicht

Das UI-System besteht aus mehreren Komponenten, die zusammenarbeiten, um eine intuitive und atmosphärische Benutzeroberfläche zu bieten.

### Design-Philosophie

- **Düstere Atmosphäre**: Dunkle Farbpalette mit guter Lesbarkeit
- **Modular**: Wiederverwendbare Komponenten
- **Intuitiv**: Klare Navigation und Feedback
- **Responsiv**: Smooth Animationen und Übergänge

## Komponenten

### 1. Styles (`styles.py`)

Zentrale Definitions für Farben, Fonts und UI-Styles.

**Farbpalette:**
- Dunkle Hintergründe (20-60 RGB)
- Helle, lesbare Texte (220+ RGB)
- Status-Farben: Grün (Erfolg), Rot (Gefahr), Orange (Warnung), Blau (Info)
- Spezial-Farben: Gold (Geld), Cyan (Energie), Lila (Zeit)

**Font-Größen:**
- SMALL: 14px
- NORMAL: 16px
- MEDIUM: 20px
- LARGE: 24px
- HUGE: 32px
- TITLE: 48px

### 2. Widgets (`widgets.py`)

Wiederverwendbare UI-Komponenten:

#### Button
```python
button = Button(rect, "Text", callback=on_click, style='normal')
# Styles: 'normal', 'success', 'danger', 'warning'
```

#### Label
```python
label = Label(rect, "Text", font=Fonts.MAIN, color=Colors.TEXT_PRIMARY, align='left')
# Align: 'left', 'center', 'right'
```

#### ProgressBar
```python
progress = ProgressBar(rect, value=75, max_value=100, color=Colors.SUCCESS)
progress.set_value(50)
```

#### Checkbox
```python
checkbox = Checkbox(rect, "Label", checked=False, callback=on_toggle)
```

#### Slider
```python
slider = Slider(rect, value=0.5, min_value=0, max_value=1, callback=on_change)
```

#### ScrollableList
```python
scroll_list = ScrollableList(rect, items=[], item_height=40, callback=on_select)
scroll_list.add_item("Item 1")
```

#### InputBox
```python
input_box = InputBox(rect, placeholder="Eingabe...", max_length=50, callback=on_submit)
```

### 3. Dialogs (`dialogs.py`)

Modale Dialoge und Benachrichtigungen:

#### MessageDialog
```python
dialog = MessageDialog("Titel", "Nachricht", buttons=["OK", "Abbrechen"])
ui_manager.show_dialog(dialog)
```

#### ConfirmDialog
```python
dialog = ConfirmDialog(
    "Bestätigung",
    "Sicher?",
    on_confirm=lambda: print("Ja"),
    on_cancel=lambda: print("Nein")
)
```

#### ConversationDialog
```python
dialog = ConversationDialog(
    "NPC Name",
    "Dialog-Text",
    choices=["Antwort 1", "Antwort 2"]
)
```

#### Notifications
```python
notify_manager.add("Nachricht!", duration=3000, notification_type='info')
# Types: 'info', 'success', 'warning', 'danger'
```

### 4. HUD (`hud.py`)

Heads-Up-Display für Spielinformationen:

```python
hud = HUD()
hud.update_money(100.50)
hud.update_energy(75, 100)
hud.update_time(14, 30, day=1)
hud.update_inventory(items)
hud.update_quest("Quest-Text")
```

**HUD-Elemente:**
- Geld-Anzeige (links oben)
- Zeit und Tag (mitte oben)
- Energie-Balken (rechts oben)
- Inventar-Schnellanzeige (rechts unten)
- Quest/Ziel-Anzeige (links unten)
- Debug-Overlay (F3)

### 5. Menus (`menus.py`)

Verschiedene Menü-Screens:

#### MainMenu
- Neues Spiel
- Spiel Laden
- Optionen
- Credits
- Beenden

#### PauseMenu
- Weiterspielen
- Speichern
- Optionen
- Hauptmenü

#### InventoryMenu
- Item-Liste mit Scrolling
- Item-Details
- Benutzen/Ablegen
- Kapazitäts-Anzeige

#### ShopMenu
- Kaufen/Verkaufen Tabs
- Item-Liste
- Preis-Anzeige
- Geld-Anzeige

#### UpgradeMenu
- Verfügbare Upgrades
- Kosten und Beschreibung
- Kauf-Funktion

#### StatsMenu
- Spielzeit
- Gesammeltes Pfand
- Verdientes Geld
- Verkaufte Items
- Achievements

#### OptionsMenu
- Lautstärke-Slider
- Vollbild-Checkbox
- Weitere Einstellungen

### 6. UIManager (`ui_manager.py`)

Zentrale Verwaltung aller UI-Komponenten:

```python
# Initialisierung
ui_manager = UIManager(screen)

# Menüs
ui_manager.show_menu('inventory')
ui_manager.hide_menu('inventory')
ui_manager.toggle_menu('pause')

# Dialoge
ui_manager.show_message("Titel", "Text")
ui_manager.show_confirm("Titel", "Text", on_confirm, on_cancel)
ui_manager.show_conversation("NPC", "Dialog", choices)

# Notifications
ui_manager.notify("Nachricht!", 3000, 'success')

# HUD Updates
ui_manager.update_hud_money(100.50)
ui_manager.update_hud_energy(75)
ui_manager.update_hud_time(14, 30, 1)

# Game Loop
ui_manager.update(events, dt)
ui_manager.draw()
```

## Tastenbelegung

### Während des Spiels
- `ESC`: Pause-Menü
- `I`: Inventar
- `TAB`: Statistiken
- `F3`: Debug-Overlay

### Im Demo
- `1-4`: Test-Notifications
- `5-7`: Test-Dialoge
- `8`: Demo-Simulation
- `9`: Inventar
- `0`: Shop
- `U`: Upgrades

## Verwendung

### Basis-Setup

```python
import pygame
from src.ui import UIManager

# Pygame initialisieren
pygame.init()
screen = pygame.display.set_mode((1280, 720))

# UI-Manager erstellen
ui_manager = UIManager(screen)

# Game Loop
running = True
clock = pygame.time.Clock()

while running:
    events = pygame.event.get()
    for event in events:
        if event.type == pygame.QUIT:
            running = False

    # Update
    dt = clock.tick(60) / 1000.0
    ui_manager.update(events, dt)

    # Draw
    screen.fill((20, 20, 25))
    ui_manager.draw()
    pygame.display.flip()

pygame.quit()
```

### Demo ausführen

```bash
python ui_demo.py
```

## Features

### ✅ Implementiert

- Vollständiges Widget-System
- Modales Dialog-System
- Toast-Notifications
- HUD mit Echtzeit-Updates
- Mehrere Menü-Screens
- Inventar-Verwaltung
- Shop-Interface
- Upgrade-System
- Statistiken-Anzeige
- Optionen-Menü
- Debug-Overlay
- Smooth Animationen
- Hover-Effekte
- Keyboard-Navigation

### 🔄 Erweiterbar

- Custom Widgets
- Animationen
- Themes/Skins
- Lokalisierung
- Gamepad-Support
- Sound-Effekte
- Tooltips
- Drag & Drop
- Context-Menüs

## Technische Details

### Abhängigkeiten
- Python 3.7+
- Pygame 2.0+

### Performance
- ~60 FPS konstant
- Effizientes Rendering
- Widget-Caching
- Event-basiertes Update-System

### Architektur
```
src/ui/
├── __init__.py         # Package exports
├── ui_manager.py       # Zentrale Verwaltung
├── styles.py           # Farben, Fonts, Styles
├── widgets.py          # UI-Komponenten
├── dialogs.py          # Dialog-Boxen
├── hud.py              # Heads-Up-Display
└── menus.py            # Menü-Screens
```

## Best Practices

### Widget-Erstellung
```python
# Immer Rect verwenden
rect = pygame.Rect(x, y, width, height)
widget = Widget(rect)

# Events in Update-Loop
widget.update(events)

# Zeichnen
widget.draw(surface)
```

### Callback-Pattern
```python
def on_button_click():
    print("Clicked!")

button = Button(rect, "Click", callback=on_button_click)
```

### State-Management
```python
# Prüfe UI-Zustand
if ui_manager.is_ui_blocking():
    # Blockiere Game-Input
    pass

# Game State
state = ui_manager.get_game_state()
# 'main_menu', 'playing', 'paused'
```

## Troubleshooting

### Fonts nicht gefunden
```python
# Fonts.init() wird automatisch aufgerufen beim Import
# Falls Probleme: Pygame neuinstallieren
```

### Performance-Probleme
```python
# Debug-Overlay aktivieren (F3)
# FPS überwachen
# Zu viele Widgets? -> Pagination/Scrolling nutzen
```

### Transparenz-Probleme
```python
# Surface mit SRCALPHA erstellen
surface = pygame.Surface((w, h), pygame.SRCALPHA)
```

## Lizenz

Teil des Pfandtycoon-Projekts.

## Credits

Entwickelt mit Python & Pygame für eine düstere, atmosphärische Pfandsammler-Erfahrung.
