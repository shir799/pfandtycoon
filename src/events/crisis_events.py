"""
Krisen-Events für Pfandtycoon
Große, mehrere Tage andauernde Events die das Gameplay stark beeinflussen
"""

import random


class CrisisEventSystem:
    """Verwaltet große Krisen-Events"""

    def __init__(self):
        self.active_crisis = None
        self.crisis_day = 0
        self.crisis_history = []

    def check_for_crisis(self, game_day):
        """Prüft ob eine Krise ausbricht"""
        # Wenn bereits Krise aktiv
        if self.active_crisis:
            return None

        # Sehr geringe Chance auf Krise (ca. 2% pro Tag)
        if random.random() > 0.02:
            return None

        # Neue Krise starten
        crisis = self._generate_crisis()
        self.active_crisis = crisis
        self.crisis_day = 0

        return crisis

    def _generate_crisis(self):
        """Generiert eine zufällige Krise"""
        crises = [
            self._crisis_pandemic,
            self._crisis_economic_crash,
            self._crisis_heatwave,
            self._crisis_flood,
            self._crisis_city_festival,
            self._crisis_riots,
            self._crisis_transport_strike,
            self._crisis_cold_wave
        ]

        crisis_func = random.choice(crises)
        return crisis_func()

    def _crisis_pandemic(self):
        """Pandemie-Krise"""
        return {
            "title": "🦠 PANDEMIE-WARNUNG",
            "description": "Eine Grippewelle erfasst die Stadt!\n\n"
                         "Die Behörden empfehlen, zu Hause zu bleiben.\n"
                         "Geschäfte schließen früher, Parks sind leer.",
            "duration": random.randint(7, 14),
            "effects": {
                "pfand_modifier": 0.3,
                "health_risk": 2.0,
                "energy_cost": 1.3,
                "shop_availability": 0.7
            },
            "daily_events": [
                "Deine Gesundheit verschlechtert sich...",
                "Die Straßen sind gespenstisch leer.",
                "Nur wenige Menschen sind noch unterwegs.",
                "Du fühlst dich schwach und krank."
            ],
            "end_event": {
                "description": "Die Pandemie-Welle ebbt langsam ab.\n"
                             "Die Stadt kehrt zur Normalität zurück.",
                "health_bonus": 20
            },
            "type": "crisis"
        }

    def _crisis_economic_crash(self):
        """Wirtschaftskrise"""
        return {
            "title": "📉 WIRTSCHAFTSKRISE",
            "description": "Die Wirtschaft bricht zusammen!\n\n"
                         "Firmen schließen, Menschen verlieren Jobs.\n"
                         "Mehr Konkurrenz beim Flaschensammeln!",
            "duration": random.randint(10, 20),
            "effects": {
                "pfand_modifier": 0.6,
                "competition": 2.0,
                "price_modifier": 0.8,
                "crime_rate": 1.5
            },
            "daily_events": [
                "Mehr verzweifelte Menschen sammeln Flaschen.",
                "Die Konkurrenz wird härter.",
                "Weniger Menschen kaufen Getränke.",
                "Überall sieht man verzweifelte Gesichter."
            ],
            "end_event": {
                "description": "Die Wirtschaft stabilisiert sich langsam.\n"
                             "Arbeitsplätze kommen zurück.",
                "money_bonus": 50
            },
            "type": "crisis"
        }

    def _crisis_heatwave(self):
        """Extreme Hitzewelle"""
        return {
            "title": "🌡️ EXTREME HITZEWELLE",
            "description": "Rekord-Temperaturen!\n\n"
                         "Die Stadt leidet unter extremer Hitze.\n"
                         "Aber: Menschen trinken MASSENHAFT!",
            "duration": random.randint(5, 10),
            "effects": {
                "pfand_modifier": 2.0,
                "health_risk": 1.8,
                "energy_cost": 1.7,
                "water_need": 2.0
            },
            "daily_events": [
                "Die Hitze ist kaum zu ertragen!",
                "Überall liegen leere Wasserflaschen.",
                "Menschen trinken wie verrückt.",
                "Du schwitzt ohne Ende..."
            ],
            "end_event": {
                "description": "Endlich! Die Hitzewelle bricht.\n"
                             "Kühleres Wetter bringt Erleichterung.",
                "health_bonus": 15
            },
            "type": "crisis"
        }

    def _crisis_flood(self):
        """Überschwemmung"""
        return {
            "title": "🌊 HOCHWASSER-ALARM",
            "description": "Der Rhein tritt über die Ufer!\n\n"
                         "Teile der Stadt sind überflutet.\n"
                         "Viele Gebiete sind nicht erreichbar.",
            "duration": random.randint(5, 8),
            "effects": {
                "pfand_modifier": 0.4,
                "health_risk": 1.5,
                "energy_cost": 1.8,
                "area_access": 0.5
            },
            "daily_events": [
                "Das Wasser steht knöchelhoch.",
                "Viele Straßen sind gesperrt.",
                "Hilfsmannschaften sind im Einsatz.",
                "Die Situation ist gefährlich!"
            ],
            "end_event": {
                "description": "Das Hochwasser zieht sich zurück.\n"
                             "Die Aufräumarbeiten beginnen.",
                "pfand_bonus": 100  # Viele angespülte Flaschen
            },
            "type": "crisis"
        }

    def _crisis_city_festival(self):
        """Mehrtägiges Großfest (POSITIV!)"""
        return {
            "title": "🎉 KÖLNER FESTWOCHE",
            "description": "Die große Festwoche beginnt!\n\n"
                         "Eine Woche lang Party in der ganzen Stadt!\n"
                         "PFAND-PARADIES!",
            "duration": 7,
            "effects": {
                "pfand_modifier": 3.0,
                "mood_bonus": 20,
                "energy_cost": 1.4,
                "crowd_density": 3.0
            },
            "daily_events": [
                "Überall wird gefeiert!",
                "Die Straßen sind voller Menschen und Flaschen!",
                "Du kannst kaum alle Flaschen tragen!",
                "Beste Woche ever für Flaschensammler!"
            ],
            "end_event": {
                "description": "Die Festwoche endet.\n"
                             "Die Stadt räumt auf - und du warst mittendrin!",
                "money_bonus": 200
            },
            "type": "positive_crisis"
        }

    def _crisis_riots(self):
        """Unruhen/Krawalle"""
        return {
            "title": "⚠️ KRAWALLE IN DER STADT",
            "description": "Gewaltsame Proteste eskalieren!\n\n"
                         "Die Polizei riegelt Viertel ab.\n"
                         "Gefährliche Situation auf den Straßen!",
            "duration": random.randint(3, 7),
            "effects": {
                "pfand_modifier": 0.2,
                "health_risk": 2.5,
                "crime_rate": 3.0,
                "police_presence": 3.0
            },
            "daily_events": [
                "Sirenen heulen durch die Nacht.",
                "Rauchschwaden ziehen durch die Straßen.",
                "Die Polizei ist überall.",
                "Du versuchst, den Unruhen auszuweichen."
            ],
            "end_event": {
                "description": "Die Lage beruhigt sich.\n"
                             "Die Stadt kehrt zur Normalität zurück.",
                "stress_relief": 20
            },
            "type": "crisis"
        }

    def _crisis_transport_strike(self):
        """Verkehrs-Streik"""
        return {
            "title": "🚫 TOTAL-STREIK",
            "description": "Öffentlicher Verkehr steht still!\n\n"
                         "Busse und Bahnen fahren nicht.\n"
                         "Die Stadt steht still.",
            "duration": random.randint(3, 5),
            "effects": {
                "pfand_modifier": 0.7,
                "energy_cost": 1.5,
                "area_access": 0.6,
                "foot_traffic": 1.5
            },
            "daily_events": [
                "Kein Bus, keine Bahn...",
                "Du musst alles zu Fuß machen.",
                "Die Beine tun weh vom Laufen.",
                "Wenigstens mehr Menschen zu Fuß unterwegs."
            ],
            "end_event": {
                "description": "Der Streik endet!\n"
                             "Busse und Bahnen fahren wieder.",
                "energy_bonus": 30
            },
            "type": "crisis"
        }

    def _crisis_cold_wave(self):
        """Extreme Kältewelle"""
        return {
            "title": "❄️ EISIGE KÄLTE",
            "description": "Extreme Minusgrade!\n\n"
                         "Die kälteste Woche des Jahrzehnts.\n"
                         "Lebensbedrohliche Kälte!",
            "duration": random.randint(5, 10),
            "effects": {
                "pfand_modifier": 0.3,
                "health_risk": 2.5,
                "energy_cost": 2.0,
                "shelter_need": 3.0
            },
            "daily_events": [
                "Die Kälte schneidet ins Gesicht.",
                "Alles ist gefroren.",
                "Du zitterst am ganzen Körper.",
                "Überleben wird zum Kampf!"
            ],
            "end_event": {
                "description": "Das Wetter wird milder.\n"
                             "Du hast die Kältewelle überlebt!",
                "health_bonus": 25,
                "achievement": "Kältewelle überlebt"
            },
            "type": "crisis"
        }

    def update_crisis(self):
        """Aktualisiert aktive Krise"""
        if not self.active_crisis:
            return None

        self.crisis_day += 1

        # Tägliches Event während Krise
        if self.crisis_day < self.active_crisis['duration']:
            events = self.active_crisis.get('daily_events', [])
            return {
                "message": random.choice(events) if events else "Die Krise dauert an...",
                "day": self.crisis_day,
                "total": self.active_crisis['duration']
            }

        # Krise endet
        end_event = self.active_crisis.get('end_event', {})
        self.crisis_history.append(self.active_crisis)
        self.active_crisis = None
        self.crisis_day = 0

        return {
            "crisis_ended": True,
            "end_event": end_event
        }

    def get_active_crisis(self):
        """Gibt aktive Krise zurück"""
        return self.active_crisis

    def get_crisis_effects(self):
        """Gibt Effekte der aktiven Krise zurück"""
        if not self.active_crisis:
            return {}
        return self.active_crisis.get('effects', {})
