"""
Audio-System für Pfandtycoon
Prozedurale Sound-Generierung, Musik, SFX und Ambient-Sounds
"""

from .audio_generator import AudioGenerator
from .sound_manager import (
    SoundManager,
    get_sound_manager,
    initialize_sound_system,
    shutdown_sound_system
)
from .music_system import MusicSystem, MusicTrack
from .sfx import SFXManager, SFXCategory, SoundEvent
from .ambient import (
    AmbientSystem,
    AmbientProfile,
    AmbientLayer,
    WeatherSoundController
)

__all__ = [
    # Audio Generator
    'AudioGenerator',

    # Sound Manager
    'SoundManager',
    'get_sound_manager',
    'initialize_sound_system',
    'shutdown_sound_system',

    # Music System
    'MusicSystem',
    'MusicTrack',

    # SFX System
    'SFXManager',
    'SFXCategory',
    'SoundEvent',

    # Ambient System
    'AmbientSystem',
    'AmbientProfile',
    'AmbientLayer',
    'WeatherSoundController',
]

# Versions-Info
__version__ = '1.0.0'
__author__ = 'Pfandtycoon Team'
__description__ = 'Prozedurales Audio-System mit Sound-Management, Musik und Ambient-Sounds'


# Convenience-Funktion für schnelle Integration
def create_audio_system(enable_sound: bool = True):
    """
    Erstellt und initialisiert ein komplettes Audio-System

    Args:
        enable_sound: Sound aktivieren

    Returns:
        Dictionary mit allen System-Komponenten
    """
    # Sound Manager
    sound_manager = get_sound_manager()
    sound_manager.enabled = enable_sound

    if enable_sound:
        success = sound_manager.initialize()
        if not success:
            print("[Audio] Sound-System konnte nicht initialisiert werden")
            enable_sound = False

    # Musik-System
    music_system = MusicSystem(sound_manager) if enable_sound else None

    # SFX-Manager
    sfx_manager = SFXManager(sound_manager) if enable_sound else None

    # Ambient-System
    ambient_system = AmbientSystem(sound_manager) if enable_sound else None
    if ambient_system and enable_sound:
        ambient_system.start()

    # Sound-Event-System
    sound_events = SoundEvent(sfx_manager) if enable_sound and sfx_manager else None

    return {
        'sound_manager': sound_manager,
        'music': music_system,
        'sfx': sfx_manager,
        'ambient': ambient_system,
        'events': sound_events,
        'enabled': enable_sound
    }


def preload_common_sounds(audio_system: dict):
    """
    Lädt häufig verwendete Sounds vor

    Args:
        audio_system: Audio-System Dictionary von create_audio_system()
    """
    if not audio_system.get('enabled'):
        return

    sound_manager = audio_system.get('sound_manager')
    if not sound_manager:
        return

    common_sounds = [
        # UI
        'ui_click',
        'ui_hover',
        'ui_back',

        # Gameplay
        'bottle_collect',
        'bottle_drop',
        'money_receive',
        'money_spend',

        # Notifications
        'notification_positive',
        'notification_negative',
        'notification_neutral',
        'notification_warning',

        # Cannabis
        'plant_water',
        'police_siren',

        # Movement
        'footstep',
    ]

    sound_manager.preload_sounds(common_sounds)
    print(f"[Audio] {len(common_sounds)} häufige Sounds vorgeladen")


def set_all_volumes(audio_system: dict, master: float = None,
                   music: float = None, sfx: float = None, ambient: float = None):
    """
    Setzt alle Lautstärken auf einmal

    Args:
        audio_system: Audio-System Dictionary
        master: Master-Lautstärke (0.0-1.0)
        music: Musik-Lautstärke (0.0-1.0)
        sfx: SFX-Lautstärke (0.0-1.0)
        ambient: Ambient-Lautstärke (0.0-1.0)
    """
    sound_manager = audio_system.get('sound_manager')
    if not sound_manager:
        return

    if master is not None:
        sound_manager.set_master_volume(master)
    if music is not None:
        sound_manager.set_music_volume(music)
    if sfx is not None:
        sound_manager.set_sfx_volume(sfx)
    if ambient is not None:
        sound_manager.set_ambient_volume(ambient)


def get_audio_stats(audio_system: dict) -> dict:
    """
    Gibt Statistiken über alle Audio-Systeme zurück

    Args:
        audio_system: Audio-System Dictionary

    Returns:
        Dictionary mit Statistiken
    """
    stats = {
        'enabled': audio_system.get('enabled', False),
    }

    if sound_manager := audio_system.get('sound_manager'):
        stats['sound_manager'] = sound_manager.get_stats()

    if music_system := audio_system.get('music'):
        stats['music'] = music_system.get_stats()

    if sfx_manager := audio_system.get('sfx'):
        stats['sfx'] = sfx_manager.get_stats()

    if ambient_system := audio_system.get('ambient'):
        stats['ambient'] = ambient_system.get_stats()

    return stats


