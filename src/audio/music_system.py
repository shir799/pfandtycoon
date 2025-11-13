"""
Musik-System für Pfandtycoon
Verwaltet Hintergrundmusik mit verschiedenen Tracks für verschiedene Situationen
"""

import pygame
from typing import Optional, Dict, List
import random
import threading
import time
from .audio_generator import AudioGenerator


class MusicTrack:
    """Repräsentiert einen prozeduralen Musik-Track"""

    def __init__(self, name: str, tempo: float = 120, key: str = 'C',
                 mood: str = 'neutral', duration: float = 30.0):
        self.name = name
        self.tempo = tempo  # BPM
        self.key = key
        self.mood = mood
        self.duration = duration
        self.sound: Optional[pygame.mixer.Sound] = None

    def generate(self, generator: AudioGenerator) -> pygame.mixer.Sound:
        """Generiert den Musik-Track"""
        if self.sound:
            return self.sound

        # Basierend auf Mood verschiedene Musik generieren
        if self.mood == 'upbeat':
            self.sound = self._generate_upbeat(generator)
        elif self.mood == 'melancholic':
            self.sound = self._generate_melancholic(generator)
        elif self.mood == 'tense':
            self.sound = self._generate_tense(generator)
        elif self.mood == 'relaxed':
            self.sound = self._generate_relaxed(generator)
        elif self.mood == 'night':
            self.sound = self._generate_night(generator)
        else:
            self.sound = self._generate_neutral(generator)

        return self.sound

    def _get_key_frequencies(self) -> Dict[str, List[float]]:
        """Gibt Frequenzen für verschiedene Tonarten zurück"""
        # Vereinfachte Skalen (C4 als Basis = 261.63 Hz)
        scales = {
            'C': [261.63, 293.66, 329.63, 349.23, 392.00, 440.00, 493.88],  # C-Dur
            'Am': [220.00, 246.94, 261.63, 293.66, 329.63, 349.23, 392.00],  # A-Moll
            'G': [196.00, 220.00, 246.94, 261.63, 293.66, 329.63, 369.99],  # G-Dur
            'Em': [164.81, 185.00, 196.00, 220.00, 246.94, 261.63, 293.66],  # E-Moll
        }
        return scales.get(self.key, scales['C'])

    def _generate_upbeat(self, generator: AudioGenerator) -> pygame.mixer.Sound:
        """Generiert fröhliche, energetische Musik"""
        frequencies = self._get_key_frequencies()
        # Akkord-Progression: I-V-vi-IV
        progression = [
            [frequencies[0], frequencies[2], frequencies[4]],  # I
            [frequencies[4], frequencies[6], frequencies[1]],  # V
            [frequencies[5], frequencies[0], frequencies[2]],  # vi
            [frequencies[3], frequencies[5], frequencies[0]],  # IV
        ]

        chord_duration = self.duration / len(progression)
        return generator.generate_chord(
            [f for chord in progression for f in chord],
            self.duration, volume=0.15
        )

    def _generate_melancholic(self, generator: AudioGenerator) -> pygame.mixer.Sound:
        """Generiert melancholische Musik"""
        frequencies = self._get_key_frequencies()
        # Moll-Progression
        progression = [
            [frequencies[0], frequencies[2], frequencies[5]],
            [frequencies[3], frequencies[5], frequencies[0]],
        ]

        return generator.generate_chord(
            [f for chord in progression for f in chord],
            self.duration, volume=0.12
        )

    def _generate_tense(self, generator: AudioGenerator) -> pygame.mixer.Sound:
        """Generiert spannungsgeladene Musik"""
        # Dissonante Intervalle
        base_freq = 220  # A
        frequencies = [base_freq, base_freq * 1.414, base_freq * 1.682]  # Tritone

        return generator.generate_chord(frequencies, self.duration, volume=0.15)

    def _generate_relaxed(self, generator: AudioGenerator) -> pygame.mixer.Sound:
        """Generiert entspannte Musik"""
        frequencies = self._get_key_frequencies()
        # Einfache, beruhigende Akkorde
        progression = [
            [frequencies[0], frequencies[4]],
            [frequencies[2], frequencies[5]],
        ]

        return generator.generate_chord(
            [f for chord in progression for f in chord],
            self.duration, volume=0.1
        )

    def _generate_night(self, generator: AudioGenerator) -> pygame.mixer.Sound:
        """Generiert nächtliche Atmosphäre"""
        # Sehr tiefe, langsame Töne
        frequencies = [130.81, 164.81, 196.00]  # C3, E3, G3

        return generator.generate_chord(frequencies, self.duration, volume=0.08)

    def _generate_neutral(self, generator: AudioGenerator) -> pygame.mixer.Sound:
        """Generiert neutrale Hintergrundmusik"""
        frequencies = self._get_key_frequencies()

        return generator.generate_chord(
            frequencies[:4], self.duration, volume=0.12
        )


