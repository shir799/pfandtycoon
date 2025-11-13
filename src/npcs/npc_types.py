"""
Pfandtycoon - NPC-Typen
Definiert verschiedene NPC-Klassen mit ihren Eigenschaften und Verhaltensweisen
"""

import random
from enum import Enum
from typing import List, Optional, Dict
from .reputation import ReputationGroup


class NPCType(Enum):
    """Verschiedene NPC-Typen"""
    HOMELESS = "homeless"
    POLICE = "police"
    CITIZEN = "citizen"
    SHOPKEEPER = "shopkeeper"
    SOCIAL_WORKER = "social_worker"
    FAMILY = "family"
    RIVAL = "rival"


class NPCMood(Enum):
    """Aktuelle Stimmung eines NPCs"""
    HAPPY = "happy"
    NEUTRAL = "neutral"
    SAD = "sad"
    ANGRY = "angry"
    SCARED = "scared"
    DRUNK = "drunk"


class NPCPersonality(Enum):
    """Persönlichkeitstypen"""
    FRIENDLY = "friendly"
    GRUMPY = "grumpy"
    HELPFUL = "helpful"
    AGGRESSIVE = "aggressive"
    SHY = "shy"
    TALKATIVE = "talkative"
    SUSPICIOUS = "suspicious"
    GENEROUS = "generous"


class NPC:
    """
    Basis-Klasse für alle NPCs im Spiel
    """

    def __init__(
        self,
        name: str,
        npc_type: NPCType,
        personality: NPCPersonality,
        age: int = 30,
        description: str = ""
    ):
        """
        Initialisiert einen NPC

        Args:
            name: Name des NPCs
            npc_type: Typ des NPCs
            personality: Persönlichkeit
            age: Alter
            description: Beschreibung
        """
        self.name = name
        self.npc_type = npc_type
        self.personality = personality
        self.age = age
        self.description = description

        # Zustand
        self.mood = NPCMood.NEUTRAL
        self.current_location: Optional[str] = None
        self.is_available = True

        # Beziehung zum Spieler
        self.times_met = 0
        self.last_interaction: Optional[str] = None

        # Inventar und Ressourcen
        self.money = random.randint(0, 50)
        self.items: List[str] = []

        # Dialog und Interaktionen
        self.dialogue_options: List[str] = []
        self.trade_offers: List[Dict] = []
        self.quests_available: List[str] = []

        # Bewegung und Spawn
        self.preferred_locations: List[str] = []
        self.spawn_chance = 0.3  # 30% Chance zu spawnen
        self.spawn_time_preference = "any"  # "morning", "afternoon", "evening", "night", "any"

        # Ziele und Motivationen
        self.goals: List[str] = []
        self.fears: List[str] = []
        self.likes: List[str] = []
        self.dislikes: List[str] = []

    def get_reputation_group(self) -> ReputationGroup:
        """Gibt die Reputationsgruppe des NPCs zurück"""
        mapping = {
            NPCType.HOMELESS: ReputationGroup.HOMELESS,
            NPCType.POLICE: ReputationGroup.POLICE,
            NPCType.CITIZEN: ReputationGroup.CITIZENS,
            NPCType.SHOPKEEPER: ReputationGroup.SHOPKEEPERS,
            NPCType.SOCIAL_WORKER: ReputationGroup.SOCIAL_WORKERS,
            NPCType.FAMILY: ReputationGroup.FAMILY,
            NPCType.RIVAL: ReputationGroup.HOMELESS
        }
        return mapping.get(self.npc_type, ReputationGroup.CITIZENS)

    def update_mood(self, new_mood: NPCMood):
        """Ändert die Stimmung des NPCs"""
        self.mood = new_mood

    def add_item(self, item: str):
        """Fügt ein Item zum Inventar hinzu"""
        self.items.append(item)

    def remove_item(self, item: str) -> bool:
        """Entfernt ein Item aus dem Inventar"""
        if item in self.items:
            self.items.remove(item)
            return True
        return False

    def has_item(self, item: str) -> bool:
        """Prüft ob der NPC ein Item hat"""
        return item in self.items

    def can_afford(self, amount: float) -> bool:
        """Prüft ob der NPC sich etwas leisten kann"""
        return self.money >= amount

    def get_greeting(self, reputation: int) -> str:
        """
        Gibt eine Begrüßung basierend auf Reputation zurück

        Args:
            reputation: Reputation des Spielers beim NPC

        Returns:
            Begrüßungstext
        """
        if reputation >= 50:
            greetings = [
                f"Hey {self.name} hier! Schön dich zu sehen!",
                f"Ah, mein Freund! Wie geht's dir?",
                f"Immer wieder schön dich zu treffen!"
            ]
        elif reputation >= 0:
            greetings = [
                f"Hallo.",
                f"Oh, du bist's.",
                f"Was gibt's?"
            ]
        else:
            greetings = [
                f"Was willst du?",
                f"Lass mich in Ruhe.",
                f"Verschwinde."
            ]

        return random.choice(greetings)

    def should_spawn(self, location: str, time_of_day: str) -> bool:
        """
        Prüft ob der NPC an diesem Ort und zu dieser Zeit spawnen sollte

        Args:
            location: Aktueller Ort
            time_of_day: Tageszeit

        Returns:
            True wenn spawnen sollte
        """
        # Prüfe bevorzugte Locations
        if self.preferred_locations and location not in self.preferred_locations:
            return False

        # Prüfe Zeitpräferenz
        if self.spawn_time_preference != "any" and self.spawn_time_preference != time_of_day:
            return False

        # Zufalls-Check
        return random.random() < self.spawn_chance

    def to_dict(self) -> dict:
        """Serialisiert den NPC für Speicherung"""
        return {
            "name": self.name,
            "npc_type": self.npc_type.value,
            "personality": self.personality.value,
            "age": self.age,
            "description": self.description,
            "mood": self.mood.value,
            "current_location": self.current_location,
            "is_available": self.is_available,
            "times_met": self.times_met,
            "last_interaction": self.last_interaction,
            "money": self.money,
            "items": self.items.copy(),
            "preferred_locations": self.preferred_locations.copy(),
            "spawn_chance": self.spawn_chance,
            "spawn_time_preference": self.spawn_time_preference
        }

    @classmethod
    def from_dict(cls, data: dict) -> 'NPC':
        """Lädt einen NPC aus gespeicherten Daten"""
        npc = cls(
            name=data["name"],
            npc_type=NPCType(data["npc_type"]),
            personality=NPCPersonality(data["personality"]),
            age=data.get("age", 30),
            description=data.get("description", "")
        )

        npc.mood = NPCMood(data.get("mood", "neutral"))
        npc.current_location = data.get("current_location")
        npc.is_available = data.get("is_available", True)
        npc.times_met = data.get("times_met", 0)
        npc.last_interaction = data.get("last_interaction")
        npc.money = data.get("money", 0)
        npc.items = data.get("items", [])
        npc.preferred_locations = data.get("preferred_locations", [])
        npc.spawn_chance = data.get("spawn_chance", 0.3)
        npc.spawn_time_preference = data.get("spawn_time_preference", "any")

        return npc


