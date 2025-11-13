"""
Pfandtycoon - Quest-System
Verwaltet Quests und Aufgaben von NPCs
"""

from enum import Enum
from typing import Dict, List, Optional, Callable
import random


class QuestType(Enum):
    """Verschiedene Quest-Typen"""
    COLLECT = "collect"  # Sammle X Items
    DELIVER = "deliver"  # Bringe Item zu NPC
    MEET = "meet"  # Treffe NPC an Ort
    EARN = "earn"  # Verdiene X Geld
    EXPLORE = "explore"  # Besuche Ort
    HELP = "help"  # Hilf NPC
    TRADE = "trade"  # Handle mit NPC


class QuestStatus(Enum):
    """Quest-Status"""
    AVAILABLE = "available"  # Verfügbar
    ACTIVE = "active"  # Aktiv
    COMPLETED = "completed"  # Abgeschlossen
    FAILED = "failed"  # Fehlgeschlagen
    EXPIRED = "expired"  # Abgelaufen


class QuestReward:
    """Belohnung für eine Quest"""

    def __init__(
        self,
        money: float = 0,
        items: Optional[List[str]] = None,
        reputation_changes: Optional[Dict[str, int]] = None,
        experience: int = 0
    ):
        self.money = money
        self.items = items or []
        self.reputation_changes = reputation_changes or {}
        self.experience = experience

    def to_dict(self) -> dict:
        return {
            "money": self.money,
            "items": self.items.copy(),
            "reputation_changes": self.reputation_changes.copy(),
            "experience": self.experience
        }

    @classmethod
    def from_dict(cls, data: dict) -> 'QuestReward':
        return cls(
            money=data.get("money", 0),
            items=data.get("items", []),
            reputation_changes=data.get("reputation_changes", {}),
            experience=data.get("experience", 0)
        )


class Quest:
    """
    Repräsentiert eine Quest/Aufgabe
    """

    def __init__(
        self,
        quest_id: str,
        title: str,
        description: str,
        quest_type: QuestType,
        giver_npc: str,
        reward: QuestReward,
        requirements: Optional[Dict] = None,
        time_limit: Optional[int] = None
    ):
        """
        Initialisiert eine Quest

        Args:
            quest_id: Eindeutige ID
            title: Titel
            description: Beschreibung
            quest_type: Typ der Quest
            giver_npc: NPC der die Quest gibt
            reward: Belohnung
            requirements: Anforderungen zum Abschluss
            time_limit: Zeitlimit in Spielstunden
        """
        self.quest_id = quest_id
        self.title = title
        self.description = description
        self.quest_type = quest_type
        self.giver_npc = giver_npc
        self.reward = reward
        self.requirements = requirements or {}
        self.time_limit = time_limit

        # Status
        self.status = QuestStatus.AVAILABLE
        self.progress: Dict = {}
        self.time_remaining = time_limit
        self.started_at: Optional[int] = None
        self.completed_at: Optional[int] = None

    def start(self, current_time: int):
        """Startet die Quest"""
        self.status = QuestStatus.ACTIVE
        self.started_at = current_time
        self.time_remaining = self.time_limit

    def update_progress(self, key: str, value):
        """Aktualisiert Quest-Fortschritt"""
        self.progress[key] = value

    def check_completion(self) -> bool:
        """
        Prüft ob die Quest abgeschlossen ist

        Returns:
            True wenn abgeschlossen
        """
        if self.status != QuestStatus.ACTIVE:
            return False

        # Prüfe alle Anforderungen
        for req_key, req_value in self.requirements.items():
            if req_key not in self.progress:
                return False
            if self.progress[req_key] < req_value:
                return False

        return True

    def complete(self, current_time: int):
        """Schließt die Quest ab"""
        self.status = QuestStatus.COMPLETED
        self.completed_at = current_time

    def fail(self):
        """Lässt die Quest fehlschlagen"""
        self.status = QuestStatus.FAILED

    def update_time(self, hours_passed: int):
        """
        Aktualisiert das Zeitlimit

        Args:
            hours_passed: Vergangene Spielstunden
        """
        if self.time_limit and self.status == QuestStatus.ACTIVE:
            self.time_remaining -= hours_passed
            if self.time_remaining <= 0:
                self.status = QuestStatus.EXPIRED

    def get_progress_text(self) -> str:
        """Gibt den Fortschritt als Text zurück"""
        if self.quest_type == QuestType.COLLECT:
            current = self.progress.get("collected", 0)
            required = self.requirements.get("collect_amount", 0)
            return f"{current}/{required}"
        elif self.quest_type == QuestType.EARN:
            current = self.progress.get("earned", 0)
            required = self.requirements.get("money_amount", 0)
            return f"{current:.2f}€/{required:.2f}€"
        else:
            return f"{len(self.progress)}/{len(self.requirements)}"

    def to_dict(self) -> dict:
        """Serialisiert die Quest für Speicherung"""
        return {
            "quest_id": self.quest_id,
            "title": self.title,
            "description": self.description,
            "quest_type": self.quest_type.value,
            "giver_npc": self.giver_npc,
            "reward": self.reward.to_dict(),
            "requirements": self.requirements.copy(),
            "time_limit": self.time_limit,
            "status": self.status.value,
            "progress": self.progress.copy(),
            "time_remaining": self.time_remaining,
            "started_at": self.started_at,
            "completed_at": self.completed_at
        }

    @classmethod
    def from_dict(cls, data: dict) -> 'Quest':
        """Lädt eine Quest aus gespeicherten Daten"""
        quest = cls(
            quest_id=data["quest_id"],
            title=data["title"],
            description=data["description"],
            quest_type=QuestType(data["quest_type"]),
            giver_npc=data["giver_npc"],
            reward=QuestReward.from_dict(data["reward"]),
            requirements=data.get("requirements", {}),
            time_limit=data.get("time_limit")
        )

        quest.status = QuestStatus(data.get("status", "available"))
        quest.progress = data.get("progress", {})
        quest.time_remaining = data.get("time_remaining")
        quest.started_at = data.get("started_at")
        quest.completed_at = data.get("completed_at")

        return quest


