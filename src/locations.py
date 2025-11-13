"""
Pfandtycoon - Locations-System
Verwaltet alle Orte im Spiel und deren Eigenschaften
"""

import random
from items import Bottle
from config import LOCATIONS


class Location:
    """
    Repräsentiert einen Ort im Spiel
    """

    def __init__(self, name, properties):
        """
        Initialisiert eine Location

        Args:
            name (str): Name der Location
            properties (dict): Dictionary mit Location-Eigenschaften
        """
        self.name = name
        self.description = properties.get("description", "")
        self.search_enabled = properties.get("search_enabled", False)
        self.can_sleep = properties.get("can_sleep", False)
        self.can_return_bottles = properties.get("can_return_bottles", False)
        self.travel_cost = properties.get("travel_cost", 0)
        self.bottle_spawn_rate = properties.get("bottle_spawn_rate", 0)
        self.min_bottles = properties.get("min_bottles", 0)
        self.max_bottles = properties.get("max_bottles", 0)
        self.bonus_weekend = properties.get("bonus_weekend", 1)
        self.color = properties.get("color", (128, 128, 128))

        # Zustand
        self.available_bottles = []
        self.last_search_time = None

    def search_for_bottles(self, is_weekend=False):
        """
        Sucht nach Flaschen an dieser Location

        Args:
            is_weekend (bool): Ob gerade Wochenende ist (für Bonus)

        Returns:
            list: Liste gefundener Bottle-Objekte
        """
        if not self.search_enabled:
            return []

        # Berechne wie viele Flaschen gefunden werden
        base_count = random.randint(self.min_bottles, self.max_bottles)

        # Wochenend-Bonus anwenden
        if is_weekend and self.bonus_weekend > 1:
            base_count = int(base_count * self.bonus_weekend)

        # Zufälligkeit: Manchmal findet man weniger
        if random.random() < 0.3:  # 30% Chance für weniger Flaschen
            base_count = max(0, base_count - random.randint(1, 2))

        # Selten findet man mehr (Glückstreffer)
        if random.random() < 0.1:  # 10% Chance für Bonus
            base_count += random.randint(1, 3)

        # Generiere die Flaschen
        found_bottles = Bottle.generate_multiple_bottles(base_count)

        return found_bottles

    def get_info(self):
        """
        Gibt Informationen über die Location zurück

        Returns:
            dict: Dictionary mit Location-Informationen
        """
        return {
            "name": self.name,
            "description": self.description,
            "search_enabled": self.search_enabled,
            "can_sleep": self.can_sleep,
            "can_return_bottles": self.can_return_bottles,
            "travel_cost": self.travel_cost,
            "bottle_spawn_rate": self.bottle_spawn_rate
        }

    def __str__(self):
        return self.name

    def __repr__(self):
        return f"Location({self.name})"


class LocationManager:
    """
    Verwaltet alle Locations im Spiel
    """

    def __init__(self):
        """
        Initialisiert den LocationManager und erstellt alle Locations
        """
        self.locations = {}

        # Erstelle alle Locations aus der Config
        for name, properties in LOCATIONS.items():
            self.locations[name] = Location(name, properties)

    def get_location(self, name):
        """
        Gibt eine Location zurück

        Args:
            name (str): Name der Location

        Returns:
            Location: Die Location oder None
        """
        return self.locations.get(name)

    def get_all_locations(self):
        """
        Gibt alle Locations zurück

        Returns:
            dict: Dictionary mit allen Locations
        """
        return self.locations

    def get_location_names(self):
        """
        Gibt alle Location-Namen zurück

        Returns:
            list: Liste aller Location-Namen
        """
        return list(self.locations.keys())

    def get_searchable_locations(self):
        """
        Gibt alle Locations zurück, an denen man suchen kann

        Returns:
            list: Liste von Location-Namen
        """
        return [name for name, loc in self.locations.items() if loc.search_enabled]

    def can_travel_to(self, location_name, player):
        """
        Prüft ob der Spieler zu einer Location reisen kann

        Args:
            location_name (str): Name der Ziel-Location
            player (Player): Der Spieler

        Returns:
            tuple: (kann_reisen, grund)
        """
        location = self.get_location(location_name)

        if not location:
            return False, "Location existiert nicht"

        if player.current_location == location_name:
            return False, "Du bist bereits hier"

        if not player.has_money(location.travel_cost):
            return False, f"Nicht genug Geld (benötigt: {location.travel_cost}€)"

        return True, "OK"

    def travel_to(self, location_name, player):
        """
        Lässt den Spieler zu einer Location reisen

        Args:
            location_name (str): Name der Ziel-Location
            player (Player): Der Spieler

        Returns:
            tuple: (erfolg, nachricht)
        """
        can_travel, reason = self.can_travel_to(location_name, player)

        if not can_travel:
            return False, reason

        location = self.get_location(location_name)

        # Geld abziehen
        if location.travel_cost > 0:
            player.spend_money(location.travel_cost)

        # Location ändern
        old_location = player.current_location
        player.change_location(location_name)

        message = f"Gereist von {old_location} nach {location_name}"
        if location.travel_cost > 0:
            message += f" (Kosten: {location.travel_cost}€)"

        return True, message

    def search_current_location(self, player, is_weekend=False):
        """
        Sucht an der aktuellen Location des Spielers nach Flaschen

        Args:
            player (Player): Der Spieler
            is_weekend (bool): Ob Wochenende ist

        Returns:
            tuple: (erfolg, gefundene_flaschen, nachricht)
        """
        location = self.get_location(player.current_location)

        if not location:
            return False, [], "Location nicht gefunden"

        if not location.search_enabled:
            return False, [], "Hier kann man nicht nach Flaschen suchen"

        # Suche nach Flaschen
        found_bottles = location.search_for_bottles(is_weekend)

        return True, found_bottles, f"{len(found_bottles)} Flaschen gefunden!"

    def __str__(self):
        return f"LocationManager({len(self.locations)} locations)"

    def __repr__(self):
        return self.__str__()