# Vordefinierte NPCs
def create_thomas() -> NPC:
    """Erstellt Thomas - den alten Obdachlosen Mentor"""
    thomas = NPC(
        name="Thomas",
        npc_type=NPCType.HOMELESS,
        personality=NPCPersonality.HELPFUL,
        age=65,
        description="Ein alter Obdachloser mit grauem Bart und weisen Augen. Er kennt die Straßen besser als jeder andere."
    )
    thomas.preferred_locations = ["Park", "Bahnhof"]
    thomas.spawn_chance = 0.6
    thomas.goals = ["Anderen helfen", "Die besten Pfandorte finden"]
    thomas.likes = ["Ehrlichkeit", "Hilfsbereitschaft"]
    thomas.dislikes = ["Gewalt", "Diebstahl"]
    thomas.items = ["Alte Zeitung", "Wärmende Decke"]
    return thomas


def create_sophie() -> NPC:
    """Erstellt Sophie - die Tochter des Spielers"""
    sophie = NPC(
        name="Sophie",
        npc_type=NPCType.FAMILY,
        personality=NPCPersonality.SHY,
        age=12,
        description="Deine Tochter. Sie hat lockige braune Haare und erinnert dich an bessere Zeiten."
    )
    sophie.preferred_locations = ["Park", "Innenstadt"]
    sophie.spawn_chance = 0.2
    sophie.goals = ["Papa wieder vertrauen", "Normale Familie haben"]
    sophie.fears = ["Papa verlieren", "Armut"]
    sophie.likes = ["Eis", "Spielplatz", "Geschichten"]
    sophie.dislikes = ["Streit", "Alkohol"]
    return sophie


