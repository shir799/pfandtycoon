# Pfandtycoon Audio-System

## Übersicht

Das Pfandtycoon Audio-System ist ein vollständig prozedurales Sound-System, das **keine externen Audio-Dateien** benötigt. Alle Sounds werden zur Laufzeit programmatisch generiert.

## Features

### 1. Prozedurale Audio-Generierung
- **Sinuswellen** für Töne und Melodien
- **Rauschen** (White, Pink, Brown) für Ambient-Sounds
- **Akkorde** für Musik
- **Envelope-System** (Attack, Decay, Sustain, Release)
- **Frequenz-Synthese** für verschiedene Instrumente und Effekte

### 2. Sound-Manager
- **Zentrales Sound-Management**
- **Sound-Caching** für Performance
- **Channel-Management** (32 parallele Sounds)
- **Lautstärke-Kontrolle**
  - Master-Volume
  - Musik-Volume
  - SFX-Volume
  - Ambient-Volume
- **Fade-In/Out** für sanfte Übergänge
- **3D-Audio** mit Stereo-Panning

### 3. Musik-System
- **Kontext-basierte Musik**
  - Menu-Theme
  - Tag-Musik (verschiedene Stile)
  - Nacht-Musik
  - Spannungs-Musik
  - Location-spezifische Tracks
- **Crossfading** zwischen Tracks
- **Prozedurale Akkord-Progressionen**
- **Verschiedene Moods** (upbeat, melancholic, tense, relaxed)
- **Loop-Support**

### 4. Sound-Effekte (SFX)
Organisiert in Kategorien:

#### UI-Sounds
- Click, Hover, Back
- Menu-Navigation
- Dialog-Sounds

#### Gameplay-Sounds
- Flaschen sammeln/abgeben
- Geld erhalten/ausgeben
- Items aufheben/platzieren

#### Notifications
- Positive/Negative Benachrichtigungen
- Warnungen
- Achievements
- Level-Up

#### Cannabis-Sounds
- Pflanzen gießen
- Polizei-Sirenen
- Ernte-Sounds

#### Bewegung
- Schritte (anpassbar an Untergrund)

### 5. Ambient-Sound-System
- **Profile-basiert**
  - Stadt (Tag/Nacht)
  - Park (Tag/Nacht)
  - Indoor/Home
- **Wetter-Integration**
  - Regen (verschiedene Intensitäten)
  - Sturm
  - Wind
  - Nebel
- **Tageszeit-Anpassung**
- **Layering-System** (mehrere Ambient-Schichten)
- **Loopbare Sounds** mit seamless Transitions

### 6. Event-System
- **Event-Handler** für Spiel-Events
- **Automatische Sound-Trigger**
- **Einfache Integration** mit Gameplay-Code

## Datei-Struktur

```
src/audio/
├── __init__.py              # Hauptmodul, AudioManager
├── audio_generator.py       # Prozedurale Sound-Generierung
├── sound_manager.py         # Zentrale Sound-Verwaltung
├── music_system.py          # Musik-Management
├── sfx.py                   # Sound-Effekte
└── ambient.py               # Ambient-Sounds

audio_demo.py                # Demo-Anwendung
AUDIO_SYSTEM.md              # Diese Dokumentation
```

## Installation & Abhängigkeiten

```bash
# Erforderliche Pakete
pip install pygame numpy
```

## Schnellstart

### Basis-Integration

```python
from src.audio import AudioManager

# Audio-System erstellen und initialisieren
audio = AudioManager(enable_sound=True)
audio.initialize()

# Musik starten
audio.music.play_for_context('day', loop=True)

# Sound-Effekte
audio.sfx.ui_click()
audio.sfx.bottle_collect()
audio.sfx.money_receive(amount=10)

# Ambient-Sounds
audio.ambient.set_location('city', is_indoor=False)
audio.ambient.set_weather('rain', intensity=0.7)

# Cleanup beim Beenden
audio.shutdown()
```

### Erweiterte Nutzung

```python
# 3D-Audio
audio.sound.update_listener_position(player.x, player.y)
audio.sound.play_sound_at('bottle_collect', bottle.x, bottle.y)

# Event-basierte Sounds
audio.trigger_event('level_up', {'level': 5})
audio.trigger_event('achievement_unlocked', {'name': 'Bottle Collector'})

# Lautstärke-Anpassungen
audio.set_volumes(master=0.7, music=0.5, sfx=0.8, ambient=0.4)

# Game-Loop Integration
def game_loop():
    while running:
        dt = clock.tick(60) / 1000.0

        game_state = {
            'time_of_day': current_time,
            'location': player.location,
            'is_indoor': player.is_indoor,
            'weather': weather.current,
        }

        audio.update(dt, game_state)
```

## Sound-Katalog

### UI-Sounds
| Sound | Beschreibung | Verwendung |
|-------|-------------|-----------|
| `ui_click` | Standard-Click | Button-Klick |
| `ui_hover` | Leiser Hover | Mouse-Over |
| `ui_back` | Zurück-Sound | Back-Button |

