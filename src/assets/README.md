# Pfandtycoon Asset-System

Prozedurale Grafik-Generierung für Pfandtycoon - Alle visuellen Assets werden zur Laufzeit generiert.

## Übersicht

Da wir keine externen Bild- oder Audio-Dateien einbinden können, verwendet Pfandtycoon ein vollständig prozedurales Asset-System. Alle Sprites, Icons, Hintergründe und Partikeleffekte werden mit pygame zur Laufzeit generiert.

## Komponenten

### Core-System

- **`asset_manager.py`** (6.117 Zeilen)
  - Zentrale Asset-Verwaltung
  - Intelligentes Caching-System
  - Asset-Registrierung und Abruf
  - Cache-Statistiken und Performance-Optimierung

- **`sprite_generator.py`** (8.222 Zeilen)
  - Basis-Klasse für alle Generatoren
  - Gemeinsame Zeichenfunktionen
  - Farbpalette für düstere Atmosphäre
  - Utility-Funktionen (Gradient, Schatten, etc.)

### Sprite-Generatoren

- **`bottle_sprites.py`** (8.659 Zeilen)
  - Generiert Pfandflaschen-Sprites
  - Typen: Einweg-Plastik, Mehrweg-Glas, Mehrweg-Plastik, Dosen, Bierflaschen
  - Zustandssystem (perfekt bis beschädigt)
  - Realistische Details (Label, Verschluss, Glanzeffekte)

- **`character_sprites.py`** (7.910 Zeilen)
  - Generiert Spieler-Charaktere und NPCs
  - Verschiedene Zustände (idle, walking, collecting, drinking, tired, happy, sad)
  - 6 verschiedene Hauttöne
  - Kleidungsstile (casual, hoodie, jacket, dirty)
  - Detaillierte Anatomie (Kopf, Körper, Arme, Beine)

- **`cannabis_sprites.py`** (11.623 Zeilen)
  - Generiert Cannabis-Pflanzen in verschiedenen Wachstumsstadien
  - Stadien: seed, seedling, vegetative, flowering, mature
  - Strain-Farben (green, purple, yellow)
  - Gesundheitssystem
  - Detaillierte Pflanzen-Anatomie (Blätter, Blüten, Trichome)

- **`ui_icons.py`** (13.667 Zeilen)
  - Generiert UI-Icons und Symbole
  - Über 30 verschiedene Icon-Typen
  - Anpassbare Farben und Hintergründe
  - Icons: money, bottle, cannabis, health, energy, time, warning, info, success, error, settings, inventory, map, stats, quest, save, load, exit, plus, minus, close, menu, arrows, lock, unlock, star, heart

- **`background_generator.py`** (15.880 Zeilen)
  - Generiert Hintergründe und Locations
  - Locations: street, park, supermarket, trainstation, apartment, growroom, dealer_spot, police_station
  - Tageszeiten (dawn, day, dusk, night)
  - Wetterunterstützung
  - Detaillierte Umgebungen mit Objekten

- **`particle_effects.py`** (12.256 Zeilen)
  - Partikel-System für dynamische Effekte
  - Wetter-Effekte (Regen, Schnee)
  - Spiel-Effekte (Rauch, Funken, Geld, Sammeln, Level-Up)
  - Physik-basierte Partikel (Schwerkraft, Geschwindigkeit, Lebensdauer)

### Initialisierung

- **`__init__.py`** (4.024 Zeilen)
  - Export aller Klassen und Funktionen
  - Convenience-Funktionen für häufig verwendete Assets
  - System-Initialisierung

## Verwendung

### Grundlegende Initialisierung

```python
from src.assets import initialize_asset_system

# Asset-System initialisieren
asset_manager = initialize_asset_system()
```

### Assets abrufen