def create_officer_mueller() -> NPC:
    """Erstellt Officer Müller - den Polizisten"""
    mueller = NPC(
        name="Officer Müller",
        npc_type=NPCType.POLICE,
        personality=NPCPersonality.SUSPICIOUS,
        age=42,
        description="Ein Polizist mittleren Alters. Sein Verhalten dir gegenüber hängt stark von deinen Taten ab."
    )
    mueller.preferred_locations = ["Innenstadt", "Bahnhof", "Park"]
    mueller.spawn_chance = 0.4
    mueller.goals = ["Ordnung aufrechterhalten", "Kriminalität verhindern"]
    mueller.likes = ["Respekt", "Gesetz und Ordnung"]
    mueller.dislikes = ["Unruhe", "Bettelei", "Drogenhandel"]
    mueller.mood = NPCMood.NEUTRAL
    return mueller


def create_maria() -> NPC:
    """Erstellt Maria - die Sozialarbeiterin"""
    maria = NPC(
        name="Maria",
        npc_type=NPCType.SOCIAL_WORKER,
        personality=NPCPersonality.FRIENDLY,
        age=35,
        description="Eine engagierte Sozialarbeiterin mit warmem Lächeln. Sie will wirklich helfen."
    )
    maria.preferred_locations = ["Park", "Bahnhof"]
    maria.spawn_chance = 0.3
    maria.spawn_time_preference = "afternoon"
    maria.goals = ["Menschen helfen", "Obdachlose unterstützen"]
    maria.likes = ["Fortschritt", "Hoffnung", "Motivation"]
    maria.dislikes = ["Aufgeben", "Selbstzerstörung"]
    maria.money = 100
    return maria


def create_klaus() -> NPC:
    """Erstellt Klaus - den Rivalen"""
    klaus = NPC(
        name="Klaus",
        npc_type=NPCType.RIVAL,
        personality=NPCPersonality.AGGRESSIVE,
        age=38,
        description="Ein mürrischer Flaschensammler. Er sieht dich als Konkurrenz und mag dich nicht besonders."
    )
    klaus.preferred_locations = ["Park", "Bahnhof", "Innenstadt", "Strand"]
    klaus.spawn_chance = 0.5
    klaus.goals = ["Die meisten Flaschen sammeln", "Sein Revier verteidigen"]
    klaus.fears = ["Verhungern", "Noch mehr verlieren"]
    klaus.likes = ["Erfolg", "Respekt"]
    klaus.dislikes = ["Konkurrenz", "Einmischung"]
    klaus.mood = NPCMood.ANGRY
    return klaus


def create_shopkeeper() -> NPC:
    """Erstellt einen generischen Ladenbesitzer"""
    names = ["Herr Schmidt", "Frau Weber", "Herr Becker", "Frau Schneider"]
    shopkeeper = NPC(
        name=random.choice(names),
        npc_type=NPCType.SHOPKEEPER,
        personality=random.choice([NPCPersonality.FRIENDLY, NPCPersonality.GRUMPY, NPCPersonality.SUSPICIOUS]),
        age=random.randint(35, 65),
        description="Ein Ladenbesitzer aus der Nachbarschaft."
    )
    shopkeeper.preferred_locations = ["Innenstadt", "Pfandautomat"]
    shopkeeper.spawn_chance = 0.7
    shopkeeper.spawn_time_preference = "afternoon"
    shopkeeper.money = random.randint(50, 200)
    return shopkeeper


def create_random_citizen() -> NPC:
    """Erstellt einen zufälligen Passanten"""
    names = ["Anna", "Ben", "Clara", "David", "Emma", "Felix", "Greta", "Hans"]
    personalities = [NPCPersonality.FRIENDLY, NPCPersonality.GRUMPY, NPCPersonality.SHY, NPCPersonality.TALKATIVE]

    citizen = NPC(
        name=random.choice(names),
        npc_type=NPCType.CITIZEN,
        personality=random.choice(personalities),
        age=random.randint(18, 70),
        description="Ein normaler Bürger."
    )
    citizen.spawn_chance = 0.4
    citizen.money = random.randint(10, 50)
    return citizen


# NPC-Factory
def create_predefined_npcs() -> Dict[str, NPC]:
    """
    Erstellt alle vordefinierten NPCs

    Returns:
        Dictionary mit NPC-Namen als Schlüssel
    """
    return {
        "Thomas": create_thomas(),
        "Sophie": create_sophie(),
        "Officer Müller": create_officer_mueller(),
        "Maria": create_maria(),
        "Klaus": create_klaus()
    }
