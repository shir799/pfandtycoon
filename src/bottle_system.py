"""
Pfandflaschen-System für Pfandtycoon
Das "ehrliche" Geschäftsmodell
"""
import random
from typing import List, Tuple


class BottleType:
    """Typen von Pfandflaschen"""
    PLASTIC_SMALL = ("Plastikflasche 0,5L", 0.25)
    PLASTIC_LARGE = ("Plastikflasche 1,5L", 0.25)
    GLASS_BEER = ("Bierflasche", 0.08)
    GLASS_BOTTLE = ("Glasflasche", 0.15)
    CRATE_BEER = ("Bierkiste (20 Flaschen)", 3.10)  # 20x0.08 + 1.50 Kiste
    CAN = ("Dose", 0.25)

    ALL_TYPES = [
        PLASTIC_SMALL,
        PLASTIC_LARGE,
        GLASS_BEER,
        GLASS_BOTTLE,
        CRATE_BEER,
        CAN
    ]


class Location:
    """Sammel-Locations"""
    def __init__(self, name: str, bottle_rate: float, danger: float, description: str):
        self.name = name
        self.bottle_rate = bottle_rate  # Durchschnittliche Flaschen pro Suche
        self.danger = danger  # 0-1, Risiko von negativen Events
        self.description = description


class LocationDatabase:
    """Verfügbare Sammel-Orte"""

    LOCATIONS = {
        "park": Location(
            name="Stadtpark",
            bottle_rate=3.5,
            danger=0.1,
            description="Entspannter Park, wenig Flaschen aber sicher"
        ),
        "festival": Location(
            name="Festival-Gelände",
            bottle_rate=15.0,
            danger=0.3,
            description="Nach Events viele Flaschen! Aber Konkurrenz"
        ),
        "containers": Location(
            name="Müllcontainer",
            bottle_rate=5.0,
            danger=0.4,
            description="Gute Ausbeute, aber etwas eklig und riskant"
        ),
        "street": Location(
            name="Straßen/Gehwege",
            bottle_rate=4.0,
            danger=0.2,
            description="Mittlere Ausbeute, Leute könnten komisch gucken"
        ),
        "supermarket": Location(
            name="Supermarkt-Parkplatz",
            bottle_rate=6.0,
            danger=0.15,
            description="Gut, Leute lassen oft Flaschen da"
        ),
        "stadium": Location(
            name="Stadion (nach Spiel)",
            bottle_rate=20.0,
            danger=0.5,
            description="JACKPOT nach Spielen! Aber gefährlich und selten"
        )
    }


class BottleSystem:
    """System für Pfandflaschen-Sammeln"""

    def __init__(self):
        self.inventory: List[Tuple[str, float]] = []  # (name, value)
        self.total_collected = 0
        self.total_money_earned = 0.0
        self.reputation = 0  # Bei Automaten bekannt

    def collect_bottles(self, location_id: str) -> Tuple[List[Tuple[str, float]], str]:
        """
        Sammle Flaschen an Location
        Returns: (gefundene_flaschen, event_text)
        """
        location = LocationDatabase.LOCATIONS.get(location_id)

        if not location:
            return [], "Unbekannte Location!"

        # Berechne wie viele Flaschen
        base_amount = location.bottle_rate
        actual_amount = max(0, int(random.gauss(base_amount, base_amount * 0.3)))

        found_bottles = []
        event_text = f"Du durchsuchst {location.name}...\n"

        for _ in range(actual_amount):
            bottle_type = random.choice(BottleType.ALL_TYPES)
            found_bottles.append(bottle_type)
            self.inventory.append(bottle_type)
            self.total_collected += 1

        total_value = sum(b[1] for b in found_bottles)
        event_text += f"Gefunden: {len(found_bottles)} Flaschen im Wert von €{total_value:.2f}!\n"

        # Zufällige Events basierend auf Danger
        if random.random() < location.danger:
            event = self._random_event(location)
            event_text += f"\n{event}"

        return found_bottles, event_text

    def _random_event(self, location: Location) -> str:
        """Zufälliges Event beim Sammeln"""
        events = [
            "Ein paar Jugendliche lachen dich aus...",
            "Jemand gibt dir mitleidig 1€ - hey, Geld ist Geld!",
            "Du findest auch ein 50-Cent-Stück!",
            "Ein Hund bellt dich an, du musst fliehen!",
            "Security kommt - Zeit zu gehen!",
            "Ein anderer Sammler ist sauer - das war sein Revier!",
            "Jemand fragt ob es dir gut geht...",
            "Du schneidest dich an einer kaputten Flasche - Au!"
        ]

        return f"⚠️  {random.choice(events)}"

    def return_bottles(self) -> Tuple[float, str]:
        """
        Bringe Flaschen zum Automaten
        Returns: (geld, text)
        """
        if not self.inventory:
            return 0.0, "Du hast keine Flaschen!"

        total_value = sum(b[1] for b in self.inventory)
        bottle_count = len(self.inventory)

        self.inventory.clear()
        self.total_money_earned += total_value
        self.reputation += 1

        # Zufällige Bonus-Chance
        bonus = 0.0
        bonus_text = ""

        if random.random() < 0.05:  # 5% Chance
            bonus = random.uniform(5, 20)
            bonus_text = f"\n🎉 Du findest €{bonus:.2f} im Rückgabefach!"
            total_value += bonus

        text = f"""
{'='*40}
PFANDRÜCKGABE
{'='*40}
Flaschen: {bottle_count}
Wert: €{total_value:.2f}
{bonus_text}
{'='*40}
"""

        return total_value, text

    def get_inventory_value(self) -> float:
        """Berechne Wert des aktuellen Inventars"""
        return sum(b[1] for b in self.inventory)

    def get_statistics(self) -> dict:
        """Hole Statistiken"""
        return {
            "total_collected": self.total_collected,
            "total_earned": self.total_money_earned,
            "current_inventory": len(self.inventory),
            "current_value": self.get_inventory_value(),
            "reputation": self.reputation
        }

    def get_status(self) -> str:
        """Status-String"""
        stats = self.get_statistics()

        status = f"""
=== PFANDFLASCHEN-STATUS ===
Aktuell im Inventar: {stats['current_inventory']} Flaschen (€{stats['current_value']:.2f})

Gesamt-Statistiken:
- Gesammelte Flaschen: {stats['total_collected']}
- Verdientes Geld: €{stats['total_earned']:.2f}
- Reputation: {stats['reputation']}
"""
        return status

    def get_locations(self) -> str:
        """Liste alle Locations"""
        locations = "\n=== SAMMEL-ORTE ===\n\n"

        for loc_id, location in LocationDatabase.LOCATIONS.items():
            locations += f"{location.name}\n"
            locations += f"  {location.description}\n"
            locations += f"  Durchschn. Flaschen: ~{location.bottle_rate:.1f}\n"
            locations += f"  Risiko: {'⚠️ ' * int(location.danger * 5)}\n"
            locations += "\n"

        return locations