### Gameplay-Sounds
| Sound | Beschreibung | Verwendung |
|-------|-------------|-----------|
| `bottle_collect` | Glas-Klirren | Flasche sammeln |
| `bottle_drop` | Leises Klirren | Flasche ablegen |
| `bottle_return` | Mehrere Flaschen | Rückgabe-Automat |
| `money_receive` | Münz-Sound | Geld erhalten |
| `money_spend` | Gedämpfter Coin | Geld ausgeben |

### Notifications
| Sound | Beschreibung | Verwendung |
|-------|-------------|-----------|
| `notification_positive` | Aufsteigender Akkord | Erfolg |
| `notification_negative` | Absteigender Akkord | Fehler |
| `notification_neutral` | Einzelner Ton | Information |
| `notification_warning` | Repetitiver Ton | Warnung |

### Cannabis-Sounds
| Sound | Beschreibung | Verwendung |
|-------|-------------|-----------|
| `plant_water` | Wasser-Geräusch | Pflanzen gießen |
| `police_siren` | Alternierende Töne | Polizei-Warnung |

### Ambient-Sounds
| Sound | Beschreibung | Verwendung |
|-------|-------------|-----------|
| `rain` | Rauschen + Filter | Regen-Effekt |
| `wind` | Tiefes Rauschen | Wind-Effekt |
| `ambient_city` | Tieffrequent | Stadt-Atmosphäre |
| `ambient_park` | Mittelfrequent | Park-Atmosphäre |
| `ambient_night` | Sehr tief | Nacht-Stimmung |
| `ambient_indoor` | Minimales Rauschen | Indoor-Ambiente |

## Musik-Tracks

### Kontext-basierte Tracks

| Kontext | Track | Mood | Tempo |
|---------|-------|------|-------|
| `menu` | Menu-Theme | Upbeat | 100 BPM |
| `day` | Day-Theme | Upbeat/Neutral | 90-120 BPM |
| `night` | Night-Theme | Relaxed | 50-60 BPM |
| `tension` | Tension-Theme | Tense | 140-160 BPM |
| `success` | Success-Theme | Upbeat | 130 BPM |
| `failure` | Failure-Theme | Melancholic | 70 BPM |

## Ambient-Profile

### Vordefinierte Profile

| Profil | Beschreibung | Layers |
|--------|-------------|--------|
| `city_day` | Stadt bei Tag | City-Ambient |
| `city_night` | Stadt bei Nacht | Night-Ambient (leiser) |
| `park_day` | Park bei Tag | Park-Ambient + Wind |
| `park_night` | Park bei Nacht | Night-Ambient + leichter Wind |
| `indoor` | Indoor-Locations | Minimales Ambiente |
| `home` | Zuhause | Sehr leises Ambiente |

## API-Referenz

### AudioManager

```python
audio = AudioManager(enable_sound=True)

# Initialisierung
audio.initialize() -> bool

# Shutdown
audio.shutdown()

# Update (in Game-Loop)
audio.update(dt: float, game_state: dict)

# Sub-Systeme
audio.sound    # SoundManager
audio.music    # MusicSystem
audio.sfx      # SFXManager
audio.ambient  # AmbientSystem
audio.events   # SoundEvent

# Convenience-Methoden
audio.play_ui_sound(action, volume)
audio.play_gameplay_sound(category, action, volume, position)
audio.trigger_event(event_name, data)
audio.set_volumes(master, music, sfx, ambient)
audio.get_stats() -> dict
audio.enable()
audio.disable()
```

### SFXManager

```python
sfx = audio.sfx

# Generische Play-Methode
sfx.play(category, action, volume, position, ignore_cooldown)

# Convenience-Methoden
sfx.ui_click(volume)
sfx.ui_hover(volume)
sfx.bottle_collect(volume, position)
sfx.money_receive(amount, volume)
sfx.notify_positive(volume)
sfx.level_up(volume)
sfx.police_siren(volume, position)
# ... und viele mehr

# Sound-Sequenzen
sfx.play_sequence([(category, action, volume), ...], delay)

# Custom Sounds
sfx.add_custom_sound(category, action, sound_id)
```

### MusicSystem

```python
music = audio.music

# Kontext-basiert
music.play_for_context(context, loop, fade_in)

# Direkt
music.play_track(track_name, loop, fade_in, crossfade)

# Kontrolle
music.stop(fade_out)
music.pause()
music.resume()

# Status
music.is_playing() -> bool
music.get_current_track() -> str

# Custom Tracks
music.add_custom_track(track, contexts)
```

### AmbientSystem

```python
ambient = audio.ambient

# Profile
ambient.set_profile(profile_name, fade)

# Wetter
ambient.set_weather(weather, intensity)
# weather: 'clear', 'rain', 'storm', 'wind', 'fog'

# Tageszeit
ambient.set_time_of_day(time)
# time: 'morning', 'day', 'evening', 'night'

# Location
ambient.set_location(location, is_indoor)

# Layer-Kontrolle
ambient.set_layer_volume(layer_name, volume)
ambient.mute_layer(layer_name)
ambient.unmute_layer(layer_name, volume)

# Zufällige Sounds
ambient.add_random_sound(sound_id, min_interval, max_interval, volume)
```

