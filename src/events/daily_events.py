"""
Tages-Events für Pfandtycoon
Spezielle Events die an bestimmten Tagen oder regelmäßig auftreten
"""

import random
from datetime import datetime


class DailyEventSystem:
    """Verwaltet tägliche und spezielle Events"""

    def __init__(self):
        self.active_events = []
        self.event_history = []

    def check_daily_events(self, game_day, weekday, weather):
        """Prüft ob heute spezielle Events stattfinden"""
        events = []

        # Wochenend-Events
        if weekday in [5, 6]:  # Samstag, Sonntag
            if random.random() < 0.3:
                events.append(self._weekend_party_event())

        # Fußball-Events (zufällig an Wochenenden)
        if weekday == 6 and random.random() < 0.4:  # Sonntag
            events.append(self._football_match_event())

        # Markt-Tag (Samstag)
        if weekday == 5:
            events.append(self._market_day_event())

        # Festival-Events (Sommer, Wochenende)
        if weather.season == "Sommer" and weekday in [5, 6]:
            if random.random() < 0.2:
                events.append(self._festival_event())

        # Feiertags-Events
        holiday_event = self._check_holidays()
        if holiday_event:
            events.append(holiday_event)

        # Spontane Stadt-Events
        if random.random() < 0.15:
            events.append(self._random_city_event())

        self.active_events = events
        return events

    def _weekend_party_event(self):
        """Wochenend-Party Event"""
        party_locations = [
            "am Rheinufer",
            "im Stadtpark",
            "auf dem Kölner Ring",
            "in der Altstadt",
            "am Aachener Weiher"
        ]

        location = random.choice(party_locations)
        bottles = random.randint(30, 80)

        return {
            "title": "🎉 Wochenend-Party",
            "description": f"Eine Party fand {location} statt!\n\n"
                         f"Überall liegen Flaschen herum - ca. {bottles} Stück!",
            "location": location,
            "effects": {
                "pfand_bonus": bottles * 0.25,
                "bottles_available": bottles
            },
            "duration": 1,
            "type": "positive"
        }

    def _football_match_event(self):
        """Fußballspiel Event"""
        teams = [
            {"home": "1. FC Köln", "away": "Borussia Dortmund"},
            {"home": "1. FC Köln", "away": "Bayern München"},
            {"home": "1. FC Köln", "away": "Schalke 04"},
            {"home": "1. FC Köln", "away": "Gladbach"}
        ]

        match = random.choice(teams)
        bottles = random.randint(100, 300)

        return {
            "title": "⚽ Bundesliga-Spiel",
            "description": f"{match['home']} gegen {match['away']}!\n\n"
                         f"Das Stadion und die Kneipen sind voll.\n"
                         f"Nach dem Spiel: MASSENHAFT Flaschen! ({bottles} Stück)",
            "location": "Rhein-Energie-Stadion Umgebung",
            "effects": {
                "pfand_bonus": bottles * 0.25,
                "bottles_available": bottles,
                "energy_cost": 1.3  # Viel laufen nötig
            },
            "duration": 1,
            "type": "positive"
        }

    def _market_day_event(self):
        """Markttag Event"""
        return {
            "title": "🛒 Wochenmarkt",
            "description": "Heute ist Markttag auf dem Neumarkt!\n\n"
                         "Viele Besucher trinken etwas beim Bummel.\n"
                         "Gute Chance für Pfandflaschen!",
            "location": "Neumarkt",
            "effects": {
                "pfand_bonus": 15,
                "bottles_available": 40,
                "social_bonus": 10  # Mehr soziale Interaktionen
            },
            "duration": 1,
            "type": "positive"
        }

    def _festival_event(self):
        """Festival Event"""
        festivals = [
            {
                "name": "Rheinkirmes",
                "bottles": 500,
                "location": "Deutz",
                "description": "Die größte Kirmes am Rhein!"
            },
            {
                "name": "Christopher Street Day",
                "bottles": 300,
                "location": "Innenstadt",
                "description": "CSD Parade durch die Stadt!"
            },
            {
                "name": "Kölner Lichter",
                "bottles": 400,
                "location": "Rheinufer",
                "description": "Feuerwerk am Rhein!"
            },
            {
                "name": "Stadtfest",
                "bottles": 250,
                "location": "Altstadt",
                "description": "Großes Stadtfest!"
            },
            {
                "name": "Open-Air-Konzert",
                "bottles": 350,
                "location": "Tanzbrunnen",
                "description": "Großes Konzert-Event!"
            }
        ]

        festival = random.choice(festivals)

        return {
            "title": f"🎪 {festival['name']}",
            "description": f"{festival['description']}\n\n"
                         f"Location: {festival['location']}\n"
                         f"MASSIVER Pfand-Ansturm! ({festival['bottles']} Flaschen)",
            "location": festival['location'],
            "effects": {
                "pfand_bonus": festival['bottles'] * 0.25,
                "bottles_available": festival['bottles'],
                "energy_cost": 1.5,  # Sehr anstrengend
                "mood": 20  # Festliche Stimmung
            },
            "duration": 2,  # 2 Tage Nachschlag
            "type": "positive"
        }

    def _check_holidays(self):
        """Prüft auf Feiertage"""
        today = datetime.now()
        month = today.month
        day = today.day

        # Neujahr
        if month == 1 and day == 1:
            return {
                "title": "🎆 Neujahr",
                "description": "Frohes Neues Jahr!\n\n"
                             "Die Straßen sind übersät mit Flaschen von der Silvesterparty!",
                "effects": {
                    "pfand_bonus": 200,
                    "bottles_available": 800,
                    "mood": 10
                },
                "duration": 1,
                "type": "holiday"
            }

        # Karneval (ungefähr)
        if month == 2 and day in range(20, 28):
            return {
                "title": "🎭 Karneval",
                "description": "Alaaf! Karneval in Köln!\n\n"
                             "Die Stadt ist im Ausnahmezustand.\n"
                             "ÜBERALL Flaschen - das Pfand-Paradies!",
                "effects": {
                    "pfand_bonus": 500,
                    "bottles_available": 2000,
                    "mood": 30,
                    "energy_cost": 1.3
                },
                "duration": 3,  # Drei tolle Tage
                "type": "holiday"
            }

        # Weihnachten
        if month == 12 and day in [24, 25, 26]:
            return {
                "title": "🎄 Weihnachten",
                "description": "Frohe Weihnachten!\n\n"
                             "Ein freundlicher Mensch gibt dir ein Weihnachtsgeschenk.",
                "effects": {
                    "money": 50,
                    "mood": 25,
                    "food": 100
                },
                "duration": 1,
                "type": "holiday"
            }

        # Tag der Deutschen Einheit
        if month == 10 and day == 3:
            return {
                "title": "🇩🇪 Tag der Deutschen Einheit",
                "description": "Feiertag! Viele Leute sind draußen unterwegs.",
                "effects": {
                    "pfand_bonus": 50,
                    "bottles_available": 150
                },
                "duration": 1,
                "type": "holiday"
            }

        return None

    def _random_city_event(self):
        """Zufälliges Stadt-Event"""
        events = [
            {
                "title": "Demonstration",
                "description": "Eine große Demo zieht durch die Stadt.\n\n"
                             "Viele Menschen sind unterwegs - gute Pfand-Chancen!",
                "pfand_bonus": 40,
                "bottles": 120
            },
            {
                "title": "Straßenfest",
                "description": "Ein spontanes Straßenfest im Viertel!\n\n"
                             "Musik, Essen, Trinken - und Flaschen!",
                "pfand_bonus": 60,
                "bottles": 180
            },
            {
                "title": "Flohmarkt",
                "description": "Großer Flohmarkt im Belgischen Viertel.\n\n"
                             "Viele Besucher, viele Getränke!",
                "pfand_bonus": 30,
                "bottles": 90
            },
            {
                "title": "Uni-Party",
                "description": "Die Studenten feiern am Campus!\n\n"
                             "Party-Stimmung bedeutet viele Flaschen.",
                "pfand_bonus": 50,
                "bottles": 150
            },
            {
                "title": "Firmenlauf",
                "description": "Firmenlauf durch die Stadt!\n\n"
                             "Tausende Läufer trinken an den Versorgungsstationen.",
                "pfand_bonus": 70,
                "bottles": 200
            }
        ]

        event = random.choice(events)

        return {
            "title": f"🏙️ {event['title']}",
            "description": event["description"],
            "effects": {
                "pfand_bonus": event['pfand_bonus'],
                "bottles_available": event['bottles']
            },
            "duration": 1,
            "type": "city_event"
        }

    def get_active_events(self):
        """Gibt aktuell aktive Events zurück"""
        return self.active_events

    def update_events(self):
        """Aktualisiert Event-Dauer"""
        for event in self.active_events[:]:
            event['duration'] -= 1
            if event['duration'] <= 0:
                self.active_events.remove(event)
                self.event_history.append(event)
