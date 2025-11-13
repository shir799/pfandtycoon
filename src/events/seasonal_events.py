"""
Saison- und Jahreszeiten-System für Pfandtycoon
Verschiedene Jahreszeiten mit speziellen Events und Auswirkungen
"""

import random
from datetime import datetime


class SeasonalEventSystem:
    """Verwaltet Jahreszeiten und saisonale Events"""

    def __init__(self):
        self.current_season = self._get_current_season()
        self.season_day = 0
        self.seasonal_modifiers = {}

    def _get_current_season(self):
        """Bestimmt aktuelle Jahreszeit"""
        month = datetime.now().month
        if month in [12, 1, 2]:
            return "Winter"
        elif month in [3, 4, 5]:
            return "Frühling"
        elif month in [6, 7, 8]:
            return "Sommer"
        else:
            return "Herbst"

    def get_season_info(self):
        """Gibt Informationen zur aktuellen Jahreszeit"""
        season_data = {
            "Winter": {
                "description": "Der kalte Winter macht das Leben auf der Straße schwer.",
                "pfand_modifier": 0.7,
                "energy_cost": 1.4,
                "health_risk": 1.5,
                "special_items": ["Glühwein-Tassen", "Weihnachtsmarkt-Becher"]
            },
            "Frühling": {
                "description": "Der Frühling bringt neues Leben und mehr Menschen nach draußen.",
                "pfand_modifier": 1.1,
                "energy_cost": 0.9,
                "health_risk": 0.8,
                "special_items": ["Bier-Flaschen", "Radler-Dosen"]
            },
            "Sommer": {
                "description": "Der Sommer ist die beste Zeit für Flaschensammler!",
                "pfand_modifier": 1.5,
                "energy_cost": 1.2,
                "health_risk": 1.1,
                "special_items": ["Club-Mate", "Fritz-Cola", "Bionade"]
            },
            "Herbst": {
                "description": "Der Herbst bringt wechselhaftes Wetter.",
                "pfand_modifier": 1.0,
                "energy_cost": 1.0,
                "health_risk": 1.2,
                "special_items": ["Apfelwein-Flaschen", "Kürbisbier"]
            }
        }

        return season_data[self.current_season]

    def check_seasonal_event(self):
        """Prüft auf saisonale Events"""
        season = self.current_season

        # Nur mit gewisser Wahrscheinlichkeit
        if random.random() > 0.1:
            return None

        if season == "Winter":
            return self._winter_event()
        elif season == "Frühling":
            return self._spring_event()
        elif season == "Sommer":
            return self._summer_event()
        else:
            return self._autumn_event()

    def _winter_event(self):
        """Winter-spezifische Events"""
        events = [
            {
                "title": "❄️ Schneeballschlacht",
                "description": "Kinder veranstalten eine Schneeballschlacht im Park.\n\n"
                             "Ihre Getränke-Flaschen liegen im Schnee verstreut.",
                "pfand": 15,
                "mood": 5
            },
            {
                "title": "☕ Weihnachtsmarkt",
                "description": "Der Weihnachtsmarkt ist geöffnet!\n\n"
                             "Glühwein-Becher haben auch Pfand!",
                "pfand": 40,
                "mood": 10,
                "warmth": 20
            },
            {
                "title": "🎿 Rodelhang",
                "description": "Bei der Rodelbahn im Stadtwald liegen Thermosflaschen und Pfandflaschen.",
                "pfand": 20,
                "mood": 5
            },
            {
                "title": "🌨️ Wintereinbruch",
                "description": "Plötzlicher Wintereinbruch!\n\n"
                             "Die Leute flüchten nach drinnen und lassen viele Flaschen zurück.",
                "pfand": 30,
                "health": -10,
                "mood": -5
            },
            {
                "title": "🏂 Winterfest",
                "description": "Winterfest in der Innenstadt!\n\n"
                             "Eisstockschießen und Glühweinstand bedeuten viele Becher.",
                "pfand": 50,
                "mood": 15
            }
        ]

        event = random.choice(events)
        effects = {
            "pfand_bonus": event.get("pfand", 0),
            "mood": event.get("mood", 0),
            "health": event.get("health", 0)
        }

        return {
            "title": event["title"],
            "description": event["description"],
            "effects": effects,
            "type": "seasonal",
            "season": "Winter"
        }

    def _spring_event(self):
        """Frühling-spezifische Events"""
        events = [
            {
                "title": "🌸 Kirschblütenfest",
                "description": "Die Kirschblüten blühen!\n\n"
                             "Viele Leute machen Picknicks im Park - viele Flaschen!",
                "pfand": 60,
                "mood": 15
            },
            {
                "title": "🚴 Fahrrad-Tour",
                "description": "Eine Fahrrad-Tour macht Station am Rhein.\n\n"
                             "Die Radler haben viele Getränke dabei.",
                "pfand": 35,
                "mood": 10
            },
            {
                "title": "🌱 Frühjahrsputz",
                "description": "Die Stadt veranstaltet einen Frühjahrsputz!\n\n"
                             "Überall werden alte Flaschen entsorgt.",
                "pfand": 45,
                "mood": 10,
                "reputation": 5
            },
            {
                "title": "⚡ Frühlingsgewitter",
                "description": "Ein plötzliches Gewitter überrascht die Leute.\n\n"
                             "In der Hektik werden viele Flaschen zurückgelassen.",
                "pfand": 40,
                "health": -5
            },
            {
                "title": "🎵 Straßenmusik-Festival",
                "description": "Straßenmusiker bespielen die Innenstadt!\n\n"
                             "Zuhörer trinken und feiern.",
                "pfand": 50,
                "mood": 20
            }
        ]

        event = random.choice(events)
        effects = {
            "pfand_bonus": event.get("pfand", 0),
            "mood": event.get("mood", 0),
            "health": event.get("health", 0),
            "reputation": event.get("reputation", 0)
        }

        return {
            "title": event["title"],
            "description": event["description"],
            "effects": effects,
            "type": "seasonal",
            "season": "Frühling"
        }

    def _summer_event(self):
        """Sommer-spezifische Events"""
        events = [
            {
                "title": "🏖️ Hitzewelle am Rhein",
                "description": "Extreme Hitze! Tausende strömen zum Rheinufer.\n\n"
                             "ÜBERALL Flaschen! Das absolute Pfand-Paradies!",
                "pfand": 150,
                "mood": 20,
                "health": -10
            },
            {
                "title": "🎸 Open-Air-Konzert",
                "description": "Großes Konzert im Tanzbrunnen!\n\n"
                             "Nach dem Konzert: Hunderte Flaschen!",
                "pfand": 120,
                "mood": 25
            },
            {
                "title": "⛱️ Beach-Volleyball",
                "description": "Beach-Volleyball-Turnier am Fühlinger See!\n\n"
                             "Sportler trinken viel - viele Flaschen!",
                "pfand": 80,
                "mood": 15
            },
            {
                "title": "🍦 Eisdiele-Boom",
                "description": "Die Eisdielen sind überfüllt!\n\n"
                             "Viele kaufen auch Getränke mit Pfand.",
                "pfand": 40,
                "mood": 10
            },
            {
                "title": "🌅 Sunset-Party",
                "description": "Sonnenuntergangs-Party am Rhein!\n\n"
                             "Die Leute feiern bis spät in die Nacht.",
                "pfand": 100,
                "mood": 20,
                "energy": -15
            },
            {
                "title": "🎆 Sommerfest",
                "description": "Das große Sommerfest der Stadt!\n\n"
                             "3 Tage Party - 3 Tage Pfand-Bonanza!",
                "pfand": 200,
                "mood": 30
            }
        ]

        event = random.choice(events)
        effects = {
            "pfand_bonus": event.get("pfand", 0),
            "mood": event.get("mood", 0),
            "health": event.get("health", 0),
            "energy": event.get("energy", 0)
        }

        return {
            "title": event["title"],
            "description": event["description"],
            "effects": effects,
            "type": "seasonal",
            "season": "Sommer"
        }

    def _autumn_event(self):
        """Herbst-spezifische Events"""
        events = [
            {
                "title": "🍂 Herbstmarkt",
                "description": "Der Herbstmarkt öffnet seine Pforten!\n\n"
                             "Apfelwein und Kürbissuppe - und Pfandflaschen!",
                "pfand": 55,
                "mood": 12
            },
            {
                "title": "🎃 Halloween-Party",
                "description": "Halloween-Feiern überall in der Stadt!\n\n"
                             "Kostümierte Menschen feiern - viele Flaschen!",
                "pfand": 90,
                "mood": 18
            },
            {
                "title": "🍁 Drachen steigen",
                "description": "Perfektes Wetter zum Drachensteigen!\n\n"
                             "Familien im Park lassen Flaschen zurück.",
                "pfand": 30,
                "mood": 8
            },
            {
                "title": "🌧️ Herbststurm",
                "description": "Ein heftiger Herbststurm fegt durch die Stadt.\n\n"
                             "Mülltonnen sind umgekippt - Flaschen überall!",
                "pfand": 70,
                "health": -8,
                "mood": -5
            },
            {
                "title": "🍷 Weinfest",
                "description": "Das Weinfest am Rhein!\n\n"
                             "Weinproben und fröhliche Menschen.",
                "pfand": 65,
                "mood": 15
            },
            {
                "title": "🏃 Stadtmarathon",
                "description": "Der Köln-Marathon findet statt!\n\n"
                             "Tausende Läufer - tausende Flaschen an der Strecke!",
                "pfand": 110,
                "mood": 20
            }
        ]

        event = random.choice(events)
        effects = {
            "pfand_bonus": event.get("pfand", 0),
            "mood": event.get("mood", 0),
            "health": event.get("health", 0)
        }

        return {
            "title": event["title"],
            "description": event["description"],
            "effects": effects,
            "type": "seasonal",
            "season": "Herbst"
        }

    def get_seasonal_modifiers(self):
        """Gibt saisonale Modifikatoren zurück"""
        info = self.get_season_info()
        return {
            "pfand_modifier": info["pfand_modifier"],
            "energy_cost": info["energy_cost"],
            "health_risk": info["health_risk"]
        }
