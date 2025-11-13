"""
Pfandtycoon - Spieler-Klasse
Verwaltet den Spieler mit Geld, Energie und Inventar
"""

from items import Inventory
from config import STARTING_MONEY, MAX_ENERGY, MAX_INVENTORY_SIZE, ENERGY_REGEN_PER_HOUR


class Player:
    """
    Repräsentiert den Spieler mit allen seinen Eigenschaften
    """

    def __init__(self):
        """
        Initialisiert einen neuen Spieler
        """
        self.money = STARTING_MONEY
        self.energy = MAX_ENERGY
        self.max_energy = MAX_ENERGY
        self.inventory = Inventory(MAX_INVENTORY_SIZE)
        self.current_location = "Zuhause"

        # Statistiken
        self.total_bottles_collected = 0
        self.total_money_earned = 0.0
        self.days_played = 0
        self.total_searches = 0

    def add_money(self, amount):
        """
        Fügt Geld zum Spieler-Konto hinzu

        Args:
            amount (float): Betrag in Euro
        """
        if amount > 0:
            self.money += amount
            self.total_money_earned += amount

    def spend_money(self, amount):
        """
        Gibt Geld aus (z.B. für Reisekosten)

        Args:
            amount (float): Betrag in Euro

        Returns:
            bool: True wenn erfolgreich, False wenn nicht genug Geld
        """
        if amount <= 0:
            return True

        if self.money >= amount:
            self.money -= amount
            return True
        return False

    def has_money(self, amount):
        """
        Prüft ob der Spieler genug Geld hat

        Args:
            amount (float): Zu prüfender Betrag

        Returns:
            bool: True wenn genug Geld vorhanden
        """
        return self.money >= amount

    def use_energy(self, amount):
        """
        Verbraucht Energie

        Args:
            amount (int): Zu verbrauchende Energie

        Returns:
            bool: True wenn erfolgreich, False wenn nicht genug Energie
        """
        if self.energy >= amount:
            self.energy -= amount
            return True
        return False

    def has_energy(self, amount):
        """
        Prüft ob der Spieler genug Energie hat

        Args:
            amount (int): Zu prüfende Energie

        Returns:
            bool: True wenn genug Energie vorhanden
        """
        return self.energy >= amount

    def restore_energy(self, amount):
        """
        Regeneriert Energie

        Args:
            amount (int): Zu regenerierende Energie
        """
        self.energy = min(self.max_energy, self.energy + amount)

    def sleep(self):
        """
        Lässt den Spieler schlafen und regeneriert die Energie vollständig

        Returns:
            bool: True wenn erfolgreich
        """
        self.energy = self.max_energy
        return True

    def collect_bottles(self, bottles):
        """
        Sammelt Flaschen und fügt sie zum Inventar hinzu

        Args:
            bottles (list): Liste von Bottle-Objekten

        Returns:
            tuple: (anzahl_gesammelt, anzahl_nicht_gesammelt)
        """
        added, not_added = self.inventory.add_bottles(bottles)

        if added > 0:
            self.total_bottles_collected += added
            self.total_searches += 1

        return added, not_added

    def return_bottles(self):
        """
        Gibt alle Flaschen ab und erhält das Pfandgeld

        Returns:
            tuple: (anzahl_flaschen, erhaltenes_geld)
        """
        bottle_count = self.inventory.get_count()
        money_earned = self.inventory.get_total_value()

        # Leere das Inventar und füge Geld hinzu
        self.inventory.clear()
        self.add_money(money_earned)

        return bottle_count, money_earned

    def change_location(self, new_location):
        """
        Ändert den aktuellen Standort des Spielers

        Args:
            new_location (str): Name der neuen Location
        """
        self.current_location = new_location

    def increment_day(self):
        """
        Erhöht den Tageszähler
        """
        self.days_played += 1

    def get_stats(self):
        """
        Gibt die Spieler-Statistiken zurück

        Returns:
            dict: Dictionary mit allen Statistiken
        """
        return {
            "money": self.money,
            "energy": self.energy,
            "max_energy": self.max_energy,
            "bottles_in_inventory": self.inventory.get_count(),
            "inventory_value": self.inventory.get_total_value(),
            "inventory_capacity": self.inventory.max_size,
            "current_location": self.current_location,
            "total_bottles_collected": self.total_bottles_collected,
            "total_money_earned": self.total_money_earned,
            "days_played": self.days_played,
            "total_searches": self.total_searches
        }

    def get_energy_percentage(self):
        """
        Gibt den Energie-Prozentsatz zurück

        Returns:
            float: Energie in Prozent (0-100)
        """
        return (self.energy / self.max_energy) * 100

    def __str__(self):
        return f"Player(Geld: {self.money:.2f}€, Energie: {self.energy}/{self.max_energy}, Flaschen: {self.inventory.get_count()})"

    def __repr__(self):
        return self.__str__()
