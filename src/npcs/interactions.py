"""
Pfandtycoon - Interaktions-System
Verwaltet die Interaktionen zwischen Spieler und NPCs
"""

import random
from enum import Enum
from typing import Dict, List, Optional, Callable, Tuple
from .npc_types import NPC, NPCType, NPCPersonality, NPCMood
from .reputation import ReputationSystem


class InteractionType(Enum):
    """Verschiedene Interaktionstypen"""
    TALK = "talk"  # Sprechen
    TRADE = "trade"  # Handeln
    GIFT = "gift"  # Geschenk geben
    HELP = "help"  # Helfen
    QUEST = "quest"  # Quest annehmen
    ASK_INFO = "ask_info"  # Nach Informationen fragen
    THREATEN = "threaten"  # Bedrohen
    BEG = "beg"  # Betteln


class InteractionResult:
    """Ergebnis einer Interaktion"""

    def __init__(
        self,
        success: bool,
        message: str,
        reputation_change: int = 0,
        money_change: float = 0,
        items_gained: Optional[List[str]] = None,
        items_lost: Optional[List[str]] = None,
        mood_change: Optional[NPCMood] = None
    ):
        self.success = success
        self.message = message
        self.reputation_change = reputation_change
        self.money_change = money_change
        self.items_gained = items_gained or []
        self.items_lost = items_lost or []
        self.mood_change = mood_change


class DialogOption:
    """Eine Dialog-Option"""

    def __init__(
        self,
        text: str,
        interaction_type: InteractionType,
        requires_reputation: int = -100,
        requires_items: Optional[List[str]] = None,
        requires_money: float = 0,
        consequence: Optional[Callable] = None
    ):
        self.text = text
        self.interaction_type = interaction_type
        self.requires_reputation = requires_reputation
        self.requires_items = requires_items or []
        self.requires_money = requires_money
        self.consequence = consequence


