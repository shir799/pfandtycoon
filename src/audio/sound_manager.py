"""
Sound Manager für Pfandtycoon
Zentrales System zur Verwaltung aller Audio-Funktionen
"""

import pygame
from typing import Optional, Dict, Tuple
import threading
import time
from .audio_generator import AudioGenerator


class SoundManager:
    """
    Haupt-Sound-Manager für das gesamte Spiel
    Verwaltet Musik, SFX, Ambient-Sounds und Lautstärke-Kontrolle
    """

    def __init__(self):
        self.enabled = True
        self.initialized = False

        # Lautstärke-Einstellungen (0.0 - 1.0)
        self.master_volume = 0.7
        self.music_volume = 0.5
        self.sfx_volume = 0.7
        self.ambient_volume = 0.4

        # Sound-Cache
        self.sound_cache: Dict[str, pygame.mixer.Sound] = {}
        self.channel_map: Dict[str, pygame.mixer.Channel] = {}

        # Audio Generator
        self.generator: Optional[AudioGenerator] = None

        # Fade-System
        self.fade_thread: Optional[threading.Thread] = None
        self.fade_active = False

        # Musik-System
        self.current_music: Optional[str] = None
        self.music_loop = True

        # 3D-Audio
        self.listener_pos: Tuple[float, float] = (0, 0)

    def initialize(self) -> bool:
        """
        Initialisiert das Sound-System

        Returns:
            True wenn erfolgreich, False bei Fehler
        """
        if not self.enabled:
            print("[Sound] Sound-System deaktiviert")
            return False

        try:
            # Pygame Mixer initialisieren
            pygame.mixer.pre_init(22050, -16, 2, 512)
            pygame.mixer.init()

            # Mehr Channels für parallele Sounds
            pygame.mixer.set_num_channels(32)

            # Audio Generator
            self.generator = AudioGenerator(sample_rate=22050)

            self.initialized = True
            print("[Sound] Sound-System erfolgreich initialisiert")
            return True

        except Exception as e:
            print(f"[Sound] Fehler beim Initialisieren: {e}")
            self.enabled = False
            return False

    def shutdown(self):
        """Beendet das Sound-System sauber"""
        if not self.initialized:
            return

        self.stop_all()
        if self.fade_thread and self.fade_thread.is_alive():
            self.fade_active = False
            self.fade_thread.join(timeout=1.0)

        pygame.mixer.quit()
        self.initialized = False
        print("[Sound] Sound-System heruntergefahren")

    def set_master_volume(self, volume: float):
        """Setzt die Master-Lautstärke (0.0 - 1.0)"""
        self.master_volume = max(0.0, min(1.0, volume))
        self._update_all_volumes()

    def set_music_volume(self, volume: float):
        """Setzt die Musik-Lautstärke (0.0 - 1.0)"""
        self.music_volume = max(0.0, min(1.0, volume))
        if pygame.mixer.music.get_busy():
            pygame.mixer.music.set_volume(self._get_effective_volume('music'))

    def set_sfx_volume(self, volume: float):
        """Setzt die SFX-Lautstärke (0.0 - 1.0)"""
        self.sfx_volume = max(0.0, min(1.0, volume))

    def set_ambient_volume(self, volume: float):
        """Setzt die Ambient-Lautstärke (0.0 - 1.0)"""
        self.ambient_volume = max(0.0, min(1.0, volume))

    def _get_effective_volume(self, category: str) -> float:
        """Berechnet die effektive Lautstärke für eine Kategorie"""
        if not self.enabled:
            return 0.0

        category_volume = {
            'music': self.music_volume,
            'sfx': self.sfx_volume,
            'ambient': self.ambient_volume
        }.get(category, 1.0)

        return self.master_volume * category_volume

    def _update_all_volumes(self):
        """Aktualisiert alle aktiven Lautstärken"""
        # Musik
        if pygame.mixer.music.get_busy():
            pygame.mixer.music.set_volume(self._get_effective_volume('music'))

        # Alle aktiven Channels
        for channel_name, channel in self.channel_map.items():
            if channel and channel.get_busy():
                category = self._get_channel_category(channel_name)
                channel.set_volume(self._get_effective_volume(category))

    def _get_channel_category(self, channel_name: str) -> str:
        """Bestimmt die Kategorie eines Channels"""
        if 'ambient' in channel_name:
            return 'ambient'
        elif 'music' in channel_name:
            return 'music'
        else:
            return 'sfx'

    def play_sound(self, sound_id: str, category: str = 'sfx',
                   volume: float = 1.0, loops: int = 0,
                   fade_ms: int = 0, pan: float = 0.0) -> Optional[pygame.mixer.Channel]:
        """
        Spielt einen Sound ab

        Args:
            sound_id: ID des Sounds
            category: 'sfx', 'ambient', 'music'
            volume: Relative Lautstärke (0.0-1.0)
            loops: Anzahl Wiederholungen (-1 für endlos)
            fade_ms: Fade-in Zeit in Millisekunden
            pan: Stereo-Panning (-1.0 links bis 1.0 rechts)

        Returns:
            Der verwendete Channel oder None
        """
        if not self.enabled or not self.initialized:
            return None

        try:
            # Sound aus Cache holen oder generieren
            sound = self.get_sound(sound_id)
            if not sound:
                print(f"[Sound] Sound '{sound_id}' nicht gefunden")
                return None

            # 3D-Panning anwenden wenn nötig
            if pan != 0.0:
                sound = self.generator.generate_3d_sound(sound, pan)

            # Channel finden
            channel = pygame.mixer.find_channel()
            if not channel:
                print("[Sound] Kein freier Channel verfügbar")
                return None

            # Lautstärke setzen
            effective_volume = self._get_effective_volume(category) * volume
            channel.set_volume(effective_volume)

            # Abspielen
            if fade_ms > 0:
                channel.play(sound, loops=loops, fade_ms=fade_ms)
            else:
                channel.play(sound, loops=loops)

            # Channel registrieren
            self.channel_map[sound_id] = channel

            return channel

        except Exception as e:
            print(f"[Sound] Fehler beim Abspielen von '{sound_id}': {e}")
            return None

    def get_sound(self, sound_id: str) -> Optional[pygame.mixer.Sound]:
        """
        Holt einen Sound aus dem Cache oder generiert ihn

        Args:
            sound_id: ID des Sounds

        Returns:
            pygame.mixer.Sound oder None
        """
        # Aus Cache holen
        if sound_id in self.sound_cache:
            return self.sound_cache[sound_id]

        # Neu generieren
        sound = self._generate_sound(sound_id)
        if sound:
            self.sound_cache[sound_id] = sound
        return sound

    def _generate_sound(self, sound_id: str) -> Optional[pygame.mixer.Sound]:
        """Generiert einen Sound basierend auf der ID"""
        if not self.generator:
            return None

        try:
            # UI-Sounds
            if sound_id == 'ui_click':
                return self.generator.generate_click(pitch=1.0)
            elif sound_id == 'ui_hover':
                return self.generator.generate_click(pitch=1.2, volume=0.2)
            elif sound_id == 'ui_back':
                return self.generator.generate_click(pitch=0.8)

            # Gameplay-Sounds
            elif sound_id == 'bottle_collect':
                return self.generator.generate_bottle_clink()
            elif sound_id == 'bottle_drop':
                return self.generator.generate_bottle_clink(volume=0.2)
            elif sound_id == 'money_receive':
                return self.generator.generate_coin_sound()
            elif sound_id == 'money_spend':
                return self.generator.generate_coin_sound(volume=0.2)

            # Notifications
            elif sound_id == 'notification_positive':
                return self.generator.generate_notification('positive')
            elif sound_id == 'notification_negative':
                return self.generator.generate_notification('negative')
            elif sound_id == 'notification_neutral':
                return self.generator.generate_notification('neutral')
            elif sound_id == 'notification_warning':
                return self.generator.generate_notification('warning')

            # Cannabis-Sounds
            elif sound_id == 'plant_water':
                return self.generator.generate_plant_water()
            elif sound_id == 'police_siren':
                return self.generator.generate_siren(duration=3.0)

            # Bewegung
            elif sound_id == 'footstep':
                return self.generator.generate_footstep()

            # Wetter
            elif sound_id == 'rain':
                return self.generator.generate_rain(duration=3.0)
            elif sound_id == 'wind':
                return self.generator.generate_wind(duration=3.0)

            # Ambient Loops
            elif sound_id.startswith('ambient_'):
                ambient_type = sound_id.replace('ambient_', '')
                return self.generator.generate_ambient_loop(ambient_type, duration=5.0)

            else:
                print(f"[Sound] Unbekannte Sound-ID: {sound_id}")
                return None

        except Exception as e:
            print(f"[Sound] Fehler beim Generieren von '{sound_id}': {e}")
            return None

    def stop_sound(self, sound_id: str, fade_ms: int = 0):
        """
        Stoppt einen bestimmten Sound

        Args:
            sound_id: ID des zu stoppenden Sounds
            fade_ms: Fade-out Zeit in Millisekunden
        """
        if sound_id in self.channel_map:
            channel = self.channel_map[sound_id]
            if channel and channel.get_busy():
                if fade_ms > 0:
                    channel.fadeout(fade_ms)
                else:
                    channel.stop()
            del self.channel_map[sound_id]

    def stop_all(self, fade_ms: int = 0):
        """Stoppt alle Sounds"""
        if fade_ms > 0:
            pygame.mixer.fadeout(fade_ms)
        else:
            pygame.mixer.stop()

        self.channel_map.clear()

    def is_playing(self, sound_id: str) -> bool:
        """Prüft ob ein Sound gerade abgespielt wird"""
        if sound_id in self.channel_map:
            channel = self.channel_map[sound_id]
            return channel and channel.get_busy()
        return False

    def update_listener_position(self, x: float, y: float):
        """Aktualisiert die Position des Hörers für 3D-Audio"""
        self.listener_pos = (x, y)

    def calculate_pan(self, source_x: float, source_y: float) -> float:
        """
        Berechnet das Stereo-Panning basierend auf Positionen

        Args:
            source_x: X-Position der Sound-Quelle
            source_y: Y-Position der Sound-Quelle

        Returns:
            Pan-Wert von -1.0 (links) bis 1.0 (rechts)
        """
        # Relativer X-Abstand
        dx = source_x - self.listener_pos[0]

        # Auf -1.0 bis 1.0 normalisieren
        max_distance = 800  # Pixel
        pan = max(-1.0, min(1.0, dx / max_distance))

        return pan

    def play_sound_at(self, sound_id: str, x: float, y: float,
                     category: str = 'sfx', volume: float = 1.0):
        """
        Spielt einen Sound an einer bestimmten Position mit 3D-Audio

        Args:
            sound_id: ID des Sounds
            x, y: Position der Sound-Quelle
            category: Sound-Kategorie
            volume: Basis-Lautstärke
        """
        # Panning berechnen
        pan = self.calculate_pan(x, y)

        # Lautstärke basierend auf Distanz reduzieren
        dx = x - self.listener_pos[0]
        dy = y - self.listener_pos[1]
        distance = (dx**2 + dy**2) ** 0.5

        # Distanz-Dämpfung
        max_distance = 1000
        distance_factor = max(0.0, 1.0 - (distance / max_distance))
        effective_volume = volume * distance_factor

        # Sound abspielen
        self.play_sound(sound_id, category=category,
                       volume=effective_volume, pan=pan)

    def fade_out_all(self, duration: float = 1.0, callback=None):
        """
        Faded alle Sounds aus

        Args:
            duration: Fade-Dauer in Sekunden
            callback: Funktion die nach dem Fade aufgerufen wird
        """
        if self.fade_thread and self.fade_thread.is_alive():
            return

        self.fade_active = True

        def fade_worker():
            steps = 20
            step_duration = duration / steps
            initial_volume = self.master_volume

            for i in range(steps):
                if not self.fade_active:
                    break

                progress = (i + 1) / steps
                new_volume = initial_volume * (1.0 - progress)
                self.set_master_volume(new_volume)

                time.sleep(step_duration)

            if self.fade_active:
                self.stop_all()
                self.set_master_volume(initial_volume)

            self.fade_active = False

            if callback:
                callback()

        self.fade_thread = threading.Thread(target=fade_worker, daemon=True)
        self.fade_thread.start()

    def fade_in_all(self, duration: float = 1.0, target_volume: float = None):
        """
        Faded alle Sounds ein

        Args:
            duration: Fade-Dauer in Sekunden
            target_volume: Ziel-Lautstärke (None = aktuelle Einstellung)
        """
        if self.fade_thread and self.fade_thread.is_alive():
            return

        if target_volume is None:
            target_volume = self.master_volume

        self.fade_active = True
        self.set_master_volume(0.0)

        def fade_worker():
            steps = 20
            step_duration = duration / steps

            for i in range(steps):
                if not self.fade_active:
                    break

                progress = (i + 1) / steps
                new_volume = target_volume * progress
                self.set_master_volume(new_volume)

                time.sleep(step_duration)

            self.fade_active = False

        self.fade_thread = threading.Thread(target=fade_worker, daemon=True)
        self.fade_thread.start()

    def preload_sounds(self, sound_ids: list):
        """
        Lädt Sounds vor

        Args:
            sound_ids: Liste von Sound-IDs zum Vorladen
        """
        print(f"[Sound] Lade {len(sound_ids)} Sounds vor...")
        for sound_id in sound_ids:
            self.get_sound(sound_id)
        print("[Sound] Vorladen abgeschlossen")

    def clear_cache(self):
        """Leert den Sound-Cache"""
        self.sound_cache.clear()
        print("[Sound] Sound-Cache geleert")

    def get_stats(self) -> dict:
        """Gibt Statistiken über das Sound-System zurück"""
        return {
            'enabled': self.enabled,
            'initialized': self.initialized,
            'cached_sounds': len(self.sound_cache),
            'active_channels': sum(1 for c in self.channel_map.values()
                                  if c and c.get_busy()),
            'total_channels': pygame.mixer.get_num_channels() if self.initialized else 0,
            'master_volume': self.master_volume,
            'music_volume': self.music_volume,
            'sfx_volume': self.sfx_volume,
            'ambient_volume': self.ambient_volume,
        }


# Globale Sound-Manager Instanz
_sound_manager: Optional[SoundManager] = None


def get_sound_manager() -> SoundManager:
    """Gibt die globale Sound-Manager Instanz zurück"""
    global _sound_manager
    if _sound_manager is None:
        _sound_manager = SoundManager()
    return _sound_manager


def initialize_sound_system() -> bool:
    """Initialisiert das Sound-System"""
    manager = get_sound_manager()
    return manager.initialize()


def shutdown_sound_system():
    """Beendet das Sound-System"""
    manager = get_sound_manager()
    manager.shutdown()
