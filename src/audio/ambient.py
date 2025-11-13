"""
Ambient-Sound-System für Pfandtycoon
Verwaltet Umgebungsgeräusche, Wetter und Atmosphäre
"""

import random
import time
import threading
from typing import Optional, Dict, List, Tuple
from .audio_generator import AudioGenerator


class AmbientLayer:
    """Eine Schicht von Ambient-Sounds (z.B. Wind, Regen, Stadt)"""

    def __init__(self, name: str, sound_id: str, base_volume: float = 1.0,
                 loop: bool = True, random_interval: Tuple[float, float] = None):
        self.name = name
        self.sound_id = sound_id
        self.base_volume = base_volume
        self.loop = loop
        self.random_interval = random_interval  # (min, max) für zufällige Sounds
        self.channel = None
        self.last_play_time = 0.0

    def should_play(self) -> bool:
        """Prüft ob der Sound gespielt werden sollte (für zufällige Sounds)"""
        if not self.random_interval:
            return True

        elapsed = time.time() - self.last_play_time
        min_interval, max_interval = self.random_interval

        # Zufällige Wahrscheinlichkeit basierend auf Zeit
        if elapsed < min_interval:
            return False

        # Nach min_interval steigt Wahrscheinlichkeit bis max_interval
        if elapsed >= max_interval:
            return True

        progress = (elapsed - min_interval) / (max_interval - min_interval)
        return random.random() < progress * 0.3  # 30% max chance pro Check


class AmbientProfile:
    """Profil für eine bestimmte Umgebung (z.B. Stadt, Park, Nacht)"""

    def __init__(self, name: str):
        self.name = name
        self.layers: List[AmbientLayer] = []
        self.transition_duration = 2.0  # Sekunden

    def add_layer(self, layer: AmbientLayer):
        """Fügt eine Layer hinzu"""
        self.layers.append(layer)

    def remove_layer(self, layer_name: str):
        """Entfernt eine Layer"""
        self.layers = [l for l in self.layers if l.name != layer_name]