class MusicSystem:
    """
    Musik-Verwaltungssystem
    Wählt automatisch passende Musik basierend auf Kontext
    """

    def __init__(self, sound_manager=None):
        self.sound_manager = sound_manager
        self.generator = AudioGenerator()

        # Musik-Tracks
        self.tracks: Dict[str, MusicTrack] = {}
        self.current_track: Optional[str] = None
        self.current_channel: Optional[pygame.mixer.Channel] = None

        # Crossfade
        self.crossfade_duration = 2.0  # Sekunden
        self.crossfade_thread: Optional[threading.Thread] = None

        # Kontext-basierte Musik
        self.context_tracks: Dict[str, List[str]] = {
            'menu': ['menu_theme'],
            'day': ['day_theme_upbeat', 'day_theme_neutral'],
            'night': ['night_theme', 'night_ambient'],
            'tension': ['tension_theme', 'chase_theme'],
            'success': ['success_theme'],
            'failure': ['failure_theme'],
            'location_city': ['city_theme'],
            'location_park': ['park_theme'],
            'location_home': ['home_theme'],
        }

        self._initialize_tracks()

    def _initialize_tracks(self):
        """Initialisiert vordefinierte Musik-Tracks"""
        # Menu
        self.tracks['menu_theme'] = MusicTrack(
            'menu_theme', tempo=100, key='C', mood='upbeat', duration=20.0
        )

        # Day themes
        self.tracks['day_theme_upbeat'] = MusicTrack(
            'day_theme_upbeat', tempo=120, key='C', mood='upbeat', duration=30.0
        )
        self.tracks['day_theme_neutral'] = MusicTrack(
            'day_theme_neutral', tempo=90, key='G', mood='neutral', duration=30.0
        )

        # Night themes
        self.tracks['night_theme'] = MusicTrack(
            'night_theme', tempo=60, key='Am', mood='night', duration=40.0
        )
        self.tracks['night_ambient'] = MusicTrack(
            'night_ambient', tempo=50, key='Em', mood='relaxed', duration=40.0
        )

        # Tension
        self.tracks['tension_theme'] = MusicTrack(
            'tension_theme', tempo=140, key='Am', mood='tense', duration=25.0
        )
        self.tracks['chase_theme'] = MusicTrack(
            'chase_theme', tempo=160, key='Em', mood='tense', duration=20.0
        )

        # Events
        self.tracks['success_theme'] = MusicTrack(
            'success_theme', tempo=130, key='C', mood='upbeat', duration=15.0
        )
        self.tracks['failure_theme'] = MusicTrack(
            'failure_theme', tempo=70, key='Am', mood='melancholic', duration=15.0
        )

        # Locations
        self.tracks['city_theme'] = MusicTrack(
            'city_theme', tempo=110, key='G', mood='neutral', duration=35.0
        )
        self.tracks['park_theme'] = MusicTrack(
            'park_theme', tempo=85, key='C', mood='relaxed', duration=35.0
        )
        self.tracks['home_theme'] = MusicTrack(
            'home_theme', tempo=75, key='G', mood='relaxed', duration=30.0
        )

    def play_for_context(self, context: str, loop: bool = True, fade_in: bool = True):
        """
        Spielt passende Musik für einen Kontext

        Args:
            context: Kontext (z.B. 'day', 'night', 'tension')
            loop: Musik wiederholen
            fade_in: Mit Fade-in starten
        """
        # Track auswählen
        available_tracks = self.context_tracks.get(context, [])
        if not available_tracks:
            print(f"[Music] Kein Track für Kontext '{context}' gefunden")
            return

        # Zufälligen Track aus passenden wählen
        track_name = random.choice(available_tracks)
        self.play_track(track_name, loop=loop, fade_in=fade_in)

    def play_track(self, track_name: str, loop: bool = True,
                   fade_in: bool = True, crossfade: bool = True):
        """
        Spielt einen bestimmten Track

        Args:
            track_name: Name des Tracks
            loop: Track wiederholen
            fade_in: Mit Fade-in starten
            crossfade: Crossfade zu neuem Track
        """
        if track_name not in self.tracks:
            print(f"[Music] Track '{track_name}' nicht gefunden")
            return

        # Wenn gleicher Track bereits läuft, nichts tun
        if self.current_track == track_name and self.is_playing():
            return

        # Crossfade zu neuem Track
        if crossfade and self.is_playing():
            self._crossfade_to(track_name, loop)
        else:
            self._play_track_direct(track_name, loop, fade_in)

    def _play_track_direct(self, track_name: str, loop: bool, fade_in: bool):
        """Spielt Track direkt ohne Crossfade"""
        # Aktuellen Track stoppen
        self.stop(fade_out=fade_in)

        # Track generieren
        track = self.tracks[track_name]
        sound = track.generate(self.generator)

        if not sound:
            print(f"[Music] Konnte Track '{track_name}' nicht generieren")
            return

        # Channel finden
        channel = pygame.mixer.find_channel()
        if not channel:
            print("[Music] Kein freier Channel für Musik")
            return

        # Lautstärke setzen
        if self.sound_manager:
            volume = self.sound_manager._get_effective_volume('music')
        else:
            volume = 0.5

        channel.set_volume(0.0 if fade_in else volume)

        # Abspielen
        loops = -1 if loop else 0
        channel.play(sound, loops=loops)

        # Fade-in
        if fade_in:
            self._fade_channel(channel, 0.0, volume, self.crossfade_duration)

        self.current_track = track_name
        self.current_channel = channel

        print(f"[Music] Spiele Track '{track_name}' (Loop: {loop})")

    def _crossfade_to(self, track_name: str, loop: bool):
        """Crossfade von aktuellem zu neuem Track"""
        if not self.current_channel or not self.current_channel.get_busy():
            self._play_track_direct(track_name, loop, True)
            return

        old_channel = self.current_channel
        old_volume = old_channel.get_volume()

        # Neuen Track vorbereiten
        track = self.tracks[track_name]
        sound = track.generate(self.generator)

        if not sound:
            return

        # Neuen Channel
        new_channel = pygame.mixer.find_channel()
        if not new_channel:
            self.stop()
            self._play_track_direct(track_name, loop, True)
            return

        # Neuen Track mit Volume 0 starten
        new_channel.set_volume(0.0)
        loops = -1 if loop else 0
        new_channel.play(sound, loops=loops)

        # Crossfade Thread
        def crossfade_worker():
            steps = 20
            step_duration = self.crossfade_duration / steps

            for i in range(steps + 1):
                progress = i / steps

                # Alter Track: fade out
                old_channel.set_volume(old_volume * (1.0 - progress))

                # Neuer Track: fade in
                new_channel.set_volume(old_volume * progress)

                if i < steps:
                    time.sleep(step_duration)

            # Alten Track stoppen
            old_channel.stop()

        self.crossfade_thread = threading.Thread(target=crossfade_worker, daemon=True)
        self.crossfade_thread.start()

        self.current_track = track_name
        self.current_channel = new_channel

        print(f"[Music] Crossfade zu Track '{track_name}'")

    def _fade_channel(self, channel: pygame.mixer.Channel,
                     from_volume: float, to_volume: float, duration: float):
        """Faded einen Channel von einer Lautstärke zur anderen"""
        def fade_worker():
            steps = 20
            step_duration = duration / steps

            for i in range(steps + 1):
                progress = i / steps
                volume = from_volume + (to_volume - from_volume) * progress
                channel.set_volume(volume)

                if i < steps:
                    time.sleep(step_duration)

        thread = threading.Thread(target=fade_worker, daemon=True)
        thread.start()

    def stop(self, fade_out: bool = True):
        """
        Stoppt die aktuelle Musik

        Args:
            fade_out: Mit Fade-out stoppen
        """
        if not self.current_channel:
            return

        if fade_out:
            current_volume = self.current_channel.get_volume()
            self._fade_channel(self.current_channel, current_volume, 0.0,
                             self.crossfade_duration)

            # Channel nach Fade stoppen
            def stop_after_fade():
                time.sleep(self.crossfade_duration)
                if self.current_channel:
                    self.current_channel.stop()

            threading.Thread(target=stop_after_fade, daemon=True).start()
        else:
            self.current_channel.stop()

        self.current_track = None
        self.current_channel = None

        print("[Music] Musik gestoppt")

    def pause(self):
        """Pausiert die aktuelle Musik"""
        if self.current_channel and self.current_channel.get_busy():
            self.current_channel.pause()
            print("[Music] Musik pausiert")

    def resume(self):
        """Setzt pausierte Musik fort"""
        if self.current_channel:
            self.current_channel.unpause()
            print("[Music] Musik fortgesetzt")

    def is_playing(self) -> bool:
        """Prüft ob gerade Musik läuft"""
        return self.current_channel is not None and self.current_channel.get_busy()

    def set_volume(self, volume: float):
        """Setzt die Musik-Lautstärke"""
        if self.current_channel and self.current_channel.get_busy():
            self.current_channel.set_volume(volume)

    def get_current_track(self) -> Optional[str]:
        """Gibt den Namen des aktuellen Tracks zurück"""
        return self.current_track

    def add_custom_track(self, track: MusicTrack, contexts: List[str] = None):
        """
        Fügt einen benutzerdefinierten Track hinzu

        Args:
            track: MusicTrack-Objekt
            contexts: Liste von Kontexten für den Track
        """
        self.tracks[track.name] = track

        if contexts:
            for context in contexts:
                if context not in self.context_tracks:
                    self.context_tracks[context] = []
                self.context_tracks[context].append(track.name)

        print(f"[Music] Track '{track.name}' hinzugefügt")

    def preload_tracks(self, track_names: List[str] = None):
        """
        Lädt Tracks vor

        Args:
            track_names: Liste von Track-Namen (None = alle)
        """
        if track_names is None:
            track_names = list(self.tracks.keys())

        print(f"[Music] Lade {len(track_names)} Tracks vor...")
        for track_name in track_names:
            if track_name in self.tracks:
                track = self.tracks[track_name]
                track.generate(self.generator)

        print("[Music] Tracks vorgeladen")

    def get_stats(self) -> dict:
        """Gibt Statistiken zurück"""
        return {
            'total_tracks': len(self.tracks),
            'current_track': self.current_track,
            'is_playing': self.is_playing(),
            'contexts': list(self.context_tracks.keys()),
        }
