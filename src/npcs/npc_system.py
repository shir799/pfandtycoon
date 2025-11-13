"""
Pfandtycoon - NPC-System
Haupt-Verwaltungssystem für alle NPCs und ihre Interaktionen
"""

from typing import Dict, List, Optional, Tuple
import random
from .npc_types import (
    NPC, NPCType, NPCPersonality, NPCMood,
    create_predefined_npcs, create_random_citizen, create_shopkeeper
)
from .reputation import ReputationSystem, ReputationGroup
from .interactions import InteractionSystem, InteractionType, InteractionResult
from .quests import QuestSystem, Quest, QuestReward
from .encounters import EncounterSystem, EncounterEvent


class NPCSystem:
    """
    Haupt-System zur Verwaltung aller NPCs, Interaktionen, Quests und Begegnungen
    """

    def __init__(self):
        """Initialisiert das NPC-System"""
        # Sub-Systeme
        self.reputation_system = ReputationSystem()
        self.interaction_system = InteractionSystem(self.reputation_system)
        self.quest_system = QuestSystem()
        self.encounter_system = EncounterSystem()

        # NPC-Verwaltung
        self.npcs: Dict[str, NPC] = {}
        self.active_npcs: List[str] = []  # NPCs die gerade in der Welt sind
        self.met_npcs: List[str] = []  # NPCs die der Spieler bereits getroffen hat

        # Initialisiere vordefinierte NPCs
        self._initialize_npcs()

        # Statistiken
        self.total_npcs_met = 0
        self.favorite_npc: Optional[str] = None

    def _initialize_npcs(self):
        """Initialisiert alle vordefinierten NPCs"""
        predefined = create_predefined_npcs()
        for name, npc in predefined.items():
            self.npcs[name] = npc

    def get_npc(self, name: str) -> Optional[NPC]:
        """
        Gibt einen NPC zurück

        Args:
            name: Name des NPCs

        Returns:
            NPC oder None
        """
        return self.npcs.get(name)

    def add_npc(self, npc: NPC):
        """
        Fügt einen NPC zum System hinzu

        Args:
            npc: Der NPC
        """
        self.npcs[npc.name] = npc

    def meet_npc(self, npc_name: str) -> bool:
        """
        Markiert einen NPC als getroffen

        Args:
            npc_name: Name des NPCs

        Returns:
            True wenn NPC zum ersten Mal getroffen
        """
        if npc_name not in self.met_npcs:
            self.met_npcs.append(npc_name)
            self.total_npcs_met += 1
            return True
        return False

    def get_npcs_at_location(
        self,
        location: str,
        time_of_day: str = "day",
        max_npcs: int = 3
    ) -> List[NPC]:
        """
        Gibt NPCs zurück die an einem Ort sind

        Args:
            location: Der Ort
            time_of_day: Tageszeit
            max_npcs: Maximale Anzahl

        Returns:
            Liste von NPCs
        """
        available_npcs = [npc for npc in self.npcs.values() if npc.is_available]
        return self.encounter_system.get_multiple_npcs_at_location(
            location, available_npcs, time_of_day, max_npcs
        )

    def check_for_encounter(
        self,
        location: str,
        time_of_day: str = "day"
    ) -> Optional[EncounterEvent]:
        """
        Prüft ob eine zufällige Begegnung stattfindet

        Args:
            location: Aktueller Ort
            time_of_day: Tageszeit

        Returns:
            EncounterEvent oder None
        """
        return self.encounter_system.check_for_encounter(location, time_of_day)

    def interact_with_npc(
        self,
        npc_name: str,
        interaction_type: InteractionType,
        player_money: float,
        player_items: List[str],
        additional_data: Optional[Dict] = None
    ) -> Optional[InteractionResult]:
        """
        Führt eine Interaktion mit einem NPC durch

        Args:
            npc_name: Name des NPCs
            interaction_type: Art der Interaktion
            player_money: Geld des Spielers
            player_items: Items des Spielers
            additional_data: Zusätzliche Daten

        Returns:
            InteractionResult oder None
        """
        npc = self.get_npc(npc_name)
        if not npc:
            return None

        # Markiere als getroffen
        self.meet_npc(npc_name)

        # Führe Interaktion durch
        result = self.interaction_system.interact(
            npc, interaction_type, player_money, player_items, additional_data
        )

        # Aktualisiere Gruppen-Reputation basierend auf NPC-Reputation
        if result.reputation_change != 0:
            group = npc.get_reputation_group()
            group_change = result.reputation_change // 2  # Halber Wert für Gruppe
            if group_change != 0:
                self.reputation_system.change_group_reputation(
                    group, group_change, f"Interaktion mit {npc_name}"
                )

        return result

    def get_available_interactions(
        self,
        npc_name: str,
        player_money: float,
        player_items: List[str]
    ) -> List:
        """
        Gibt verfügbare Interaktionen für einen NPC zurück

        Args:
            npc_name: Name des NPCs
            player_money: Geld des Spielers
            player_items: Items des Spielers

        Returns:
            Liste von Dialog-Optionen
        """
        npc = self.get_npc(npc_name)
        if not npc:
            return []

        return self.interaction_system.get_available_interactions(
            npc, player_money, player_items
        )

    def get_available_quests_from_npc(self, npc_name: str) -> List[Quest]:
        """
        Gibt verfügbare Quests von einem NPC zurück

        Args:
            npc_name: Name des NPCs

        Returns:
            Liste von Quests
        """
        return self.quest_system.get_available_quests_for_npc(npc_name)

    def start_quest(self, quest_id: str, current_time: int = 0) -> bool:
        """
        Startet eine Quest

        Args:
            quest_id: ID der Quest
            current_time: Aktuelle Spielzeit

        Returns:
            True wenn erfolgreich
        """
        return self.quest_system.start_quest(quest_id, current_time)

    def update_quest_progress(self, quest_id: str, key: str, value):
        """
        Aktualisiert Quest-Fortschritt

        Args:
            quest_id: ID der Quest
            key: Fortschritts-Schlüssel
            value: Neuer Wert
        """
        self.quest_system.update_quest_progress(quest_id, key, value)

    def complete_quest(self, quest_id: str, current_time: int = 0) -> Optional[QuestReward]:
        """
        Schließt eine Quest ab und gibt Belohnung zurück

        Args:
            quest_id: ID der Quest
            current_time: Aktuelle Spielzeit

        Returns:
            QuestReward wenn erfolgreich
        """
        reward = self.quest_system.complete_quest(quest_id, current_time)

        # Wende Reputation-Änderungen an
        if reward and reward.reputation_changes:
            for target, change in reward.reputation_changes.items():
                # Prüfe ob es ein NPC oder eine Gruppe ist
                if target in self.npcs:
                    self.reputation_system.change_npc_reputation(
                        target, change, f"Quest abgeschlossen: {quest_id}"
                    )
                else:
                    # Versuche als Gruppe zu behandeln
                    try:
                        group = ReputationGroup(target)
                        self.reputation_system.change_group_reputation(
                            group, change, f"Quest abgeschlossen: {quest_id}"
                        )
                    except ValueError:
                        pass

        return reward

    def get_active_quests(self) -> List[Quest]:
        """Gibt alle aktiven Quests zurück"""
        return self.quest_system.get_active_quests()

    def get_reputation_with_npc(self, npc_name: str) -> int:
        """
        Gibt die Reputation bei einem NPC zurück

        Args:
            npc_name: Name des NPCs

        Returns:
            Reputation-Wert
        """
        npc = self.get_npc(npc_name)
        if npc:
            return self.reputation_system.get_npc_reputation(
                npc_name, npc.get_reputation_group()
            )
        return 0

    def get_reputation_with_group(self, group: ReputationGroup) -> int:
        """
        Gibt die Reputation bei einer Gruppe zurück

        Args:
            group: Die Gruppe

        Returns:
            Reputation-Wert
        """
        return self.reputation_system.get_group_reputation(group)

    def get_all_reputations(self) -> Dict[str, dict]:
        """
        Gibt alle Reputationen zurück

        Returns:
            Dictionary mit allen Reputationen
        """
        return self.reputation_system.get_all_group_reputations()

    def update_time(self, hours_passed: int):
        """
        Aktualisiert das Zeitsystem für Quests

        Args:
            hours_passed: Vergangene Spielstunden
        """
        self.quest_system.update_time(hours_passed)

    def spawn_npc_at_location(self, location: str, time_of_day: str = "day") -> Optional[NPC]:
        """
        Spawnt einen zufälligen NPC an einem Ort

        Args:
            location: Der Ort
            time_of_day: Tageszeit

        Returns:
            Gespawnter NPC oder None
        """
        available_npcs = [npc for npc in self.npcs.values() if npc.is_available]
        npc = self.encounter_system.get_npc_at_location(
            location, available_npcs, time_of_day
        )

        if npc and npc.name not in self.active_npcs:
            self.active_npcs.append(npc.name)

        return npc

    def despawn_npc(self, npc_name: str):
        """
        Entfernt einen NPC aus der aktiven Liste

        Args:
            npc_name: Name des NPCs
        """
        if npc_name in self.active_npcs:
            self.active_npcs.remove(npc_name)

        npc = self.get_npc(npc_name)
        if npc:
            npc.current_location = None

    def get_npc_greeting(self, npc_name: str) -> str:
        """
        Gibt eine Begrüßung von einem NPC zurück

        Args:
            npc_name: Name des NPCs

        Returns:
            Begrüßungstext
        """
        npc = self.get_npc(npc_name)
        if not npc:
            return "Hallo."

        reputation = self.get_reputation_with_npc(npc_name)
        return npc.get_greeting(reputation)

    def get_npc_mood_description(self, npc_name: str) -> str:
        """
        Gibt eine Beschreibung der NPC-Stimmung zurück

        Args:
            npc_name: Name des NPCs

        Returns:
            Stimmungsbeschreibung
        """
        npc = self.get_npc(npc_name)
        if not npc:
            return "neutral"

        mood_descriptions = {
            NPCMood.HAPPY: f"{npc.name} wirkt glücklich und zufrieden.",
            NPCMood.NEUTRAL: f"{npc.name} wirkt neutral.",
            NPCMood.SAD: f"{npc.name} wirkt traurig und niedergeschlagen.",
            NPCMood.ANGRY: f"{npc.name} wirkt wütend und gereizt.",
            NPCMood.SCARED: f"{npc.name} wirkt ängstlich.",
            NPCMood.DRUNK: f"{npc.name} ist betrunken."
        }

        return mood_descriptions.get(npc.mood, f"{npc.name} ist da.")

    def get_favorite_npc(self) -> Optional[str]:
        """
        Gibt den NPC mit der höchsten Reputation zurück

        Returns:
            Name des Lieblings-NPCs
        """
        if not self.met_npcs:
            return None

        max_rep = -999
        favorite = None

        for npc_name in self.met_npcs:
            rep = self.get_reputation_with_npc(npc_name)
            if rep > max_rep:
                max_rep = rep
                favorite = npc_name

        self.favorite_npc = favorite
        return favorite

    def get_npc_statistics(self) -> Dict:
        """
        Gibt Statistiken zu NPCs zurück

        Returns:
            Dictionary mit Statistiken
        """
        return {
            "total_npcs": len(self.npcs),
            "npcs_met": len(self.met_npcs),
            "active_npcs": len(self.active_npcs),
            "favorite_npc": self.get_favorite_npc(),
            "total_interactions": self.interaction_system.total_interactions,
            "total_quests_completed": self.quest_system.total_quests_completed,
            "total_encounters": self.encounter_system.total_encounters
        }

    def get_reputation_summary(self) -> str:
        """
        Gibt eine Zusammenfassung der Reputation zurück

        Returns:
            Zusammenfassungstext
        """
        lines = ["=== REPUTATION ===\n"]

        # Gruppen-Reputation
        lines.append("Gruppen:")
        for group, data in self.get_all_reputations().items():
            lines.append(f"  {group}: {data['reputation']} ({data['description']})")

        # Top NPCs
        lines.append("\nWichtige NPCs:")
        for npc_name in self.met_npcs[:5]:
            rep = self.get_reputation_with_npc(npc_name)
            desc = self.reputation_system.get_reputation_description(rep)
            lines.append(f"  {npc_name}: {rep} ({desc})")

        return "\n".join(lines)

    def to_dict(self) -> dict:
        """Serialisiert das gesamte NPC-System für Speicherung"""
        return {
            "npcs": {name: npc.to_dict() for name, npc in self.npcs.items()},
            "active_npcs": self.active_npcs.copy(),
            "met_npcs": self.met_npcs.copy(),
            "total_npcs_met": self.total_npcs_met,
            "favorite_npc": self.favorite_npc,
            "reputation_system": self.reputation_system.to_dict(),
            "interaction_system": self.interaction_system.to_dict(),
            "quest_system": self.quest_system.to_dict(),
            "encounter_system": self.encounter_system.to_dict()
        }

    def from_dict(self, data: dict):
        """Lädt das gesamte NPC-System aus gespeicherten Daten"""
        # Lade NPCs
        if "npcs" in data:
            from .npc_types import NPC
            self.npcs = {
                name: NPC.from_dict(npc_data)
                for name, npc_data in data["npcs"].items()
            }

        # Lade Listen
        self.active_npcs = data.get("active_npcs", [])
        self.met_npcs = data.get("met_npcs", [])
        self.total_npcs_met = data.get("total_npcs_met", 0)
        self.favorite_npc = data.get("favorite_npc")

        # Lade Sub-Systeme
        if "reputation_system" in data:
            self.reputation_system.from_dict(data["reputation_system"])

        if "interaction_system" in data:
            self.interaction_system.from_dict(data["interaction_system"])

        if "quest_system" in data:
            self.quest_system.from_dict(data["quest_system"])

        if "encounter_system" in data:
            self.encounter_system.from_dict(data["encounter_system"])

    def get_system_info(self) -> str:
        """
        Gibt Systeminformationen als Text zurück

        Returns:
            Informationstext
        """
        stats = self.get_npc_statistics()

        info = f"""
╔══════════════════════════════════════════╗
║         NPC-SYSTEM INFORMATION           ║
╚══════════════════════════════════════════╝

Gesamt-NPCs: {stats['total_npcs']}
Getroffene NPCs: {stats['npcs_met']}
Aktive NPCs: {stats['active_npcs']}
Lieblings-NPC: {stats['favorite_npc'] or 'Keiner'}

Interaktionen: {stats['total_interactions']}
Quests abgeschlossen: {stats['total_quests_completed']}
Zufällige Begegnungen: {stats['total_encounters']}

{self.get_reputation_summary()}
        """

        return info.strip()


# Hilfs-Funktionen
def create_npc_system() -> NPCSystem:
    """
    Factory-Funktion zur Erstellung eines neuen NPC-Systems

    Returns:
        Initialisiertes NPCSystem
    """
    return NPCSystem()