# Beispiel-Integration für Game-Loop
class AudioManager:
    """
    Vereinfachte Audio-Manager-Klasse für einfache Integration
    Wrapper um alle Audio-Systeme
    """

    def __init__(self, enable_sound: bool = True):
        self.systems = create_audio_system(enable_sound)
        self.enabled = self.systems['enabled']

        # Shortcuts zu Subsystemen
        self.sound = self.systems.get('sound_manager')
        self.music = self.systems.get('music')
        self.sfx = self.systems.get('sfx')
        self.ambient = self.systems.get('ambient')
        self.events = self.systems.get('events')

    def initialize(self) -> bool:
        """Initialisiert das Audio-System"""
        if not self.enabled:
            return False

        # Häufige Sounds vorladen
        preload_common_sounds(self.systems)

        return True

    def shutdown(self):
        """Beendet das Audio-System sauber"""
        if self.ambient:
            self.ambient.stop()

        if self.music:
            self.music.stop(fade_out=True)

        if self.sound:
            self.sound.shutdown()

    def update(self, dt: float, game_state: dict = None):
        """
        Update-Methode für Game-Loop

        Args:
            dt: Delta-Zeit in Sekunden
            game_state: Aktueller Spielzustand (optional)
        """
        if not self.enabled:
            return

        # Hier könnten zeitbasierte Updates durchgeführt werden
        # z.B. automatische Musik-Wechsel, Ambient-Anpassungen, etc.

        if game_state:
            # Beispiel: Musik basierend auf Spielzustand
            if self.music:
                time_of_day = game_state.get('time_of_day', 'day')
                if time_of_day in ['night', 'evening']:
                    # Nacht-Musik
                    if self.music.current_track != 'night_theme':
                        self.music.play_for_context('night', loop=True, fade_in=True)
                else:
                    # Tag-Musik
                    if self.music.current_track not in ['day_theme_upbeat', 'day_theme_neutral']:
                        self.music.play_for_context('day', loop=True, fade_in=True)

            # Beispiel: Ambient basierend auf Location
            if self.ambient:
                location = game_state.get('location')
                is_indoor = game_state.get('is_indoor', False)

                if location:
                    self.ambient.set_location(location, is_indoor)

                # Wetter
                weather = game_state.get('weather')
                if weather:
                    weather_intensity = game_state.get('weather_intensity', 0.7)
                    self.ambient.set_weather(weather, weather_intensity)

    def play_ui_sound(self, action: str, volume: float = 1.0):
        """Spielt einen UI-Sound"""
        if self.sfx:
            self.sfx.play('ui', action, volume)

    def play_gameplay_sound(self, category: str, action: str,
                           volume: float = 1.0, position: tuple = None):
        """Spielt einen Gameplay-Sound"""
        if self.sfx:
            self.sfx.play(category, action, volume, position)

    def trigger_event(self, event_name: str, data: dict = None):
        """Triggert ein Sound-Event"""
        if self.events:
            self.events.trigger(event_name, data)

    def set_volumes(self, master: float = None, music: float = None,
                   sfx: float = None, ambient: float = None):
        """Setzt Lautstärken"""
        set_all_volumes(self.systems, master, music, sfx, ambient)

    def get_stats(self) -> dict:
        """Gibt Statistiken zurück"""
        return get_audio_stats(self.systems)

    def enable(self):
        """Aktiviert Sound"""
        if self.sound:
            self.sound.enabled = True
            self.enabled = True

    def disable(self):
        """Deaktiviert Sound"""
        if self.sound:
            self.sound.enabled = False
            self.enabled = False

            # Alle Sounds stoppen
            if self.music:
                self.music.stop(fade_out=False)
            if self.ambient:
                self.ambient.stop_all_layers(fade_out=False)
            self.sound.stop_all()


# Beispiel-Nutzung in einem Kommentar für Entwickler
"""
Beispiel-Integration in das Hauptspiel:

```python
from src.audio import AudioManager

class Game:
    def __init__(self):
        # Audio-System erstellen
        self.audio = AudioManager(enable_sound=True)
        self.audio.initialize()

    def run(self):
        # Musik starten
        self.audio.music.play_for_context('menu', loop=True)

        # Game-Loop
        while self.running:
            dt = self.clock.tick(60) / 1000.0

            # Audio updaten
            game_state = {
                'time_of_day': self.time_of_day,
                'location': self.player.location,
                'is_indoor': self.player.is_indoor,
                'weather': self.weather.current,
                'weather_intensity': self.weather.intensity,
            }
            self.audio.update(dt, game_state)

            # UI-Sounds
            if button_clicked:
                self.audio.play_ui_sound('click')

            # Gameplay-Sounds
            if bottle_collected:
                self.audio.play_gameplay_sound('bottles', 'collect',
                                              position=(player.x, player.y))

            # Events
            if level_up:
                self.audio.trigger_event('level_up', {'level': new_level})

    def shutdown(self):
        self.audio.shutdown()
```

Lautstärke-Einstellungen:
```python
# Alle Lautstärken setzen
audio.set_volumes(master=0.7, music=0.5, sfx=0.8, ambient=0.4)

# Einzelne Lautstärke
audio.sound.set_music_volume(0.6)
```

Direkte Sound-Kontrolle:
```python
# UI-Sounds
audio.sfx.ui_click()
audio.sfx.ui_hover()

# Gameplay-Sounds
audio.sfx.bottle_collect(position=(x, y))
audio.sfx.money_receive(amount=10)
audio.sfx.police_siren(position=(x, y))

# Benachrichtigungen
audio.sfx.notify_positive()
audio.sfx.achievement_unlocked()
```

Musik-Kontrolle:
```python
# Kontext-basiert
audio.music.play_for_context('day')
audio.music.play_for_context('tension')

# Direkt
audio.music.play_track('night_theme', loop=True)
audio.music.stop(fade_out=True)
```

Ambient-Kontrolle:
```python
# Profil setzen
audio.ambient.set_profile('city_day', fade=True)

# Wetter
audio.ambient.set_weather('rain', intensity=0.8)

# Tageszeit
audio.ambient.set_time_of_day('night')

# Location
audio.ambient.set_location('park', is_indoor=False)
```
"""