class InteractionSystem:
    """
    Verwaltet alle Interaktionen zwischen Spieler und NPCs
    """

    def __init__(self, reputation_system: ReputationSystem):
        """
        Initialisiert das Interaktions-System

        Args:
            reputation_system: Das Reputation-System
        """
        self.reputation_system = reputation_system
        self.interaction_history: List[Dict] = []

        # Statistiken
        self.total_interactions = 0
        self.successful_trades = 0
        self.gifts_given = 0
        self.help_given = 0

    def get_available_interactions(
        self,
        npc: NPC,
        player_money: float,
        player_items: List[str]
    ) -> List[DialogOption]:
        """
        Gibt verfügbare Interaktionen für einen NPC zurück

        Args:
            npc: Der NPC
            player_money: Geld des Spielers
            player_items: Items des Spielers

        Returns:
            Liste von verfügbaren Dialog-Optionen
        """
        reputation = self.reputation_system.get_npc_reputation(
            npc.name,
            npc.get_reputation_group()
        )

        options = []

        # Basis-Optionen (immer verfügbar)
        options.append(DialogOption(
            text="Hallo, wie geht's?",
            interaction_type=InteractionType.TALK
        ))

        # Informationen fragen
        options.append(DialogOption(
            text="Kannst du mir Tipps geben?",
            interaction_type=InteractionType.ASK_INFO,
            requires_reputation=0
        ))

        # NPC-spezifische Optionen
        if npc.npc_type == NPCType.HOMELESS:
            options.extend(self._get_homeless_options(npc, reputation, player_money, player_items))
        elif npc.npc_type == NPCType.POLICE:
            options.extend(self._get_police_options(npc, reputation))
        elif npc.npc_type == NPCType.SOCIAL_WORKER:
            options.extend(self._get_social_worker_options(npc, reputation))
        elif npc.npc_type == NPCType.SHOPKEEPER:
            options.extend(self._get_shopkeeper_options(npc, reputation, player_money))
        elif npc.npc_type == NPCType.FAMILY:
            options.extend(self._get_family_options(npc, reputation, player_money))
        elif npc.npc_type == NPCType.RIVAL:
            options.extend(self._get_rival_options(npc, reputation))

        # Filtere Optionen basierend auf Anforderungen
        return [opt for opt in options if self._check_requirements(opt, reputation, player_money, player_items)]

    def _get_homeless_options(
        self,
        npc: NPC,
        reputation: int,
        player_money: float,
        player_items: List[str]
    ) -> List[DialogOption]:
        """Gibt Optionen für Obdachlose zurück"""
        options = []

        # Geschenk geben
        if player_money >= 5:
            options.append(DialogOption(
                text="Hier, nimm 5€",
                interaction_type=InteractionType.GIFT,
                requires_money=5
            ))

        # Hilfe anbieten
        options.append(DialogOption(
            text="Kann ich dir irgendwie helfen?",
            interaction_type=InteractionType.HELP,
            requires_reputation=0
        ))

        # Handeln
        if reputation >= 25:
            options.append(DialogOption(
                text="Lass uns handeln",
                interaction_type=InteractionType.TRADE,
                requires_reputation=25
            ))

        return options

    def _get_police_options(self, npc: NPC, reputation: int) -> List[DialogOption]:
        """Gibt Optionen für Polizisten zurück"""
        options = []

        if reputation >= 0:
            options.append(DialogOption(
                text="Ich will kooperieren",
                interaction_type=InteractionType.TALK,
                requires_reputation=0
            ))

        if reputation < -25:
            options.append(DialogOption(
                text="Lass mich in Ruhe!",
                interaction_type=InteractionType.THREATEN,
                requires_reputation=-100
            ))

        return options

    def _get_social_worker_options(self, npc: NPC, reputation: int) -> List[DialogOption]:
        """Gibt Optionen für Sozialarbeiter zurück"""
        options = []

        options.append(DialogOption(
            text="Ich brauche Hilfe",
            interaction_type=InteractionType.HELP
        ))

        if reputation >= 25:
            options.append(DialogOption(
                text="Gibt es Arbeit für mich?",
                interaction_type=InteractionType.QUEST,
                requires_reputation=25
            ))

        return options

    def _get_shopkeeper_options(
        self,
        npc: NPC,
        reputation: int,
        player_money: float
    ) -> List[DialogOption]:
        """Gibt Optionen für Ladenbesitzer zurück"""
        options = []

        if reputation >= 0:
            options.append(DialogOption(
                text="Was haben Sie anzubieten?",
                interaction_type=InteractionType.TRADE,
                requires_reputation=0
            ))

        return options

    def _get_family_options(
        self,
        npc: NPC,
        reputation: int,
        player_money: float
    ) -> List[DialogOption]:
        """Gibt Optionen für Familie zurück"""
        options = []

        options.append(DialogOption(
            text="Es tut mir leid...",
            interaction_type=InteractionType.TALK
        ))

        if player_money >= 10:
            options.append(DialogOption(
                text="Hier, ich habe etwas Geld für dich",
                interaction_type=InteractionType.GIFT,
                requires_money=10
            ))

        return options

    def _get_rival_options(self, npc: NPC, reputation: int) -> List[DialogOption]:
        """Gibt Optionen für Rivalen zurück"""
        options = []

        options.append(DialogOption(
            text="Lass uns Freunde sein",
            interaction_type=InteractionType.TALK,
            requires_reputation=0
        ))

        if reputation < 0:
            options.append(DialogOption(
                text="Du bist mir keine Konkurrenz!",
                interaction_type=InteractionType.THREATEN
            ))

        if reputation >= 50:
            options.append(DialogOption(
                text="Wollen wir zusammenarbeiten?",
                interaction_type=InteractionType.TRADE,
                requires_reputation=50
            ))

        return options

    def _check_requirements(
        self,
        option: DialogOption,
        reputation: int,
        player_money: float,
        player_items: List[str]
    ) -> bool:
        """Prüft ob die Anforderungen für eine Option erfüllt sind"""
        if reputation < option.requires_reputation:
            return False
        if player_money < option.requires_money:
            return False
        for item in option.requires_items:
            if item not in player_items:
                return False
        return True

    def interact(
        self,
        npc: NPC,
        interaction_type: InteractionType,
        player_money: float,
        player_items: List[str],
        additional_data: Optional[Dict] = None
    ) -> InteractionResult:
        """
        Führt eine Interaktion mit einem NPC durch

        Args:
            npc: Der NPC
            interaction_type: Art der Interaktion
            player_money: Geld des Spielers
            player_items: Items des Spielers
            additional_data: Zusätzliche Daten

        Returns:
            InteractionResult
        """
        additional_data = additional_data or {}
        reputation = self.reputation_system.get_npc_reputation(
            npc.name,
            npc.get_reputation_group()
        )

        result = None

        # Führe Interaktion basierend auf Typ aus
        if interaction_type == InteractionType.TALK:
            result = self._handle_talk(npc, reputation)
        elif interaction_type == InteractionType.TRADE:
            result = self._handle_trade(npc, reputation, player_money, player_items, additional_data)
        elif interaction_type == InteractionType.GIFT:
            result = self._handle_gift(npc, reputation, player_money, additional_data)
        elif interaction_type == InteractionType.HELP:
            result = self._handle_help(npc, reputation)
        elif interaction_type == InteractionType.ASK_INFO:
            result = self._handle_ask_info(npc, reputation)
        elif interaction_type == InteractionType.BEG:
            result = self._handle_beg(npc, reputation)
        elif interaction_type == InteractionType.THREATEN:
            result = self._handle_threaten(npc, reputation)
        else:
            result = InteractionResult(
                success=False,
                message="Diese Interaktion ist noch nicht implementiert."
            )

        # Aktualisiere Reputation
        if result.reputation_change != 0:
            self.reputation_system.change_npc_reputation(
                npc.name,
                result.reputation_change,
                f"Interaktion: {interaction_type.value}"
            )

        # Aktualisiere NPC-Zustand
        npc.times_met += 1
        npc.last_interaction = interaction_type.value
        if result.mood_change:
            npc.update_mood(result.mood_change)

        # Speichere in Historie
        self.interaction_history.append({
            "npc": npc.name,
            "type": interaction_type.value,
            "success": result.success,
            "reputation_change": result.reputation_change
        })

        self.total_interactions += 1

        return result

    def _handle_talk(self, npc: NPC, reputation: int) -> InteractionResult:
        """Behandelt normale Gespräche"""
        responses = self._get_talk_responses(npc, reputation)
        message = random.choice(responses)

        rep_change = 1 if reputation >= 0 else 0

        return InteractionResult(
            success=True,
            message=message,
            reputation_change=rep_change
        )

    def _get_talk_responses(self, npc: NPC, reputation: int) -> List[str]:
        """Gibt Gesprächsantworten basierend auf NPC und Reputation zurück"""
        if reputation >= 50:
            if npc.personality == NPCPersonality.FRIENDLY:
                return [
                    f"{npc.name}: Es ist immer schön mit dir zu reden!",
                    f"{npc.name}: Du bist ein guter Freund geworden.",
                    f"{npc.name}: Wie geht's dir heute?"
                ]
            elif npc.personality == NPCPersonality.TALKATIVE:
                return [
                    f"{npc.name}: Oh, ich muss dir so viel erzählen!",
                    f"{npc.name}: Weißt du, neulich ist mir was Lustiges passiert...",
                    f"{npc.name}: Ich freu mich immer wenn du vorbei kommst!"
                ]
        elif reputation >= 0:
            if npc.personality == NPCPersonality.GRUMPY:
                return [
                    f"{npc.name}: Was willst du?",
                    f"{npc.name}: Mach's kurz.",
                    f"{npc.name}: Hmm."
                ]
            else:
                return [
                    f"{npc.name}: Hallo.",
                    f"{npc.name}: Kann ich dir helfen?",
                    f"{npc.name}: Was gibt's?"
                ]
        else:
            return [
                f"{npc.name}: Lass mich in Ruhe.",
                f"{npc.name}: Ich hab nichts mit dir zu reden.",
                f"{npc.name}: Verschwinde."
            ]

    def _handle_trade(
        self,
        npc: NPC,
        reputation: int,
        player_money: float,
        player_items: List[str],
        data: Dict
    ) -> InteractionResult:
        """Behandelt Handel"""
        if reputation < 25:
            return InteractionResult(
                success=False,
                message=f"{npc.name}: Ich handle nicht mit Fremden."
            )

        # Einfaches Handelssystem
        offer = data.get("offer", "info")

        if offer == "info":
            price = 5.0
            if player_money >= price:
                self.successful_trades += 1
                return InteractionResult(
                    success=True,
                    message=f"{npc.name}: Die besten Flaschen findest du am Bahnhof!",
                    money_change=-price,
                    reputation_change=2
                )

        return InteractionResult(
            success=False,
            message=f"{npc.name}: Damit kann ich nichts anfangen."
        )

    def _handle_gift(
        self,
        npc: NPC,
        reputation: int,
        player_money: float,
        data: Dict
    ) -> InteractionResult:
        """Behandelt Geschenke"""
        amount = data.get("amount", 5.0)

        if player_money < amount:
            return InteractionResult(
                success=False,
                message="Du hast nicht genug Geld."
            )

        # Reaktion basierend auf Persönlichkeit
        if npc.personality == NPCPersonality.GENEROUS:
            rep_change = int(amount * 3)
            message = f"{npc.name}: Das ist sehr großzügig von dir! Danke!"
        elif npc.personality == NPCPersonality.GRUMPY:
            rep_change = int(amount * 1.5)
            message = f"{npc.name}: Hmm... danke, schätze ich."
        elif npc.personality == NPCPersonality.SUSPICIOUS:
            rep_change = int(amount)
            message = f"{npc.name}: Was willst du von mir?"
        else:
            rep_change = int(amount * 2)
            message = f"{npc.name}: Danke, das hilft mir sehr!"

        self.gifts_given += 1

        return InteractionResult(
            success=True,
            message=message,
            money_change=-amount,
            reputation_change=rep_change,
            mood_change=NPCMood.HAPPY
        )

    def _handle_help(self, npc: NPC, reputation: int) -> InteractionResult:
        """Behandelt Hilfe anbieten"""
        if reputation < 0:
            return InteractionResult(
                success=False,
                message=f"{npc.name}: Ich brauche deine Hilfe nicht!",
                reputation_change=-5
            )

        self.help_given += 1

        responses = [
            f"{npc.name}: Das ist nett von dir. Könntest du mir etwas zu Essen besorgen?",
            f"{npc.name}: Danke, aber im Moment geht es mir gut.",
            f"{npc.name}: Wenn du wirklich helfen willst, spende an die Tafel."
        ]

        return InteractionResult(
            success=True,
            message=random.choice(responses),
            reputation_change=5
        )

    def _handle_ask_info(self, npc: NPC, reputation: int) -> InteractionResult:
        """Behandelt Informationen erfragen"""
        if reputation < -25:
            return InteractionResult(
                success=False,
                message=f"{npc.name}: Warum sollte ich dir helfen?"
            )

        # NPC-spezifische Tipps
        tips = self._get_npc_tips(npc)
        message = f"{npc.name}: {random.choice(tips)}"

        return InteractionResult(
            success=True,
            message=message,
            reputation_change=1
        )

    def _get_npc_tips(self, npc: NPC) -> List[str]:
        """Gibt Tipps basierend auf NPC-Typ zurück"""
        if npc.npc_type == NPCType.HOMELESS:
            return [
                "Der Bahnhof ist am besten nach 18 Uhr.",
                "Am Wochenende findest du am Strand viele Flaschen.",
                "Manchmal lohnt es sich, früh morgens zu suchen.",
                "Meide den Park wenn die Polizei da ist."
            ]
        elif npc.npc_type == NPCType.SOCIAL_WORKER:
            return [
                "Es gibt Hilfsangebote in der Tafel.",
                "Du solltest dir einen festen Schlafplatz suchen.",
                "Ich kann dir bei Behördengängen helfen.",
                "Es ist wichtig, nicht die Hoffnung zu verlieren."
            ]
        else:
            return [
                "Pass auf dich auf.",
                "Die Zeiten sind hart.",
                "Gib nicht auf."
            ]

    def _handle_beg(self, npc: NPC, reputation: int) -> InteractionResult:
        """Behandelt Betteln"""
        # Chance basierend auf Persönlichkeit
        if npc.personality == NPCPersonality.GENEROUS:
            chance = 0.7
        elif npc.personality == NPCPersonality.FRIENDLY:
            chance = 0.5
        elif npc.personality == NPCPersonality.GRUMPY:
            chance = 0.2
        else:
            chance = 0.3

        # Reputation-Bonus
        chance += reputation / 200

        if random.random() < chance:
            amount = random.uniform(0.5, 5.0)
            return InteractionResult(
                success=True,
                message=f"{npc.name}: Hier, nimm das. {amount:.2f}€",
                money_change=amount,
                reputation_change=-2  # Betteln schadet etwas der Reputation
            )
        else:
            return InteractionResult(
                success=False,
                message=f"{npc.name}: Tut mir leid, ich habe selbst nichts.",
                reputation_change=-1
            )

    def _handle_threaten(self, npc: NPC, reputation: int) -> InteractionResult:
        """Behandelt Bedrohungen"""
        # Sehr negative Aktion
        if npc.npc_type == NPCType.POLICE:
            return InteractionResult(
                success=False,
                message=f"{npc.name}: Das war ein Fehler. Du kommst mit aufs Revier!",
                reputation_change=-50,
                mood_change=NPCMood.ANGRY
            )

        return InteractionResult(
            success=False,
            message=f"{npc.name}: Du machst einen großen Fehler!",
            reputation_change=-20,
            mood_change=NPCMood.SCARED
        )

    def get_interaction_summary(self) -> Dict:
        """Gibt eine Zusammenfassung aller Interaktionen zurück"""
        return {
            "total_interactions": self.total_interactions,
            "successful_trades": self.successful_trades,
            "gifts_given": self.gifts_given,
            "help_given": self.help_given,
            "recent_interactions": self.interaction_history[-10:]
        }

    def to_dict(self) -> dict:
        """Serialisiert das System für Speicherung"""
        return {
            "interaction_history": self.interaction_history.copy(),
            "total_interactions": self.total_interactions,
            "successful_trades": self.successful_trades,
            "gifts_given": self.gifts_given,
            "help_given": self.help_given
        }

    def from_dict(self, data: dict):
        """Lädt das System aus gespeicherten Daten"""
        self.interaction_history = data.get("interaction_history", [])
        self.total_interactions = data.get("total_interactions", 0)
        self.successful_trades = data.get("successful_trades", 0)
        self.gifts_given = data.get("gifts_given", 0)
        self.help_given = data.get("help_given", 0)
