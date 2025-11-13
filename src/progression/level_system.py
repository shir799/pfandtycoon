"""
Pfandtycoon - Level und XP System
Verwaltet Spieler-Level, Erfahrungspunkte und Level-Belohnungen
"""

import math


class LevelSystem:
    """
    Verwaltet das Level-System mit XP und Level-Ups
    """

    def __init__(self):
        """Initialisiert das Level-System"""
        self.level = 1
        self.xp = 0
        self.total_xp_earned = 0

        # XP-Quellen und ihre Werte
        self.xp_rewards = {
            "bottle_collected": 5,
            "bottle_returned": 10,
            "rare_bottle_found": 25,
            "epic_bottle_found": 50,
            "location_discovered": 100,
            "milestone_achieved": 200,
            "deal_successful": 30,
            "cannabis_sold": 50,
            "cannabis_grown": 100,
            "police_escaped": 150,
            "story_completed": 500,
            "quest_completed": 250,
        }

        # Level-Belohnungen (Geld, das beim Level-Up gegeben wird)
        self.level_rewards = {
            "money": 50,  # Basis-Belohnung in Euro
            "skill_points": 1,  # Skill-Punkte pro Level
            "perk_points": 0,  # Wird alle 5 Level vergeben
        }

    def get_xp_for_level(self, level):
        """
        Berechnet die XP, die für ein bestimmtes Level benötigt werden

        Args:
            level (int): Das Level

        Returns:
            int: Benötigte XP für dieses Level
        """
        # Exponentielles Wachstum: 100 * (level^1.5)
        return int(100 * math.pow(level, 1.5))

    def get_xp_to_next_level(self):
        """
        Gibt die XP zurück, die zum nächsten Level fehlen

        Returns:
            int: Fehlende XP
        """
        required_xp = self.get_xp_for_level(self.level + 1)
        return max(0, required_xp - self.xp)

    def get_xp_percentage(self):
        """
        Gibt den Fortschritt zum nächsten Level in Prozent zurück

        Returns:
            float: Prozentsatz (0-100)
        """
        current_level_xp = self.get_xp_for_level(self.level)
        next_level_xp = self.get_xp_for_level(self.level + 1)
        xp_needed = next_level_xp - current_level_xp
        xp_progress = self.xp - current_level_xp

        if xp_needed <= 0:
            return 100.0

        return min(100.0, max(0.0, (xp_progress / xp_needed) * 100))

    def add_xp(self, source, multiplier=1.0):
        """
        Fügt XP hinzu basierend auf einer Quelle

        Args:
            source (str): Die XP-Quelle (z.B. "bottle_collected")
            multiplier (float): XP-Multiplikator (z.B. von Skills)

        Returns:
            tuple: (xp_gained, leveled_up, new_level)
        """
        if source not in self.xp_rewards:
            return 0, False, self.level

        base_xp = self.xp_rewards[source]
        actual_xp = int(base_xp * multiplier)

        return self.add_xp_direct(actual_xp)

    def add_xp_direct(self, xp_amount):
        """
        Fügt direkt XP hinzu

        Args:
            xp_amount (int): XP-Menge

        Returns:
            tuple: (xp_gained, leveled_up, new_level)
        """
        if xp_amount <= 0:
            return 0, False, self.level

        self.xp += xp_amount
        self.total_xp_earned += xp_amount

        # Check for level up
        leveled_up = False
        old_level = self.level

        while self.xp >= self.get_xp_for_level(self.level + 1):
            self.level += 1
            leveled_up = True

        return xp_amount, leveled_up, self.level if leveled_up else old_level

    def get_level_up_rewards(self, level=None):
        """
        Gibt die Belohnungen für ein Level-Up zurück

        Args:
            level (int): Das Level (Standard: aktuelles Level)

        Returns:
            dict: Belohnungen
        """
        if level is None:
            level = self.level

        rewards = {
            "money": self.level_rewards["money"] + (level * 10),  # Steigt mit Level
            "skill_points": self.level_rewards["skill_points"],
            "perk_points": 1 if level % 5 == 0 else 0,  # Jedes 5. Level
        }

        return rewards

    def get_stats(self):
        """
        Gibt Level-Statistiken zurück

        Returns:
            dict: Statistiken
        """
        return {
            "level": self.level,
            "xp": self.xp,
            "total_xp_earned": self.total_xp_earned,
            "xp_to_next_level": self.get_xp_to_next_level(),
            "xp_percentage": self.get_xp_percentage(),
            "next_level_xp": self.get_xp_for_level(self.level + 1),
            "current_level_xp": self.get_xp_for_level(self.level),
        }

    def get_title(self):
        """
        Gibt einen Titel basierend auf dem Level zurück

        Returns:
            str: Titel
        """
        if self.level < 5:
            return "Pfand-Neuling"
        elif self.level < 10:
            return "Flaschen-Sammler"
        elif self.level < 20:
            return "Pfand-Profi"
        elif self.level < 30:
            return "Flaschen-Meister"
        elif self.level < 40:
            return "Pfand-Veteran"
        elif self.level < 50:
            return "Recycling-Legende"
        elif self.level < 75:
            return "Pfand-Tycoon"
        elif self.level < 100:
            return "Flaschen-Mogul"
        else:
            return "Pfand-Gott"

    def to_dict(self):
        """Serialisiert das Level-System für das Speichern"""
        return {
            "level": self.level,
            "xp": self.xp,
            "total_xp_earned": self.total_xp_earned,
        }

    def from_dict(self, data):
        """Lädt das Level-System aus gespeicherten Daten"""
        self.level = data.get("level", 1)
        self.xp = data.get("xp", 0)
        self.total_xp_earned = data.get("total_xp_earned", 0)
