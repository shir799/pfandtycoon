"""
Pfandtycoon - Reputation-System
Verwaltet die Beziehungen des Spielers zu verschiedenen Gruppen und NPCs
"""

from enum import Enum
from typing import Dict, Optional


class ReputationLevel(Enum):
    """Verschiedene Reputations-Stufen"""
    HATED = -100
    HOSTILE = -50
    UNFRIENDLY = -25
    NEUTRAL = 0
    FRIENDLY = 25
    RESPECTED = 50
    HONORED = 75
    REVERED = 100


class ReputationGroup(Enum):
    """Verschiedene Gruppen mit denen man Reputation aufbauen kann"""
    HOMELESS = "homeless"  # Obdachlose
    POLICE = "police"  # Polizei
    CITIZENS = "citizens"  # Normale Bürger
    SHOPKEEPERS = "shopkeepers"  # Ladenbesitzer
    SOCIAL_WORKERS = "social_workers"  # Sozialarbeiter
    FAMILY = "family"  # Familie


class ReputationSystem:
    """
    Verwaltet die Reputation des Spielers mit verschiedenen Gruppen und einzelnen NPCs
    """

    def __init__(self):
        """Initialisiert das Reputation-System"""
        # Gruppen-Reputation (Basis-Werte für neue NPCs)
        self.group_reputation: Dict[ReputationGroup, int] = {
            ReputationGroup.HOMELESS: 0,
            ReputationGroup.POLICE: 0,
            ReputationGroup.CITIZENS: 0,
            ReputationGroup.SHOPKEEPERS: 0,
            ReputationGroup.SOCIAL_WORKERS: 25,  # Sozialarbeiter sind anfangs freundlich
            ReputationGroup.FAMILY: -50,  # Familie ist enttäuscht
        }

        # Individuelle NPC-Reputation (überschreibt Gruppen-Reputation)
        self.npc_reputation: Dict[str, int] = {}

        # Reputation-Änderungen History
        self.reputation_history: list = []

    def get_group_reputation(self, group: ReputationGroup) -> int:
        """
        Gibt die Reputation bei einer Gruppe zurück

        Args:
            group: Die Gruppe

        Returns:
            Reputation-Wert
        """
        return self.group_reputation.get(group, 0)

    def get_npc_reputation(self, npc_name: str, default_group: Optional[ReputationGroup] = None) -> int:
        """
        Gibt die Reputation bei einem bestimmten NPC zurück

        Args:
            npc_name: Name des NPCs
            default_group: Falls NPC unbekannt, nutze Gruppen-Reputation

        Returns:
            Reputation-Wert
        """
        if npc_name in self.npc_reputation:
            return self.npc_reputation[npc_name]

        if default_group:
            return self.get_group_reputation(default_group)

        return 0

    def change_group_reputation(self, group: ReputationGroup, change: int, reason: str = "") -> int:
        """
        Ändert die Reputation bei einer Gruppe

        Args:
            group: Die Gruppe
            change: Änderung (positiv oder negativ)
            reason: Grund für die Änderung

        Returns:
            Neue Reputation
        """
        old_rep = self.group_reputation[group]
        new_rep = max(-100, min(100, old_rep + change))
        self.group_reputation[group] = new_rep

        # In Historie aufnehmen
        self.reputation_history.append({
            "type": "group",
            "target": group.value,
            "change": change,
            "old": old_rep,
            "new": new_rep,
            "reason": reason
        })

        return new_rep

    def change_npc_reputation(self, npc_name: str, change: int, reason: str = "") -> int:
        """
        Ändert die Reputation bei einem bestimmten NPC

        Args:
            npc_name: Name des NPCs
            change: Änderung (positiv oder negativ)
            reason: Grund für die Änderung

        Returns:
            Neue Reputation
        """
        old_rep = self.npc_reputation.get(npc_name, 0)
        new_rep = max(-100, min(100, old_rep + change))
        self.npc_reputation[npc_name] = new_rep

        # In Historie aufnehmen
        self.reputation_history.append({
            "type": "npc",
            "target": npc_name,
            "change": change,
            "old": old_rep,
            "new": new_rep,
            "reason": reason
        })

        return new_rep

    def get_reputation_level(self, reputation: int) -> ReputationLevel:
        """
        Gibt das Reputations-Level für einen Wert zurück

        Args:
            reputation: Reputation-Wert

        Returns:
            ReputationLevel
        """
        if reputation >= 100:
            return ReputationLevel.REVERED
        elif reputation >= 75:
            return ReputationLevel.HONORED
        elif reputation >= 50:
            return ReputationLevel.RESPECTED
        elif reputation >= 25:
            return ReputationLevel.FRIENDLY
        elif reputation >= -25:
            return ReputationLevel.NEUTRAL
        elif reputation >= -50:
            return ReputationLevel.UNFRIENDLY
        elif reputation >= -100:
            return ReputationLevel.HOSTILE
        else:
            return ReputationLevel.HATED

    def get_reputation_description(self, reputation: int) -> str:
        """
        Gibt eine Beschreibung für einen Reputation-Wert

        Args:
            reputation: Reputation-Wert

        Returns:
            Beschreibungstext
        """
        level = self.get_reputation_level(reputation)

        descriptions = {
            ReputationLevel.REVERED: "Verehrt",
            ReputationLevel.HONORED: "Geehrt",
            ReputationLevel.RESPECTED: "Respektiert",
            ReputationLevel.FRIENDLY: "Freundlich",
            ReputationLevel.NEUTRAL: "Neutral",
            ReputationLevel.UNFRIENDLY: "Unfreundlich",
            ReputationLevel.HOSTILE: "Feindselig",
            ReputationLevel.HATED: "Verhasst"
        }

        return descriptions[level]

    def get_reputation_color(self, reputation: int) -> tuple:
        """
        Gibt eine Farbe für einen Reputation-Wert zurück

        Args:
            reputation: Reputation-Wert

        Returns:
            RGB-Tupel
        """
        level = self.get_reputation_level(reputation)

        colors = {
            ReputationLevel.REVERED: (255, 215, 0),  # Gold
            ReputationLevel.HONORED: (0, 255, 0),  # Grün
            ReputationLevel.RESPECTED: (144, 238, 144),  # Hellgrün
            ReputationLevel.FRIENDLY: (173, 216, 230),  # Hellblau
            ReputationLevel.NEUTRAL: (192, 192, 192),  # Grau
            ReputationLevel.UNFRIENDLY: (255, 165, 0),  # Orange
            ReputationLevel.HOSTILE: (255, 69, 0),  # Rot-Orange
            ReputationLevel.HATED: (139, 0, 0)  # Dunkelrot
        }

        return colors[level]

    def is_friendly(self, reputation: int) -> bool:
        """Prüft ob die Reputation freundlich oder besser ist"""
        return reputation >= 25

    def is_hostile(self, reputation: int) -> bool:
        """Prüft ob die Reputation feindselig oder schlechter ist"""
        return reputation <= -50

    def get_all_group_reputations(self) -> Dict[str, dict]:
        """
        Gibt alle Gruppen-Reputationen mit Details zurück

        Returns:
            Dictionary mit Gruppen-Informationen
        """
        result = {}
        for group, rep in self.group_reputation.items():
            result[group.value] = {
                "reputation": rep,
                "level": self.get_reputation_level(rep).name,
                "description": self.get_reputation_description(rep),
                "color": self.get_reputation_color(rep)
            }
        return result

    def get_recent_changes(self, limit: int = 10) -> list:
        """
        Gibt die letzten Reputation-Änderungen zurück

        Args:
            limit: Maximale Anzahl

        Returns:
            Liste der letzten Änderungen
        """
        return self.reputation_history[-limit:]

    def reset_npc_reputation(self, npc_name: str):
        """
        Setzt die Reputation eines NPCs zurück

        Args:
            npc_name: Name des NPCs
        """
        if npc_name in self.npc_reputation:
            del self.npc_reputation[npc_name]

    def to_dict(self) -> dict:
        """Serialisiert das Reputation-System für Speicherung"""
        return {
            "group_reputation": {k.value: v for k, v in self.group_reputation.items()},
            "npc_reputation": self.npc_reputation.copy(),
            "reputation_history": self.reputation_history.copy()
        }

    def from_dict(self, data: dict):
        """Lädt das Reputation-System aus gespeicherten Daten"""
        if "group_reputation" in data:
            self.group_reputation = {
                ReputationGroup(k): v for k, v in data["group_reputation"].items()
            }
        if "npc_reputation" in data:
            self.npc_reputation = data["npc_reputation"].copy()
        if "reputation_history" in data:
            self.reputation_history = data["reputation_history"].copy()
