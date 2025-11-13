"""
Prozedurale Audio-Generierung für Pfandtycoon
Erstellt Sounds programmatisch ohne externe Audio-Dateien
"""

import numpy as np
import pygame
from typing import Optional, Tuple
import math


class AudioGenerator:
    """Generiert prozedurale Audio-Samples"""

    def __init__(self, sample_rate: int = 22050):
        self.sample_rate = sample_rate

    def generate_tone(self, frequency: float, duration: float,
                     volume: float = 0.3, fade_out: bool = True) -> pygame.mixer.Sound:
        """
        Generiert einen einfachen Sinuston

        Args:
            frequency: Frequenz in Hz
            duration: Dauer in Sekunden
            volume: Lautstärke (0.0-1.0)
            fade_out: Fade-out am Ende
        """
        num_samples = int(self.sample_rate * duration)
        wave = np.zeros(num_samples, dtype=np.int16)

        # Sinuswelle generieren
        for i in range(num_samples):
            t = i / self.sample_rate
            sample = volume * 32767 * math.sin(2 * math.pi * frequency * t)

            # Envelope (Attack-Decay-Sustain-Release)
            envelope = 1.0
            attack_time = 0.01
            release_time = 0.05

            # Attack
            if t < attack_time:
                envelope = t / attack_time
            # Release/Fade-out
            elif fade_out and t > duration - release_time:
                envelope = (duration - t) / release_time

            wave[i] = int(sample * envelope)

        # Stereo erstellen (duplizieren für beide Kanäle)
        stereo_wave = np.column_stack((wave, wave))
        return pygame.mixer.Sound(stereo_wave)

    def generate_chord(self, frequencies: list, duration: float,
                      volume: float = 0.2) -> pygame.mixer.Sound:
        """Generiert einen Akkord aus mehreren Frequenzen"""
        num_samples = int(self.sample_rate * duration)
        wave = np.zeros(num_samples, dtype=np.int16)

        # Mehrere Frequenzen überlagern
        for frequency in frequencies:
            for i in range(num_samples):
                t = i / self.sample_rate
                sample = (volume / len(frequencies)) * 32767 * math.sin(2 * math.pi * frequency * t)

                # Envelope
                envelope = 1.0
                if t < 0.01:
                    envelope = t / 0.01
                elif t > duration - 0.1:
                    envelope = (duration - t) / 0.1

                wave[i] += int(sample * envelope)

        stereo_wave = np.column_stack((wave, wave))
        return pygame.mixer.Sound(stereo_wave)

    def generate_noise(self, duration: float, volume: float = 0.1,
                      noise_type: str = 'white') -> pygame.mixer.Sound:
        """
        Generiert Rauschen für Ambient-Sounds

        Args:
            duration: Dauer in Sekunden
            volume: Lautstärke
            noise_type: 'white', 'pink', 'brown'
        """
        num_samples = int(self.sample_rate * duration)

        if noise_type == 'white':
            # Weißes Rauschen
            wave = np.random.uniform(-1, 1, num_samples)
        elif noise_type == 'pink':
            # Pink Noise (vereinfacht)
            wave = np.random.uniform(-1, 1, num_samples)
            # Einfacher Low-pass Filter
            for i in range(1, len(wave)):
                wave[i] = wave[i] * 0.5 + wave[i-1] * 0.5
        else:  # brown
            # Brown Noise
            wave = np.cumsum(np.random.uniform(-1, 1, num_samples))
            wave = wave / np.max(np.abs(wave))

        # Normalisieren und skalieren
        wave = (wave * volume * 32767).astype(np.int16)

        stereo_wave = np.column_stack((wave, wave))
        return pygame.mixer.Sound(stereo_wave)

    def generate_click(self, pitch: float = 1.0, volume: float = 0.4) -> pygame.mixer.Sound:
        """Generiert einen kurzen Click-Sound für UI"""
        duration = 0.05
        frequency = 800 * pitch
        return self.generate_tone(frequency, duration, volume, fade_out=True)

    def generate_beep(self, frequency: float = 440, duration: float = 0.1,
                     volume: float = 0.3) -> pygame.mixer.Sound:
        """Generiert einen Beep-Sound"""
        return self.generate_tone(frequency, duration, volume, fade_out=True)

    def generate_coin_sound(self, volume: float = 0.3) -> pygame.mixer.Sound:
        """Generiert einen Münz-/Geld-Sound"""
        duration = 0.3
        num_samples = int(self.sample_rate * duration)
        wave = np.zeros(num_samples, dtype=np.int16)

        # Mehrere kurze Töne mit absteigender Frequenz
        frequencies = [1047, 1319, 1568]  # C, E, G (höher)

        for idx, freq in enumerate(frequencies):
            start = int((idx * 0.05) * self.sample_rate)
            length = int(0.1 * self.sample_rate)

            for i in range(length):
                if start + i >= num_samples:
                    break
                t = i / self.sample_rate
                sample = volume * 32767 * math.sin(2 * math.pi * freq * t)

                # Schnelles Fade-out
                envelope = max(0, 1.0 - (t / 0.1))
                wave[start + i] += int(sample * envelope)

        stereo_wave = np.column_stack((wave, wave))
        return pygame.mixer.Sound(stereo_wave)

    def generate_bottle_clink(self, volume: float = 0.3) -> pygame.mixer.Sound:
        """Generiert einen Glas-Klirr-Sound"""
        duration = 0.2
        num_samples = int(self.sample_rate * duration)
        wave = np.zeros(num_samples, dtype=np.int16)

        # Hohe Frequenzen für Glas
        base_freq = 2000

        for i in range(num_samples):
            t = i / self.sample_rate
            # Mehrere Obertöne
            sample = 0
            for harmonic in [1, 1.5, 2, 2.5]:
                freq = base_freq * harmonic
                sample += math.sin(2 * math.pi * freq * t) / harmonic

            sample *= volume * 32767

            # Schneller Decay
            envelope = math.exp(-t * 15)
            wave[i] = int(sample * envelope)

        stereo_wave = np.column_stack((wave, wave))
        return pygame.mixer.Sound(stereo_wave)

    def generate_footstep(self, volume: float = 0.2) -> pygame.mixer.Sound:
        """Generiert einen Schritt-Sound"""
        duration = 0.15
        num_samples = int(self.sample_rate * duration)

        # Mischung aus tiefem Ton und Rauschen
        wave = np.random.uniform(-0.5, 0.5, num_samples)

        # Tiefer Ton hinzufügen
        for i in range(num_samples):
            t = i / self.sample_rate
            wave[i] += 0.3 * math.sin(2 * math.pi * 80 * t)

        # Envelope
        for i in range(num_samples):
            t = i / self.sample_rate
            envelope = math.exp(-t * 20)
            wave[i] *= envelope

        wave = (wave * volume * 32767).astype(np.int16)
        stereo_wave = np.column_stack((wave, wave))
        return pygame.mixer.Sound(stereo_wave)

    def generate_rain(self, duration: float = 2.0, intensity: float = 0.5,
                     volume: float = 0.15) -> pygame.mixer.Sound:
        """Generiert Regen-Sound"""
        num_samples = int(self.sample_rate * duration)

        # Gefiltertes weißes Rauschen
        wave = np.random.uniform(-intensity, intensity, num_samples)

        # Bandpass-Filter (vereinfacht)
        filtered = np.zeros_like(wave)
        for i in range(2, len(wave)):
            filtered[i] = wave[i] * 0.3 + filtered[i-1] * 0.5 + filtered[i-2] * 0.2

        wave = (filtered * volume * 32767).astype(np.int16)
        stereo_wave = np.column_stack((wave, wave))
        return pygame.mixer.Sound(stereo_wave)

    def generate_wind(self, duration: float = 2.0, strength: float = 0.5,
                     volume: float = 0.12) -> pygame.mixer.Sound:
        """Generiert Wind-Sound"""
        num_samples = int(self.sample_rate * duration)

        # Tieffrequentes Rauschen mit Modulation
        wave = np.random.uniform(-1, 1, num_samples)

        # Starke Low-pass Filterung
        filtered = np.zeros_like(wave)
        alpha = 0.1
        for i in range(1, len(wave)):
            filtered[i] = alpha * wave[i] + (1 - alpha) * filtered[i-1]

        # Amplitude-Modulation für "Böen"
        for i in range(num_samples):
            t = i / self.sample_rate
            modulation = 0.5 + 0.5 * math.sin(2 * math.pi * 0.5 * t)
            filtered[i] *= modulation * strength

        wave = (filtered * volume * 32767).astype(np.int16)
        stereo_wave = np.column_stack((wave, wave))
        return pygame.mixer.Sound(stereo_wave)

    def generate_siren(self, duration: float = 2.0, volume: float = 0.3) -> pygame.mixer.Sound:
        """Generiert Polizei-Sirenen-Sound"""
        num_samples = int(self.sample_rate * duration)
        wave = np.zeros(num_samples, dtype=np.int16)

        # Alternierende Frequenzen
        freq1 = 660  # E
        freq2 = 740  # F#
        cycle_duration = 0.5

        for i in range(num_samples):
            t = i / self.sample_rate
            # Welche Frequenz basierend auf Zeit
            cycle_pos = (t % (cycle_duration * 2))
            freq = freq1 if cycle_pos < cycle_duration else freq2

            # Gleitende Übergänge
            transition = (cycle_pos % cycle_duration) / cycle_duration
            if transition < 0.1:
                freq = freq1 + (freq2 - freq1) * (transition / 0.1)
            elif transition > 0.9:
                freq = freq2 + (freq1 - freq2) * ((transition - 0.9) / 0.1)

            sample = volume * 32767 * math.sin(2 * math.pi * freq * t)
            wave[i] = int(sample)

        stereo_wave = np.column_stack((wave, wave))
        return pygame.mixer.Sound(stereo_wave)

    def generate_notification(self, type: str = 'positive', volume: float = 0.3) -> pygame.mixer.Sound:
        """
        Generiert Benachrichtigungs-Sounds

        Args:
            type: 'positive', 'negative', 'neutral', 'warning'
        """
        if type == 'positive':
            # Aufsteigender Akkord
            return self.generate_chord([523, 659, 784], 0.3, volume)
        elif type == 'negative':
            # Absteigender Akkord
            return self.generate_chord([523, 440, 349], 0.3, volume)
        elif type == 'warning':
            # Repetitiver Ton
            return self.generate_beep(880, 0.2, volume)
        else:  # neutral
            return self.generate_beep(523, 0.15, volume)

    def generate_plant_water(self, volume: float = 0.2) -> pygame.mixer.Sound:
        """Generiert Wasser-Gieß-Sound"""
        duration = 1.0
        num_samples = int(self.sample_rate * duration)

        # Rauschen mit niedriger Frequenz
        wave = np.random.uniform(-0.5, 0.5, num_samples)

        # Filtern für Wasser-Effekt
        filtered = np.zeros_like(wave)
        for i in range(3, len(wave)):
            filtered[i] = (wave[i] + wave[i-1] + wave[i-2] + wave[i-3]) / 4

        # Envelope für Start und Ende
        for i in range(num_samples):
            t = i / self.sample_rate
            envelope = 1.0
            if t < 0.1:
                envelope = t / 0.1
            elif t > duration - 0.2:
                envelope = (duration - t) / 0.2
            filtered[i] *= envelope

        wave = (filtered * volume * 32767).astype(np.int16)
        stereo_wave = np.column_stack((wave, wave))
        return pygame.mixer.Sound(stereo_wave)

    def generate_ambient_loop(self, type: str, duration: float = 5.0,
                            volume: float = 0.1) -> pygame.mixer.Sound:
        """
        Generiert loopbare Ambient-Sounds

        Args:
            type: 'city', 'park', 'night', 'indoor'
        """
        num_samples = int(self.sample_rate * duration)
        wave = np.zeros(num_samples, dtype=np.float32)

        if type == 'city':
            # Stadtgeräusche: tiefes Rauschen + gelegentliche Impulse
            base_noise = np.random.uniform(-0.3, 0.3, num_samples)
            # Low-pass filter
            for i in range(1, len(base_noise)):
                base_noise[i] = base_noise[i] * 0.2 + base_noise[i-1] * 0.8
            wave = base_noise

        elif type == 'park':
            # Park: höherfrequentes Rauschen (Blätter, Vögel)
            wave = np.random.uniform(-0.2, 0.2, num_samples)
            # Leichter Filter
            for i in range(1, len(wave)):
                wave[i] = wave[i] * 0.6 + wave[i-1] * 0.4

        elif type == 'night':
            # Nacht: sehr tiefes Rauschen
            wave = np.random.uniform(-0.15, 0.15, num_samples)
            for i in range(1, len(wave)):
                wave[i] = wave[i] * 0.1 + wave[i-1] * 0.9

        elif type == 'indoor':
            # Indoor: minimales Rauschen
            wave = np.random.uniform(-0.1, 0.1, num_samples)
            for i in range(2, len(wave)):
                wave[i] = wave[i] * 0.05 + wave[i-1] * 0.5 + wave[i-2] * 0.45

        # Seamless Loop (Fade Enden zusammen)
        fade_length = int(self.sample_rate * 0.5)  # 0.5s fade
        for i in range(fade_length):
            factor = i / fade_length
            # Anfang und Ende mischen
            wave[i] = wave[i] * factor + wave[-(fade_length-i)] * (1 - factor)

        wave = (wave * volume * 32767).astype(np.int16)
        stereo_wave = np.column_stack((wave, wave))
        return pygame.mixer.Sound(stereo_wave)

    def generate_3d_sound(self, base_sound: pygame.mixer.Sound,
                         pan: float) -> pygame.mixer.Sound:
        """
        Wendet 3D-Panning auf einen Sound an

        Args:
            base_sound: Basis-Sound
            pan: -1.0 (links) bis 1.0 (rechts)
        """
        # Sound-Array extrahieren
        sound_array = pygame.sndarray.array(base_sound)

        # Stereo-Balance anpassen
        left_gain = max(0, 1.0 - pan) if pan > 0 else 1.0
        right_gain = max(0, 1.0 + pan) if pan < 0 else 1.0

        if len(sound_array.shape) == 1:
            # Mono zu Stereo
            stereo = np.column_stack((sound_array * left_gain,
                                     sound_array * right_gain))
        else:
            # Bereits Stereo
            stereo = sound_array.copy()
            stereo[:, 0] *= left_gain
            stereo[:, 1] *= right_gain

        return pygame.mixer.Sound(stereo.astype(np.int16))