### SoundEvent

```python
events = audio.events

# Event registrieren
events.register(event_name, handler_function)

# Event triggern
events.trigger(event_name, data)

# Event entfernen
events.unregister(event_name)
```

## Performance-Optimierung

### Sound-Caching
```python
# Häufig verwendete Sounds vorladen
common_sounds = [
    'ui_click', 'bottle_collect', 'money_receive'
]
audio.sound.preload_sounds(common_sounds)
```

### Channel-Management
- Standard: 32 parallele Channels
- Automatisches Channel-Finding
- Alte Channels werden recycelt

### Cooldown-System
```python
# Verhindert Sound-Spam
sfx.set_cooldown(0.1)  # 100ms zwischen gleichen Sounds
```

## Integration mit anderen Systemen

### Wetter-System
```python
from src.audio.ambient import WeatherSoundController

weather_controller = WeatherSoundController(
    ambient_system=audio.ambient,
    weather_system=game.weather
)

# Automatische Synchronisierung
weather_controller.enable_dynamic_weather(interval=30.0)
```

### Event-System
```python
# Story-Events
story_engine.register_callback('dialog_start',
    lambda: audio.events.trigger('dialog_start'))

# Progression-Events
level_system.on_level_up(
    lambda level: audio.events.trigger('level_up', {'level': level}))
```

### Location-System
```python
# Bei Location-Wechsel
def change_location(new_location, is_indoor):
    audio.ambient.set_location(new_location, is_indoor)

    # Location-spezifische Musik
    if new_location == 'home':
        audio.music.play_for_context('location_home', loop=True)
```

## Demo-Anwendung

```bash
# Demo ausführen
python audio_demo.py
```

Die Demo zeigt:
1. Sound-Generierung (alle Sound-Typen)
2. Musik-System (verschiedene Tracks)
3. Ambient-System (Profile, Wetter)
4. 3D-Audio (Stereo-Panning)
5. Lautstärke-Kontrolle (Fade-In/Out)
6. Event-System (Game-Events)
7. Komplexes Szenario (Gameplay-Simulation)
8. System-Statistiken

## Troubleshooting

### Sound funktioniert nicht
```python
# 1. Prüfe ob initialisiert
if not audio.enabled:
    print("Sound deaktiviert")

# 2. Prüfe Lautstärken
stats = audio.get_stats()
print(stats)

# 3. Teste einzelnen Sound
audio.sound.play_sound('ui_click', volume=1.0)
```

### Keine Musik
```python
# Prüfe Musik-Status
print(audio.music.is_playing())
print(audio.music.get_current_track())

# Musik-Lautstärke erhöhen
audio.sound.set_music_volume(1.0)
```

### Performance-Probleme
```python
# Reduziere Channels
pygame.mixer.set_num_channels(16)

# Deaktiviere Pitch-Variation
audio.sfx.enable_pitch_variation(False)

# Cache leeren
audio.sound.clear_cache()
```

## Erweiterungen

### Custom Sound hinzufügen
```python
# Neue Sound-ID in audio_generator.py hinzufügen
def _generate_sound(self, sound_id: str):
    if sound_id == 'custom_sound':
        return self.generator.generate_tone(440, 0.5)
```

### Custom Musik-Track
```python
from src.audio import MusicTrack

# Track erstellen
custom_track = MusicTrack(
    name='custom_theme',
    tempo=110,
    key='Am',
    mood='melancholic',
    duration=40.0
)

# Hinzufügen
audio.music.add_custom_track(custom_track, contexts=['custom_context'])

# Abspielen
audio.music.play_track('custom_theme', loop=True)
```

### Custom Ambient-Profil
```python
from src.audio import AmbientProfile, AmbientLayer

# Profil erstellen
profile = AmbientProfile('custom_location')

# Layers hinzufügen
profile.add_layer(AmbientLayer(
    'base', 'ambient_city', base_volume=0.4, loop=True
))
profile.add_layer(AmbientLayer(
    'wind', 'wind', base_volume=0.2, loop=True
))

# Hinzufügen
audio.ambient.add_custom_profile(profile)

# Aktivieren
audio.ambient.set_profile('custom_location')
```

## Best Practices

1. **Initialisierung**: Immer am Anfang des Spiels
2. **Shutdown**: Immer beim Beenden aufrufen
3. **Lautstärken**: Master-Volume für globale Kontrolle
4. **3D-Audio**: Listener-Position regelmäßig updaten
5. **Caching**: Häufige Sounds vorladen
6. **Events**: Event-System für lose Kopplung nutzen
7. **Fade**: Immer Fade-In/Out für sanfte Übergänge
8. **Cooldown**: Bei schnell wiederholten Sounds

## Credits

- **Prozedurale Audio-Generierung**: NumPy + Pygame
- **Sound-Design**: Mathematische Synthese
- **Inspiration**: Retro-Game-Audio, Chiptunes

## Lizenz

Teil des Pfandtycoon-Projekts

---

**Version**: 1.0.0
**Datum**: November 2025
**Status**: Production Ready