class QuestSystem:
    """
    Verwaltet alle Quests im Spiel
    """

    def __init__(self):
        """Initialisiert das Quest-System"""
        self.all_quests: Dict[str, Quest] = {}
        self.active_quests: List[str] = []
        self.completed_quests: List[str] = []
        self.available_quests: List[str] = []

        # Quest-Templates für prozedurale Generierung
        self.quest_templates: List[Dict] = []

        # Statistiken
        self.total_quests_completed = 0
        self.total_rewards_earned = 0.0

        # Initialisiere vordefinierte Quests
        self._create_predefined_quests()

    def _create_predefined_quests(self):
        """Erstellt vordefinierte Quests"""

        # Thomas' Erste Quest
        quest1 = Quest(
            quest_id="thomas_introduction",
            title="Die ersten Schritte",
            description="Thomas möchte dir zeigen wie man richtig Flaschen sammelt. Sammle 20 Flaschen.",
            quest_type=QuestType.COLLECT,
            giver_npc="Thomas",
            reward=QuestReward(
                money=5.0,
                reputation_changes={"Thomas": 10, "homeless": 5}
            ),
            requirements={"collect_amount": 20}
        )
        self.add_quest(quest1)

        # Sophie's Quest
        quest2 = Quest(
            quest_id="sophie_ice_cream",
            title="Eis für Sophie",
            description="Sophie würde sich so gerne ein Eis leisten. Verdiene 10€ und gib sie ihr.",
            quest_type=QuestType.EARN,
            giver_npc="Sophie",
            reward=QuestReward(
                reputation_changes={"Sophie": 25, "family": 15},
                experience=20
            ),
            requirements={"money_amount": 10.0},
            time_limit=48  # 2 Spieltage
        )
        self.add_quest(quest2)

        # Maria's Hilfe-Quest
        quest3 = Quest(
            quest_id="maria_help_others",
            title="Hilf einem Obdachlosen",
            description="Maria bittet dich, einem anderen Obdachlosen zu helfen. Finde jemanden und hilf ihm.",
            quest_type=QuestType.HELP,
            giver_npc="Maria",
            reward=QuestReward(
                money=15.0,
                reputation_changes={"Maria": 15, "social_workers": 10}
            ),
            requirements={"helped_npc": 1}
        )
        self.add_quest(quest3)

        # Klaus' Herausforderung
        quest4 = Quest(
            quest_id="klaus_challenge",
            title="Klaus' Herausforderung",
            description="Klaus fordert dich heraus: Sammle mehr Flaschen als er an einem Tag (mindestens 30).",
            quest_type=QuestType.COLLECT,
            giver_npc="Klaus",
            reward=QuestReward(
                money=20.0,
                reputation_changes={"Klaus": 20}
            ),
            requirements={"collect_amount": 30},
            time_limit=24  # 1 Spieltag
        )
        self.add_quest(quest4)

        # Erkunde die Stadt
        quest5 = Quest(
            quest_id="explore_city",
            title="Erkunde die Stadt",
            description="Besuche alle wichtigen Orte in der Stadt.",
            quest_type=QuestType.EXPLORE,
            giver_npc="Thomas",
            reward=QuestReward(
                money=10.0,
                reputation_changes={"Thomas": 10}
            ),
            requirements={
                "visited_park": True,
                "visited_downtown": True,
                "visited_station": True,
                "visited_beach": True
            }
        )
        self.add_quest(quest5)

    def add_quest(self, quest: Quest):
        """
        Fügt eine Quest zum System hinzu

        Args:
            quest: Die Quest
        """
        self.all_quests[quest.quest_id] = quest
        if quest.status == QuestStatus.AVAILABLE:
            self.available_quests.append(quest.quest_id)

    def get_quest(self, quest_id: str) -> Optional[Quest]:
        """
        Gibt eine Quest zurück

        Args:
            quest_id: ID der Quest

        Returns:
            Quest oder None
        """
        return self.all_quests.get(quest_id)

    def start_quest(self, quest_id: str, current_time: int = 0) -> bool:
        """
        Startet eine Quest

        Args:
            quest_id: ID der Quest
            current_time: Aktuelle Spielzeit

        Returns:
            True wenn erfolgreich
        """
        quest = self.get_quest(quest_id)
        if not quest or quest.status != QuestStatus.AVAILABLE:
            return False

        quest.start(current_time)
        self.active_quests.append(quest_id)
        if quest_id in self.available_quests:
            self.available_quests.remove(quest_id)

        return True

    def update_quest_progress(self, quest_id: str, key: str, value):
        """
        Aktualisiert Quest-Fortschritt

        Args:
            quest_id: ID der Quest
            key: Fortschritts-Schlüssel
            value: Neuer Wert
        """
        quest = self.get_quest(quest_id)
        if quest and quest.status == QuestStatus.ACTIVE:
            quest.update_progress(key, value)

            # Prüfe Abschluss
            if quest.check_completion():
                self.complete_quest(quest_id)

    def complete_quest(self, quest_id: str, current_time: int = 0) -> Optional[QuestReward]:
        """
        Schließt eine Quest ab

        Args:
            quest_id: ID der Quest
            current_time: Aktuelle Spielzeit

        Returns:
            QuestReward wenn erfolgreich
        """
        quest = self.get_quest(quest_id)
        if not quest or quest.status != QuestStatus.ACTIVE:
            return None

        quest.complete(current_time)
        if quest_id in self.active_quests:
            self.active_quests.remove(quest_id)
        self.completed_quests.append(quest_id)

        # Statistiken
        self.total_quests_completed += 1
        self.total_rewards_earned += quest.reward.money

        return quest.reward

    def fail_quest(self, quest_id: str):
        """
        Lässt eine Quest fehlschlagen

        Args:
            quest_id: ID der Quest
        """
        quest = self.get_quest(quest_id)
        if quest:
            quest.fail()
            if quest_id in self.active_quests:
                self.active_quests.remove(quest_id)

    def get_available_quests_for_npc(self, npc_name: str) -> List[Quest]:
        """
        Gibt verfügbare Quests eines NPCs zurück

        Args:
            npc_name: Name des NPCs

        Returns:
            Liste von Quests
        """
        return [
            self.all_quests[qid]
            for qid in self.available_quests
            if self.all_quests[qid].giver_npc == npc_name
        ]

    def get_active_quests(self) -> List[Quest]:
        """Gibt alle aktiven Quests zurück"""
        return [self.all_quests[qid] for qid in self.active_quests]

    def get_completed_quests(self) -> List[Quest]:
        """Gibt alle abgeschlossenen Quests zurück"""
        return [self.all_quests[qid] for qid in self.completed_quests]

    def update_time(self, hours_passed: int):
        """
        Aktualisiert Zeitlimits aller aktiven Quests

        Args:
            hours_passed: Vergangene Spielstunden
        """
        for quest_id in self.active_quests[:]:  # Kopie der Liste
            quest = self.get_quest(quest_id)
            if quest:
                quest.update_time(hours_passed)
                if quest.status == QuestStatus.EXPIRED:
                    self.active_quests.remove(quest_id)

    def generate_random_quest(self, npc_name: str) -> Quest:
        """
        Generiert eine zufällige Quest

        Args:
            npc_name: Name des Quest-Gebers

        Returns:
            Generierte Quest
        """
        quest_types = [QuestType.COLLECT, QuestType.EARN, QuestType.EXPLORE]
        quest_type = random.choice(quest_types)

        quest_id = f"random_{npc_name}_{random.randint(1000, 9999)}"

        if quest_type == QuestType.COLLECT:
            amount = random.randint(10, 50)
            return Quest(
                quest_id=quest_id,
                title=f"Sammle {amount} Flaschen",
                description=f"{npc_name} bittet dich, {amount} Flaschen zu sammeln.",
                quest_type=quest_type,
                giver_npc=npc_name,
                reward=QuestReward(
                    money=amount * 0.5,
                    reputation_changes={npc_name: 10}
                ),
                requirements={"collect_amount": amount},
                time_limit=random.randint(24, 72)
            )
        elif quest_type == QuestType.EARN:
            amount = random.randint(20, 100)
            return Quest(
                quest_id=quest_id,
                title=f"Verdiene {amount}€",
                description=f"{npc_name} möchte dass du {amount}€ verdienst.",
                quest_type=quest_type,
                giver_npc=npc_name,
                reward=QuestReward(
                    money=amount * 0.2,
                    reputation_changes={npc_name: 15}
                ),
                requirements={"money_amount": amount},
                time_limit=random.randint(48, 96)
            )
        else:
            return Quest(
                quest_id=quest_id,
                title="Erkunde die Gegend",
                description=f"{npc_name} bittet dich, verschiedene Orte zu besuchen.",
                quest_type=quest_type,
                giver_npc=npc_name,
                reward=QuestReward(
                    money=15.0,
                    reputation_changes={npc_name: 10}
                ),
                requirements={"locations_visited": 3},
                time_limit=48
            )

    def to_dict(self) -> dict:
        """Serialisiert das Quest-System für Speicherung"""
        return {
            "all_quests": {qid: q.to_dict() for qid, q in self.all_quests.items()},
            "active_quests": self.active_quests.copy(),
            "completed_quests": self.completed_quests.copy(),
            "available_quests": self.available_quests.copy(),
            "total_quests_completed": self.total_quests_completed,
            "total_rewards_earned": self.total_rewards_earned
        }

    def from_dict(self, data: dict):
        """Lädt das Quest-System aus gespeicherten Daten"""
        if "all_quests" in data:
            self.all_quests = {
                qid: Quest.from_dict(qdata)
                for qid, qdata in data["all_quests"].items()
            }
        if "active_quests" in data:
            self.active_quests = data["active_quests"].copy()
        if "completed_quests" in data:
            self.completed_quests = data["completed_quests"].copy()
        if "available_quests" in data:
            self.available_quests = data["available_quests"].copy()
        if "total_quests_completed" in data:
            self.total_quests_completed = data["total_quests_completed"]
        if "total_rewards_earned" in data:
            self.total_rewards_earned = data["total_rewards_earned"]
