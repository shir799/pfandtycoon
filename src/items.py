"""
Pfandtycoon - Items und Flaschen
Enthält die Klassen für verschiedene Flaschentypen und Items
"""

import random
from config import BOTTLE_TYPES


class Bottle:
    """
    Repräsentiert eine Pfandflasche mit Typ, Wert und Eigenschaften
    """

    def __init__(self, bottle_type):
        """
        Initialisiert eine neue Flasche

        Args:
            bottle_type (str): Der Typ der Flasche (muss in BOTTLE_TYPES existieren)
        """
        if bottle_type not in BOTTLE_TYPES:
            raise ValueError(f"Unbekannter Flaschentyp: {bottle_type}")

        self.type = bottle_type
        self.value = BOTTLE_TYPES[bottle_type]["value"]
        self.weight = BOTTLE_TYPES[bottle_type]["weight"]
        self.color = BOTTLE_TYPES[bottle_type]["color"]
        self.rarity = BOTTLE_TYPES[bottle_type]["rarity"]

    def __str__(self):
        return self.type

    def __repr__(self):
        return f"Bottle({self.type}, {self.value}€)"

    @staticmethod
    def generate_random_bottle():
        """
        Generiert eine zufällige Flasche basierend auf Rarity-Werten

        Returns:
            Bottle: Eine zufällig generierte Flasche
        """
        # Erstelle eine gewichtete Liste basierend auf Rarity
        bottles = []
        weights = []

        for bottle_type, properties in BOTTLE_TYPES.items():
            bottles.append(bottle_type)
            weights.append(properties["rarity"])

        # Wähle eine zufällige Flasche basierend auf den Gewichten
        chosen_type = random.choices(bottles, weights=weights, k=1)[0]
        return Bottle(chosen_type)

    @staticmethod
    def generate_multiple_bottles(count):
        """
        Generiert mehrere zufällige Flaschen

        Args:
            count (int): Anzahl der zu generierenden Flaschen

        Returns:
            list: Liste von Bottle-Objekten
        """
        return [Bottle.generate_random_bottle() for _ in range(count)]


class Inventory:
    """
    Verwaltet das Inventar des Spielers
    """

    def __init__(self, max_size):
        """
        Initialisiert ein neues Inventar

        Args:
            max_size (int): Maximale Anzahl an Items im Inventar
        """
        self.max_size = max_size
        self.bottles = []

    def add_bottle(self, bottle):
        """
        Fügt eine Flasche zum Inventar hinzu

        Args:
            bottle (Bottle): Die hinzuzufügende Flasche

        Returns:
            bool: True wenn erfolgreich, False wenn Inventar voll
        """
        if len(self.bottles) >= self.max_size:
            return False

        self.bottles.append(bottle)
        return True

    def add_bottles(self, bottles):
        """
        Fügt mehrere Flaschen zum Inventar hinzu

        Args:
            bottles (list): Liste von Bottle-Objekten

        Returns:
            tuple: (anzahl_hinzugefügt, anzahl_nicht_hinzugefügt)
        """
        added = 0
        not_added = 0

        for bottle in bottles:
            if self.add_bottle(bottle):
                added += 1
            else:
                not_added += 1

        return added, not_added

    def remove_bottle(self, index):
        """
        Entfernt eine Flasche aus dem Inventar

        Args:
            index (int): Index der zu entfernenden Flasche

        Returns:
            Bottle: Die entfernte Flasche oder None
        """
        if 0 <= index < len(self.bottles):
            return self.bottles.pop(index)
        return None

    def clear(self):
        """
        Leert das gesamte Inventar und gibt den Gesamtwert zurück

        Returns:
            float: Gesamtwert aller Flaschen im Inventar
        """
        total_value = self.get_total_value()
        self.bottles.clear()
        return total_value

    def get_total_value(self):
        """
        Berechnet den Gesamtwert aller Flaschen im Inventar

        Returns:
            float: Gesamtwert in Euro
        """
        return sum(bottle.value for bottle in self.bottles)

    def get_count(self):
        """
        Gibt die Anzahl der Flaschen im Inventar zurück

        Returns:
            int: Anzahl der Flaschen
        """
        return len(self.bottles)

    def get_free_space(self):
        """
        Gibt die verbleibende Kapazität des Inventars zurück

        Returns:
            int: Anzahl freier Slots
        """
        return self.max_size - len(self.bottles)

    def is_full(self):
        """
        Prüft ob das Inventar voll ist

        Returns:
            bool: True wenn voll, sonst False
        """
        return len(self.bottles) >= self.max_size

    def is_empty(self):
        """
        Prüft ob das Inventar leer ist

        Returns:
            bool: True wenn leer, sonst False
        """
        return len(self.bottles) == 0

    def get_bottle_summary(self):
        """
        Erstellt eine Zusammenfassung der Flaschen nach Typ

        Returns:
            dict: Dictionary mit Flaschentyp als Key und Anzahl als Value
        """
        summary = {}
        for bottle in self.bottles:
            bottle_type = bottle.type
            if bottle_type in summary:
                summary[bottle_type] += 1
            else:
                summary[bottle_type] = 1
        return summary