```python
from src.assets import (
    get_bottle_sprite,
    get_character_sprite,
    get_cannabis_sprite,
    get_ui_icon,
    get_background
)

# Flasche
bottle = get_bottle_sprite('einweg_plastik', size=(32, 48), condition=1.0)

# Charakter
character = get_character_sprite(state='walking', size=(32, 48))

# Cannabis-Pflanze
plant = get_cannabis_sprite(stage='mature', health=1.0, strain_color='purple')

# UI-Icon
icon = get_ui_icon('money', size=(24, 24))

# Hintergrund
bg = get_background('street', size=(800, 600), time_of_day='night')
```

### Partikel-Effekte

```python
from src.assets import RainEffect, SnowEffect, CollectionEffect

# Regen-Effekt
rain = RainEffect(screen_width, screen_height, intensity=1.0)

# In der Game-Loop
rain.update(dt)
rain.draw(screen)
```

### Direkter Asset-Manager-Zugriff

```python
from src.assets import get_asset_manager, AssetType

manager = get_asset_manager()

# Asset abrufen
sprite = manager.get_asset(
    AssetType.BOTTLE,
    "bottle_einweg",
    size=(32, 48),
    bottle_type='einweg_plastik',
    condition=0.8
)

# Cache-Statistiken
info = manager.get_cache_info()
print(f"Cache-Größe: {info['size']}")
print(f"Hit-Rate: {info['hit_rate']:.1f}%")
```

## Farbpalette

Das System verwendet eine konsistente Farbpalette für die düstere Atmosphäre:

- **Hintergründe**: Dunkle Grautöne (20-60)
- **Akzente**: Rot, Grün, Blau, Gelb, Lila (gedämpft)
- **Materialien**: Beton, Rost, Glas, Plastik, Metall
- **UI**: Helles Grau für Text, dunkles für Hintergrund

## Features

### Caching-System

- Automatisches Caching aller generierten Assets
- Cache-Key basierend auf allen Parametern
- Hit-Rate-Tracking für Performance-Analyse
- Speicher-effizient

### Prozedurale Generierung

- Keine externen Dateien benötigt
- Anpassbar zur Laufzeit
- Konsistente Optik
- Skalierbar

### Performance

- Lazy Loading: Assets werden nur bei Bedarf generiert
- Caching verhindert redundante Generierung
- Optimierte Zeichenroutinen
- Skalierung nutzt pygame-Optimierungen

## Demo

Führe das Demo-Skript aus, um alle Asset-Typen zu sehen:

```bash
python examples/asset_demo.py
```

**Steuerung:**
- `LEERTASTE`: Nächste Demo
- `R`: Regen hinzufügen (in Wetter-Demo)
- `S`: Schnee hinzufügen (in Wetter-Demo)
- `C`: Partikel löschen
- `ESC`: Beenden

## Erweiterung

### Neuen Asset-Typ hinzufügen

1. Erstelle einen neuen Generator (erbt von `SpriteGenerator`)
2. Implementiere die `generate()`-Methode
3. Registriere den Generator im Asset-Manager
4. Erstelle eine Convenience-Funktion in `__init__.py`

Beispiel:

```python
class MyCustomGenerator(SpriteGenerator):
    def generate(self, asset_id: str, size: Tuple[int, int], **kwargs):
        surface = self.create_surface(size, transparent=True)
        # Zeichne dein Asset
        return surface

# In initialize_asset_system()
manager.register_generator(AssetType.CUSTOM, MyCustomGenerator())
```

## Statistiken

- **Gesamte Codezeilen**: ~2.500
- **Anzahl Dateien**: 9
- **Generatoren**: 6
- **Partikel-Effekte**: 7+
- **UI-Icons**: 30+
- **Location-Typen**: 8+
- **Flaschentypen**: 5+

## Performance-Tipps

1. **Preloading**: Lade häufig verwendete Assets beim Start vor
2. **Größen standardisieren**: Verwende konsistente Größen für besseres Caching
3. **Cache warm halten**: Vermeide `clear_cache()` während des Spiels
4. **Batch-Generierung**: Generiere ähnliche Assets zusammen

## Kompatibilität

- **Python**: 3.7+
- **pygame**: 2.0+
- **Plattformen**: Linux, Windows, macOS

## Lizenz

Teil des Pfandtycoon-Projekts