class AmbientSystem:
    """
    Ambient-Sound-System
    Verwaltet atmosphärische Hintergrundgeräusche
    """

    def __init__(self, sound_manager=None):
        self.sound_manager = sound_manager
        self.generator = AudioGenerator()

        # Aktives Profil
        self.current_profile: Optional[AmbientProfile] = None
        self.active_layers: Dict[str, AmbientLayer] = {}

        # Profile
        self.profiles: Dict[str, AmbientProfile] = {}

        # Update-Thread für zufällige Sounds
        self.update_thread: Optional[threading.Thread] = None
        self.running = False
        self.update_interval = 1.0  # Sekunden

        # Wetter
        self.current_weather = 'clear'
        self.weather_intensity = 0.0

        # Tageszeit
        self.time_of_day = 'day'  # 'day', 'evening', 'night', 'morning'

        self._initialize_profiles()

    def _initialize_profiles(self):
        """Initialisiert vordefinierte Ambient-Profile"""

        # Stadt - Tag
        city_day = AmbientProfile('city_day')
        city_day.add_layer(AmbientLayer(
            'city_base', 'ambient_city', base_volume=0.3, loop=True
        ))
        self.profiles['city_day'] = city_day

        # Stadt - Nacht
        city_night = AmbientProfile('city_night')
        city_night.add_layer(AmbientLayer(
            'city_base', 'ambient_night', base_volume=0.2, loop=True
        ))
        self.profiles['city_night'] = city_night

        # Park - Tag
        park_day = AmbientProfile('park_day')
        park_day.add_layer(AmbientLayer(
            'park_base', 'ambient_park', base_volume=0.35, loop=True
        ))
        park_day.add_layer(AmbientLayer(
            'wind', 'wind', base_volume=0.15, loop=True
        ))
        self.profiles['park_day'] = park_day

        # Park - Nacht
        park_night = AmbientProfile('park_night')
        park_night.add_layer(AmbientLayer(
            'park_base', 'ambient_night', base_volume=0.25, loop=True
        ))
        park_night.add_layer(AmbientLayer(
            'wind', 'wind', base_volume=0.1, loop=True
        ))
        self.profiles['park_night'] = park_night

        # Indoor
        indoor = AmbientProfile('indoor')
        indoor.add_layer(AmbientLayer(
            'indoor_base', 'ambient_indoor', base_volume=0.15, loop=True
        ))
        self.profiles['indoor'] = indoor

        # Home
        home = AmbientProfile('home')
        home.add_layer(AmbientLayer(
            'home_base', 'ambient_indoor', base_volume=0.1, loop=True
        ))
        self.profiles['home'] = home

    def start(self):
        """Startet das Ambient-System"""
        if self.running:
            return

        self.running = True
        self.update_thread = threading.Thread(target=self._update_loop, daemon=True)
        self.update_thread.start()
        print("[Ambient] Ambient-System gestartet")

    def stop(self):
        """Stoppt das Ambient-System"""
        self.running = False
        if self.update_thread:
            self.update_thread.join(timeout=2.0)

        self.stop_all_layers()
        print("[Ambient] Ambient-System gestoppt")

    def _update_loop(self):
        """Update-Loop für zufällige Ambient-Sounds"""
        while self.running:
            try:
                # Zufällige Layer prüfen und ggf. abspielen
                for layer in self.active_layers.values():
                    if layer.random_interval and layer.should_play():
                        self._play_layer(layer)
                        layer.last_play_time = time.time()

                time.sleep(self.update_interval)

            except Exception as e:
                print(f"[Ambient] Fehler im Update-Loop: {e}")
                time.sleep(1.0)

    def set_profile(self, profile_name: str, fade: bool = True):
        """
        Setzt ein Ambient-Profil

        Args:
            profile_name: Name des Profils
            fade: Sanfter Übergang
        """
        if profile_name not in self.profiles:
            print(f"[Ambient] Profil '{profile_name}' nicht gefunden")
            return

        new_profile = self.profiles[profile_name]

        if fade and self.current_profile:
            self._crossfade_to_profile(new_profile)
        else:
            self.stop_all_layers()
            self._activate_profile(new_profile)

        self.current_profile = new_profile
        print(f"[Ambient] Profil gesetzt: {profile_name}")

    def _activate_profile(self, profile: AmbientProfile):
        """Aktiviert ein Profil direkt"""
        for layer in profile.layers:
            self._play_layer(layer)
            self.active_layers[layer.name] = layer

    def _crossfade_to_profile(self, new_profile: AmbientProfile):
        """Crossfade zu neuem Profil"""
        # Alte Layer fade out
        old_layers = list(self.active_layers.keys())

        # Neue Layer fade in
        for layer in new_profile.layers:
            self._play_layer(layer, fade_in=True)
            self.active_layers[layer.name] = layer

        # Alte Layer nach Fade stoppen
        def stop_old_layers():
            time.sleep(new_profile.transition_duration)
            for layer_name in old_layers:
                if layer_name in self.active_layers:
                    self._stop_layer(self.active_layers[layer_name])
                    del self.active_layers[layer_name]

        threading.Thread(target=stop_old_layers, daemon=True).start()

    def _play_layer(self, layer: AmbientLayer, fade_in: bool = False):
        """Spielt eine Layer ab"""
        if not self.sound_manager or not self.sound_manager.enabled:
            return

        # Lautstärke berechnen
        volume = self._get_effective_volume(layer)

        # Sound abspielen
        loops = -1 if layer.loop else 0
        fade_ms = 2000 if fade_in else 0

        channel = self.sound_manager.play_sound(
            layer.sound_id,
            category='ambient',
            volume=volume,
            loops=loops,
            fade_ms=fade_ms
        )

        if channel:
            layer.channel = channel

    def _stop_layer(self, layer: AmbientLayer, fade_out: bool = True):
        """Stoppt eine Layer"""
        if layer.channel and layer.channel.get_busy():
            if fade_out:
                layer.channel.fadeout(2000)
            else:
                layer.channel.stop()

    def _get_effective_volume(self, layer: AmbientLayer) -> float:
        """Berechnet die effektive Lautstärke einer Layer"""
        volume = layer.base_volume

        # Wetter-Modifikation
        if layer.sound_id == 'rain':
            volume *= self.weather_intensity
        elif layer.sound_id == 'wind':
            volume *= (0.5 + self.weather_intensity * 0.5)

        # Tageszeit-Modifikation
        if self.time_of_day == 'night':
            # Nachts alles leiser
            volume *= 0.7

        return volume

    def stop_all_layers(self, fade_out: bool = True):
        """Stoppt alle aktiven Layers"""
        for layer in self.active_layers.values():
            self._stop_layer(layer, fade_out)

        self.active_layers.clear()

    def set_weather(self, weather: str, intensity: float = 1.0):
        """
        Setzt das Wetter

        Args:
            weather: 'clear', 'rain', 'storm', 'wind', 'fog'
            intensity: Intensität (0.0-1.0)
        """
        self.current_weather = weather
        self.weather_intensity = max(0.0, min(1.0, intensity))

        # Wetter-Layer hinzufügen/entfernen
        if weather == 'rain':
            self._add_weather_layer('rain', 'rain', intensity * 0.4)
        elif weather == 'storm':
            self._add_weather_layer('rain', 'rain', intensity * 0.6)
            self._add_weather_layer('wind', 'wind', intensity * 0.5)
        elif weather == 'wind':
            self._add_weather_layer('wind', 'wind', intensity * 0.3)
        else:
            # Clear weather - Wetter-Layers entfernen
            self._remove_weather_layers()

        print(f"[Ambient] Wetter gesetzt: {weather} (Intensität: {intensity:.1f})")

    def _add_weather_layer(self, layer_name: str, sound_id: str, volume: float):
        """Fügt eine Wetter-Layer hinzu"""
        # Wenn bereits vorhanden, Lautstärke anpassen
        if layer_name in self.active_layers:
            layer = self.active_layers[layer_name]
            layer.base_volume = volume
            if layer.channel:
                effective_volume = self._get_effective_volume(layer)
                if self.sound_manager:
                    layer.channel.set_volume(
                        self.sound_manager._get_effective_volume('ambient') * effective_volume
                    )
            return

        # Neue Layer erstellen und abspielen
        layer = AmbientLayer(layer_name, sound_id, base_volume=volume, loop=True)
        self._play_layer(layer, fade_in=True)
        self.active_layers[layer_name] = layer

    def _remove_weather_layers(self):
        """Entfernt Wetter-Layers"""
        weather_layers = ['rain', 'wind', 'storm']

        for layer_name in weather_layers:
            if layer_name in self.active_layers:
                layer = self.active_layers[layer_name]
                self._stop_layer(layer, fade_out=True)
                del self.active_layers[layer_name]

    def set_time_of_day(self, time: str):
        """
        Setzt die Tageszeit

        Args:
            time: 'morning', 'day', 'evening', 'night'
        """
        old_time = self.time_of_day
        self.time_of_day = time

        # Bei Wechsel zwischen Tag und Nacht Profil anpassen
        if self.current_profile:
            profile_base = self.current_profile.name.split('_')[0]  # z.B. 'city' aus 'city_day'

            new_profile_name = None
            if time in ['night', 'evening'] and not old_time in ['night', 'evening']:
                new_profile_name = f"{profile_base}_night"
            elif time in ['morning', 'day'] and old_time in ['night', 'evening']:
                new_profile_name = f"{profile_base}_day"

            if new_profile_name and new_profile_name in self.profiles:
                self.set_profile(new_profile_name, fade=True)

        # Lautstärken aller Layers aktualisieren
        self._update_all_layer_volumes()

        print(f"[Ambient] Tageszeit gesetzt: {time}")

    def _update_all_layer_volumes(self):
        """Aktualisiert die Lautstärke aller aktiven Layers"""
        if not self.sound_manager:
            return

        for layer in self.active_layers.values():
            if layer.channel and layer.channel.get_busy():
                effective_volume = self._get_effective_volume(layer)
                layer.channel.set_volume(
                    self.sound_manager._get_effective_volume('ambient') * effective_volume
                )

    def set_location(self, location: str, is_indoor: bool = False):
        """
        Setzt den Standort

        Args:
            location: 'city', 'park', 'home', etc.
            is_indoor: Indoor oder Outdoor
        """
        # Profil basierend auf Location und Tageszeit wählen
        if is_indoor:
            if location == 'home':
                profile_name = 'home'
            else:
                profile_name = 'indoor'
        else:
            # Outdoor
            time_suffix = 'night' if self.time_of_day in ['night', 'evening'] else 'day'
            profile_name = f"{location}_{time_suffix}"

        self.set_profile(profile_name, fade=True)

    def add_random_sound(self, sound_id: str, min_interval: float,
                        max_interval: float, volume: float = 1.0):
        """
        Fügt einen zufälligen Sound hinzu (z.B. Vogel-Zwitschern)

        Args:
            sound_id: Sound-ID
            min_interval: Minimale Zeit zwischen Sounds
            max_interval: Maximale Zeit zwischen Sounds
            volume: Lautstärke
        """
        layer_name = f"random_{sound_id}"

        layer = AmbientLayer(
            layer_name, sound_id,
            base_volume=volume,
            loop=False,
            random_interval=(min_interval, max_interval)
        )

        self.active_layers[layer_name] = layer
        layer.last_play_time = time.time()

        print(f"[Ambient] Zufälliger Sound hinzugefügt: {sound_id}")

    def remove_random_sound(self, sound_id: str):
        """Entfernt einen zufälligen Sound"""
        layer_name = f"random_{sound_id}"

        if layer_name in self.active_layers:
            layer = self.active_layers[layer_name]
            self._stop_layer(layer, fade_out=False)
            del self.active_layers[layer_name]

    def add_custom_profile(self, profile: AmbientProfile):
        """Fügt ein benutzerdefiniertes Profil hinzu"""
        self.profiles[profile.name] = profile
        print(f"[Ambient] Profil hinzugefügt: {profile.name}")

    def set_layer_volume(self, layer_name: str, volume: float):
        """Setzt die Lautstärke einer bestimmten Layer"""
        if layer_name in self.active_layers:
            layer = self.active_layers[layer_name]
            layer.base_volume = max(0.0, min(1.0, volume))

            if layer.channel and layer.channel.get_busy():
                effective_volume = self._get_effective_volume(layer)
                if self.sound_manager:
                    layer.channel.set_volume(
                        self.sound_manager._get_effective_volume('ambient') * effective_volume
                    )

    def mute_layer(self, layer_name: str):
        """Stummschaltet eine Layer"""
        self.set_layer_volume(layer_name, 0.0)

    def unmute_layer(self, layer_name: str, volume: float = None):
        """Hebt Stummschaltung auf"""
        if volume is None:
            volume = 1.0
        self.set_layer_volume(layer_name, volume)

    def get_active_layers(self) -> List[str]:
        """Gibt alle aktiven Layer-Namen zurück"""
        return list(self.active_layers.keys())

    def is_layer_active(self, layer_name: str) -> bool:
        """Prüft ob eine Layer aktiv ist"""
        return layer_name in self.active_layers

    def get_stats(self) -> dict:
        """Gibt Statistiken zurück"""
        return {
            'current_profile': self.current_profile.name if self.current_profile else None,
            'active_layers': len(self.active_layers),
            'weather': self.current_weather,
            'weather_intensity': self.weather_intensity,
            'time_of_day': self.time_of_day,
            'total_profiles': len(self.profiles),
            'running': self.running,
        }


