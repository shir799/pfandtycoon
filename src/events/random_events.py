"""
Zufalls-Events für Pfandtycoon
Verschiedene zufällige Ereignisse die während des Spiels auftreten können
"""

import random


class RandomEventGenerator:
    """Generiert zufällige Events"""

    def __init__(self):
        self.event_cooldown = 0
        self.last_event_type = None

    def check_for_event(self, player, location=None):
        """Prüft ob ein Event auftritt"""
        if self.event_cooldown > 0:
            self.event_cooldown -= 1
            return None

        # Basis-Chance für Event: 15%
        if random.random() > 0.15:
            return None

        # Event auswählen
        event = self._select_event(player, location)

        # Cooldown setzen (verhindert zu viele Events)
        self.event_cooldown = random.randint(2, 5)

        return event

    def _select_event(self, player, location):
        """Wählt ein passendes Event aus"""
        # Event-Pool basierend auf Spieler-Status
        available_events = []

        # Standard-Events (immer möglich)
        available_events.extend([
            self._event_found_valuables,
            self._event_helpful_stranger,
            self._event_lucky_find
        ])

        # Nur wenn Geld vorhanden
        if player.money > 50:
            available_events.extend([
                self._event_pickpocket,
                self._event_robbery
            ])

        # Nur wenn draußen unterwegs
        if location and location != "Unterkunft":
            available_events.extend([
                self._event_police_check,
                self._event_meet_competitor,
                self._event_injured
            ])

        # Nur wenn Gesundheit niedrig
        if hasattr(player, 'health') and player.health < 50:
            available_events.append(self._event_health_crisis)

        # Nur wenn Energie niedrig
        if player.energy < 30:
            available_events.append(self._event_exhaustion)

        # Event ausführen
        event_func = random.choice(available_events)
        return event_func(player, location)

    def _event_police_check(self, player, location):
        """Polizei-Kontrolle"""
        outcomes = []

        # Wenn Spieler illegale Items hat
        has_illegal = False
        if hasattr(player, 'inventory'):
            for item in player.inventory:
                if 'cannabis' in item.lower() or 'drogen' in item.lower():
                    has_illegal = True
                    break

        if has_illegal:
            fine = random.randint(100, 500)
            outcomes.append({
                "title": "🚔 Polizei-Kontrolle!",
                "description": f"Die Polizei kontrolliert dich bei {location}!\n\n"
                             f"Sie finden illegale Substanzen bei dir...\n"
                             f"Du musst ein Bußgeld von {fine}€ zahlen!",
                "effects": {
                    "money": -min(fine, player.money),
                    "reputation": -10,
                    "stress": 20
                },
                "type": "negative"
            })
        else:
            outcomes.append({
                "title": "🚔 Polizei-Kontrolle",
                "description": f"Die Polizei kontrolliert dich bei {location}.\n\n"
                             "Zum Glück hast du nichts Illegales dabei.\n"
                             "Nach kurzer Befragung lassen sie dich gehen.",
                "effects": {
                    "stress": 10
                },
                "type": "neutral"
            })

        return random.choice(outcomes)

    def _event_found_valuables(self, player, location):
        """Wertgegenstände gefunden"""
        finds = [
            {"item": "Goldring", "value": 150, "rarity": 0.05},
            {"item": "Silberkette", "value": 80, "rarity": 0.1},
            {"item": "Geldbörse mit Geld", "value": 50, "rarity": 0.15},
            {"item": "Alte Münzsammlung", "value": 120, "rarity": 0.08},
            {"item": "Designer-Sonnenbrille", "value": 60, "rarity": 0.12},
            {"item": "Funktionstüchtiges Handy", "value": 100, "rarity": 0.07},
            {"item": "Vintage-Uhr", "value": 200, "rarity": 0.03},
        ]

        # Gewichtete Auswahl
        weights = [f["rarity"] for f in finds]
        find = random.choices(finds, weights=weights)[0]

        return {
            "title": "✨ Wertvoller Fund!",
            "description": f"Du findest einen wertvollen Gegenstand: {find['item']}!\n\n"
                         f"Du kannst ihn für {find['value']}€ verkaufen.",
            "effects": {
                "money": find['value'],
                "mood": 15
            },
            "type": "positive"
        }

    def _event_pickpocket(self, player, location):
        """Taschendieb"""
        stolen = min(random.randint(20, 100), player.money)

        return {
            "title": "👤 Taschendieb!",
            "description": f"Jemand rempelt dich an bei {location}.\n\n"
                         f"Erst später merkst du: {stolen}€ fehlen aus deiner Tasche!",
            "effects": {
                "money": -stolen,
                "mood": -10,
                "stress": 15
            },
            "type": "negative"
        }

    def _event_robbery(self, player, location):
        """Überfall"""
        stolen = min(random.randint(50, 200), player.money)

        # Chance auf Verletzung
        injured = random.random() < 0.3
        health_loss = random.randint(10, 30) if injured else 0

        description = f"Du wirst bei {location} überfallen!\n\n"
        description += f"Die Täter stehlen {stolen}€ von dir."

        if injured:
            description += f"\nDu wirst dabei verletzt! (-{health_loss} Gesundheit)"

        return {
            "title": "⚠️ Überfall!",
            "description": description,
            "effects": {
                "money": -stolen,
                "health": -health_loss,
                "mood": -20,
                "stress": 30
            },
            "type": "negative"
        }

    def _event_helpful_stranger(self, player, location):
        """Hilfsbereiter Fremder"""
        help_types = [
            {
                "description": "Ein freundlicher Passant gibt dir einen Tipp wo viele Flaschen liegen.",
                "effect": "pfand_bonus",
                "value": 20
            },
            {
                "description": "Jemand schenkt dir ein belegtes Brötchen.",
                "effect": "energy",
                "value": 20
            },
            {
                "description": "Ein Fremder gibt dir 10€ mit den Worten: 'Kopf hoch, wird schon wieder!'",
                "effect": "money",
                "value": 10
            },
            {
                "description": "Jemand gibt dir einen gutgemeinten Rat für dein Leben.",
                "effect": "mood",
                "value": 15
            }
        ]

        help_event = random.choice(help_types)

        return {
            "title": "😊 Hilfsbereiter Fremder",
            "description": help_event["description"],
            "effects": {
                help_event["effect"]: help_event["value"],
                "mood": 10
            },
            "type": "positive"
        }

    def _event_lucky_find(self, player, location):
        """Glücksmoment - großer Fund"""
        lucky_finds = [
            {
                "title": "Pfand-Jackpot!",
                "description": "Du findest einen ganzen Sack voller Pfandflaschen!\n\n"
                             "Das sind mindestens 50 Flaschen!",
                "bottles": 50
            },
            {
                "title": "Festival-Nachschlag",
                "description": "Nach einem Festival findest du einen unglaublichen Berg an Flaschen!\n\n"
                             "Hunderte Flaschen liegen überall verstreut!",
                "bottles": 150
            },
            {
                "title": "Vergessene Kiste",
                "description": "Du findest eine vergessene Getränkekiste mit Pfand!",
                "bottles": 20
            }
        ]

        find = random.choice(lucky_finds)
        value = find["bottles"] * 0.25  # 0.25€ pro Flasche

        return {
            "title": f"🍀 {find['title']}",
            "description": find["description"] + f"\n\nWert: {value}€!",
            "effects": {
                "money": value,
                "mood": 25,
                "energy": -10
            },
            "type": "positive"
        }

    def _event_health_crisis(self, player, location):
        """Gesundheitskrise"""
        crises = [
            {
                "title": "Erkältung",
                "description": "Du fühlst dich plötzlich sehr schlecht.\n\n"
                             "Eine Erkältung macht dir zu schaffen.",
                "health": -15,
                "energy": -20
            },
            {
                "title": "Magenschmerzen",
                "description": "Starke Magenschmerzen plagen dich.\n\n"
                             "Vielleicht war das Essen schlecht...",
                "health": -10,
                "energy": -15
            },
            {
                "title": "Erschöpfung",
                "description": "Dein Körper streikt!\n\n"
                             "Du bist völlig erschöpft und musst dich ausruhen.",
                "health": -5,
                "energy": -30
            }
        ]

        crisis = random.choice(crises)

        return {
            "title": f"🤒 {crisis['title']}",
            "description": crisis["description"],
            "effects": {
                "health": crisis["health"],
                "energy": crisis["energy"],
                "mood": -15
            },
            "type": "negative"
        }

    def _event_exhaustion(self, player, location):
        """Erschöpfung"""
        return {
            "title": "😴 Totale Erschöpfung",
            "description": "Du kannst kaum noch die Augen offenhalten.\n\n"
                         "Dein Körper braucht dringend Ruhe!",
            "effects": {
                "energy": -10,
                "mood": -10
            },
            "type": "negative"
        }

    def _event_meet_competitor(self, player, location):
        """Treffen mit Konkurrent"""
        outcomes = [
            {
                "description": "Ein anderer Flaschensammler zeigt dir sein Revier.\n\n"
                             "'Hier sammle ich! Such dir nen anderen Platz!'",
                "effect": "negative",
                "mood": -10
            },
            {
                "description": "Ein erfahrener Sammler gibt dir Tipps.\n\n"
                             "'Die besten Flaschen findest du früh morgens!'",
                "effect": "positive",
                "mood": 10
            },
            {
                "description": "Du triffst einen Konkurrenten, aber ihr teilt das Gebiet fair auf.",
                "effect": "neutral",
                "mood": 0
            }
        ]

        outcome = random.choice(outcomes)

        return {
            "title": "👥 Konkurrent getroffen",
            "description": outcome["description"],
            "effects": {
                "mood": outcome["mood"]
            },
            "type": outcome["effect"]
        }

    def _event_injured(self, player, location):
        """Verletzung"""
        injuries = [
            {
                "title": "Schnittwunde",
                "description": "Du schneidest dich an einer kaputten Flasche!",
                "health": -15
            },
            {
                "title": "Sturz",
                "description": "Du stolperst und fällst hin!",
                "health": -10
            },
            {
                "title": "Zerrung",
                "description": "Du hebst zu schnell eine schwere Tasche - Zerrung!",
                "health": -8
            }
        ]

        injury = random.choice(injuries)

        return {
            "title": f"🤕 {injury['title']}",
            "description": injury["description"],
            "effects": {
                "health": injury["health"],
                "mood": -10
            },
            "type": "negative"
        }
