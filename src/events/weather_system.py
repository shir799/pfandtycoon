"""
Wetter-System für Pfandtycoon
Verschiedene Wetterlagen beeinflussen das Gameplay
"""

import random
from enum import Enum
from datetime import datetime


class WeatherType(Enum):
    """Verschiedene Wetter-Typen"""
    SUNNY = "sonnig"
    CLOUDY = "bewölkt"
    RAINY = "regnerisch"
    HEAVY_RAIN = "starker Regen"
    SNOWY = "schneefall"
    STORM = "Sturm"
    FOG = "Nebel"
    HEAT_WAVE = "Hitzewelle"
    FROST = "Frost"


class WeatherSystem:
    """Verwaltet das Wetter-System"""

    def __init__(self):
        self.current_weather = WeatherType.CLOUDY
        self.temperature = 15  # Grad Celsius
        self.weather_duration = 0  # Tage bis Wetterwechsel
        self.season = self._get_season()

    def _get_season(self):
        """Bestimmt die Jahreszeit basierend auf dem Monat"""
        month = datetime.now().month
        if month in [12, 1, 2]:
            return "Winter"
        elif month in [3, 4, 5]:
            return "Frühling"
        elif month in [6, 7, 8]:
            return "Sommer"
        else:
            return "Herbst"

    def update_weather(self, force_change=False):
        """Aktualisiert das Wetter"""
        if self.weather_duration > 0 and not force_change:
            self.weather_duration -= 1
            return None

        # Wetter basierend auf Jahreszeit
        season_weather = self._get_seasonal_weather_pool()
        self.current_weather = random.choice(season_weather)

        # Temperatur basierend auf Wetter und Jahreszeit
        self.temperature = self._calculate_temperature()

        # Dauer des Wetters (1-3 Tage)
        self.weather_duration = random.randint(1, 3)

        return self._get_weather_event()

    def _get_seasonal_weather_pool(self):
        """Gibt Wetter-Pool für aktuelle Jahreszeit zurück"""
        season = self._get_season()

        if season == "Winter":
            return [
                WeatherType.SNOWY, WeatherType.SNOWY, WeatherType.SNOWY,
                WeatherType.FROST, WeatherType.FROST,
                WeatherType.CLOUDY, WeatherType.CLOUDY,
                WeatherType.RAINY,
                WeatherType.STORM
            ]
        elif season == "Frühling":
            return [
                WeatherType.RAINY, WeatherType.RAINY, WeatherType.RAINY,
                WeatherType.CLOUDY, WeatherType.CLOUDY, WeatherType.CLOUDY,
                WeatherType.SUNNY, WeatherType.SUNNY,
                WeatherType.STORM
            ]
        elif season == "Sommer":
            return [
                WeatherType.SUNNY, WeatherType.SUNNY, WeatherType.SUNNY,
                WeatherType.HEAT_WAVE, WeatherType.HEAT_WAVE,
                WeatherType.CLOUDY, WeatherType.CLOUDY,
                WeatherType.RAINY,
                WeatherType.STORM
            ]
        else:  # Herbst
            return [
                WeatherType.RAINY, WeatherType.RAINY,
                WeatherType.CLOUDY, WeatherType.CLOUDY, WeatherType.CLOUDY,
                WeatherType.FOG, WeatherType.FOG,
                WeatherType.SUNNY,
                WeatherType.STORM
            ]

    def _calculate_temperature(self):
        """Berechnet Temperatur basierend auf Wetter und Jahreszeit"""
        season = self._get_season()
        base_temp = {
            "Winter": random.randint(-5, 5),
            "Frühling": random.randint(8, 18),
            "Sommer": random.randint(20, 30),
            "Herbst": random.randint(10, 20)
        }[season]

        # Wetter-Modifikator
        weather_mod = {
            WeatherType.SUNNY: 5,
            WeatherType.CLOUDY: 0,
            WeatherType.RAINY: -3,
            WeatherType.HEAVY_RAIN: -5,
            WeatherType.SNOWY: -10,
            WeatherType.STORM: -7,
            WeatherType.FOG: -2,
            WeatherType.HEAT_WAVE: 10,
            WeatherType.FROST: -8
        }

        return base_temp + weather_mod.get(self.current_weather, 0)

    def _get_weather_event(self):
        """Erstellt Event-Beschreibung für Wetterwechsel"""
        weather_descriptions = {
            WeatherType.SUNNY: [
                "Die Sonne scheint! Perfektes Wetter zum Flaschensammeln.",
                "Herrliches Wetter heute! Die Leute sind draußen unterwegs.",
                "Strahlender Sonnenschein! Viele Menschen sind in den Parks."
            ],
            WeatherType.CLOUDY: [
                "Bewölkter Himmel, aber kein Regen in Sicht.",
                "Graue Wolken hängen über der Stadt.",
                "Bedeckt, aber trocken. Ein normaler Tag."
            ],
            WeatherType.RAINY: [
                "Es regnet. Die Straßen sind nass und rutschig.",
                "Leichter Regen fällt. Weniger Menschen sind unterwegs.",
                "Regenwetter. Die Parks sind fast leer."
            ],
            WeatherType.HEAVY_RAIN: [
                "Starker Regen prasselt nieder! Kaum jemand ist draußen.",
                "Sintflutartiger Regen! Die Straßen werden zu Bächen.",
                "Heftiger Regenguss! Nur die Hartgesottenen sind unterwegs."
            ],
            WeatherType.SNOWY: [
                "Schnee fällt vom Himmel. Alles wird weiß.",
                "Winterwetter! Schnee bedeckt die Straßen.",
                "Schneefall! Die Stadt wird langsamer."
            ],
            WeatherType.STORM: [
                "Ein Sturm zieht auf! Besser Schutz suchen.",
                "Sturmwarnung! Der Wind peitscht durch die Straßen.",
                "Unwetter! Gefährliche Bedingungen draußen."
            ],
            WeatherType.FOG: [
                "Dichter Nebel liegt über der Stadt.",
                "Nebelschwaden. Die Sicht ist schlecht.",
                "Nebel macht die Stadt geheimnisvoll und unheimlich."
            ],
            WeatherType.HEAT_WAVE: [
                "Hitzewelle! Die Temperaturen sind extrem hoch.",
                "Brütende Hitze! Jeder sucht Schatten.",
                "Glühende Hitze! Die Stadt scheint zu kochen."
            ],
            WeatherType.FROST: [
                "Frost! Alles ist gefroren.",
                "Eisige Kälte! Der Atem gefriert in der Luft.",
                "Frostige Temperaturen machen das Leben schwer."
            ]
        }

        description = random.choice(weather_descriptions[self.current_weather])
        effects = self.get_weather_effects()

        return {
            "title": f"Wetter: {self.current_weather.value}",
            "description": f"{description}\n\nTemperatur: {self.temperature}°C",
            "effects": effects,
            "type": "weather"
        }

    def get_weather_effects(self):
        """Gibt die Effekte des aktuellen Wetters zurück"""
        effects = {
            "pfand_modifier": 1.0,  # Multiplikator für Pfand-Funde
            "energy_cost": 1.0,      # Multiplikator für Energie-Verbrauch
            "health_effect": 0,      # Gesundheits-Auswirkung
            "mood_effect": 0,        # Stimmungs-Auswirkung
            "danger_modifier": 1.0   # Kriminalitäts-Multiplikator
        }

        if self.current_weather == WeatherType.SUNNY:
            effects["pfand_modifier"] = 1.3
            effects["mood_effect"] = 5
            effects["energy_cost"] = 0.9

        elif self.current_weather == WeatherType.CLOUDY:
            effects["pfand_modifier"] = 1.0

        elif self.current_weather == WeatherType.RAINY:
            effects["pfand_modifier"] = 0.7
            effects["energy_cost"] = 1.2
            effects["health_effect"] = -2
            effects["danger_modifier"] = 0.8

        elif self.current_weather == WeatherType.HEAVY_RAIN:
            effects["pfand_modifier"] = 0.4
            effects["energy_cost"] = 1.5
            effects["health_effect"] = -5
            effects["danger_modifier"] = 0.5

        elif self.current_weather == WeatherType.SNOWY:
            effects["pfand_modifier"] = 0.6
            effects["energy_cost"] = 1.4
            effects["health_effect"] = -3
            effects["danger_modifier"] = 0.6

        elif self.current_weather == WeatherType.STORM:
            effects["pfand_modifier"] = 0.3
            effects["energy_cost"] = 2.0
            effects["health_effect"] = -8
            effects["danger_modifier"] = 0.4
            effects["mood_effect"] = -10

        elif self.current_weather == WeatherType.FOG:
            effects["pfand_modifier"] = 0.8
            effects["energy_cost"] = 1.1
            effects["danger_modifier"] = 1.3

        elif self.current_weather == WeatherType.HEAT_WAVE:
            effects["pfand_modifier"] = 1.2
            effects["energy_cost"] = 1.5
            effects["health_effect"] = -4
            effects["mood_effect"] = -5

        elif self.current_weather == WeatherType.FROST:
            effects["pfand_modifier"] = 0.5
            effects["energy_cost"] = 1.6
            effects["health_effect"] = -6
            effects["mood_effect"] = -8

        return effects

    def get_weather_info(self):
        """Gibt Wetter-Informationen zurück"""
        return {
            "weather": self.current_weather.value,
            "temperature": self.temperature,
            "season": self.season,
            "duration": self.weather_duration,
            "effects": self.get_weather_effects()
        }