class WeatherSoundController:
    """
    Controller für Wetter-basierte Sounds
    Synchronisiert Ambient-System mit Wetter-System
    """

    def __init__(self, ambient_system: AmbientSystem, weather_system=None):
        self.ambient = ambient_system
        self.weather_system = weather_system

    def sync_with_weather(self):
        """Synchronisiert Ambient-Sounds mit Wetter-System"""
        if not self.weather_system:
            return

        # Wetter abrufen
        weather = self.weather_system.current_weather

        # Mapping zu Ambient-Wetter
        weather_map = {
            'clear': ('clear', 0.0),
            'sunny': ('clear', 0.0),
            'cloudy': ('clear', 0.3),
            'rainy': ('rain', 0.7),
            'stormy': ('storm', 1.0),
            'foggy': ('fog', 0.5),
            'windy': ('wind', 0.6),
        }

        if weather in weather_map:
            ambient_weather, intensity = weather_map[weather]
            self.ambient.set_weather(ambient_weather, intensity)

    def enable_dynamic_weather(self, interval: float = 30.0):
        """
        Aktiviert dynamische Wetter-Synchronisierung

        Args:
            interval: Update-Intervall in Sekunden
        """
        def sync_loop():
            while self.ambient.running:
                self.sync_with_weather()
                time.sleep(interval)

        thread = threading.Thread(target=sync_loop, daemon=True)
        thread.start()
