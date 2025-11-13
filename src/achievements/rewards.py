"""
Pfandtycoon - Belohnungs-System
Verwaltet Achievement-Belohnungen und deren Anwendung
"""

from typing import Dict, List, Optional, Callable, Any
from dataclasses import dataclass
from enum import Enum


class RewardType(Enum):
    """Typen von Belohnungen"""
    XP = "xp"
    MONEY = "money"
    ITEM = "item"
    UNLOCK = "unlock"
    PERK = "perk"
    MULTIPLIER = "multiplier"


@dataclass
class RewardEffect:
    """Effekt einer Belohnung"""
    type: RewardType
    value: Any
    description: str
    temporary: bool = False
    duration_days: int = 0


class RewardManager:
    """Verwaltet Belohnungen und deren Anwendung"""

    def __init__(self):
        self.pending_rewards: List[RewardEffect] = []
        self.active_effects: List[RewardEffect] = []
        self.reward_history: List[Dict[str, Any]] = []

        # Callbacks für verschiedene Reward-Typen
        self.reward_callbacks: Dict[RewardType, Callable] = {}

    def register_callback(self, reward_type: RewardType, callback: Callable):
        """Registriert einen Callback für einen Reward-Typ"""
        self.reward_callbacks[reward_type] = callback

    def add_reward(self, achievement_id: str, reward_data: 'AchievementReward'):
        """Fügt eine Belohnung aus einem Achievement hinzu"""
        from .achievement_data import AchievementReward

        effects = []

        # XP-Belohnung
        if reward_data.xp > 0:
            effects.append(RewardEffect(
                type=RewardType.XP,
                value=reward_data.xp,
                description=f"+{reward_data.xp} XP"
            ))

        # Geld-Belohnung
        if reward_data.money > 0:
            effects.append(RewardEffect(
                type=RewardType.MONEY,
                value=reward_data.money,
                description=f"+€{reward_data.money:.2f}"
            ))

        # Item-Belohnungen
        for item in reward_data.items:
            effects.append(RewardEffect(
                type=RewardType.ITEM,
                value=item,
                description=f"Item: {item}"
            ))

        # Speichere in History
        self.reward_history.append({
            "achievement_id": achievement_id,
            "effects": [
                {"type": e.type.value, "value": e.value, "description": e.description}
                for e in effects
            ],
            "timestamp": None  # Wird beim Speichern gesetzt
        })

        # Füge zu pending hinzu
        self.pending_rewards.extend(effects)

        return effects

    def apply_pending_rewards(self, game_state: Dict[str, Any]) -> List[str]:
        """Wendet alle ausstehenden Belohnungen an"""
        messages = []

        for reward in self.pending_rewards:
            message = self._apply_reward(reward, game_state)
            if message:
                messages.append(message)

        self.pending_rewards.clear()
        return messages

    def _apply_reward(self, reward: RewardEffect, game_state: Dict[str, Any]) -> Optional[str]:
        """Wendet eine einzelne Belohnung an"""
        callback = self.reward_callbacks.get(reward.type)

        if callback:
            try:
                callback(reward.value, game_state)
                return f"✓ {reward.description}"
            except Exception as e:
                return f"❌ Fehler bei Belohnung: {e}"

        # Default-Handling
        if reward.type == RewardType.XP:
            if "xp" in game_state:
                game_state["xp"] += reward.value
                return f"✓ +{reward.value} XP erhalten!"

        elif reward.type == RewardType.MONEY:
            if "money" in game_state:
                game_state["money"] += reward.value
                return f"✓ +€{reward.value:.2f} erhalten!"

        elif reward.type == RewardType.ITEM:
            if "inventory" in game_state:
                # Item zum Inventar hinzufügen
                return f"✓ Item erhalten: {reward.value}"

        # Für temporäre Effekte
        if reward.temporary:
            self.active_effects.append(reward)

        return None

    def get_active_multipliers(self) -> Dict[str, float]:
        """Gibt alle aktiven Multiplikatoren zurück"""
        multipliers = {}

        for effect in self.active_effects:
            if effect.type == RewardType.MULTIPLIER:
                multipliers[effect.value["stat"]] = effect.value["multiplier"]

        return multipliers

    def update_effects(self, days_passed: int = 1):
        """Aktualisiert temporäre Effekte"""
        expired = []

        for effect in self.active_effects:
            if effect.temporary:
                effect.duration_days -= days_passed
                if effect.duration_days <= 0:
                    expired.append(effect)

        # Entferne abgelaufene Effekte
        for effect in expired:
            self.active_effects.remove(effect)

        return expired

    def get_pending_count(self) -> int:
        """Gibt Anzahl ausstehender Belohnungen zurück"""
        return len(self.pending_rewards)

    def has_pending_rewards(self) -> bool:
        """Prüft ob Belohnungen ausstehen"""
        return len(self.pending_rewards) > 0

    def get_pending_summary(self) -> str:
        """Gibt Zusammenfassung ausstehender Belohnungen zurück"""
        if not self.pending_rewards:
            return "Keine ausstehenden Belohnungen"

        summary = "Ausstehende Belohnungen:\n"
        for reward in self.pending_rewards:
            summary += f"  • {reward.description}\n"

        return summary

    def clear_pending(self):
        """Löscht alle ausstehenden Belohnungen"""
        self.pending_rewards.clear()


class BonusRewardGenerator:
    """Generiert Bonus-Belohnungen für besondere Leistungen"""

    @staticmethod
    def generate_streak_bonus(streak: int) -> List[RewardEffect]:
        """Generiert Bonus für Achievement-Streak"""
        bonuses = []

        if streak >= 3:
            bonuses.append(RewardEffect(
                type=RewardType.MULTIPLIER,
                value={"stat": "xp", "multiplier": 1.1},
                description="Achievement-Streak: +10% XP",
                temporary=True,
                duration_days=7
            ))

        if streak >= 5:
            bonuses.append(RewardEffect(
                type=RewardType.MONEY,
                value=100.0,
                description="Achievement-Streak Bonus: €100"
            ))

        if streak >= 10:
            bonuses.append(RewardEffect(
                type=RewardType.MULTIPLIER,
                value={"stat": "money", "multiplier": 1.2},
                description="Achievement-Master: +20% Geld",
                temporary=True,
                duration_days=14
            ))

        return bonuses

    @staticmethod
    def generate_rarity_bonus(rarity: str) -> Optional[RewardEffect]:
        """Generiert Bonus basierend auf Achievement-Seltenheit"""
        from .achievement_data import AchievementRarity

        bonuses = {
            AchievementRarity.RARE: RewardEffect(
                type=RewardType.XP,
                value=50,
                description="Rare Achievement Bonus: +50 XP"
            ),
            AchievementRarity.EPIC: RewardEffect(
                type=RewardType.XP,
                value=100,
                description="Epic Achievement Bonus: +100 XP"
            ),
            AchievementRarity.LEGENDARY: RewardEffect(
                type=RewardType.XP,
                value=250,
                description="Legendary Achievement Bonus: +250 XP"
            ),
            AchievementRarity.SECRET: RewardEffect(
                type=RewardType.MONEY,
                value=500.0,
                description="Secret Achievement Bonus: €500"
            )
        }

        return bonuses.get(rarity)

    @staticmethod
    def generate_completion_bonus(category_completion: float) -> Optional[RewardEffect]:
        """Generiert Bonus für Kategorie-Vervollständigung"""
        if category_completion >= 1.0:  # 100% einer Kategorie
            return RewardEffect(
                type=RewardType.MULTIPLIER,
                value={"stat": "xp", "multiplier": 1.5},
                description="Kategorie abgeschlossen: +50% XP",
                temporary=True,
                duration_days=30
            )
        elif category_completion >= 0.5:  # 50% einer Kategorie
            return RewardEffect(
                type=RewardType.XP,
                value=100,
                description="Kategorie halb abgeschlossen: +100 XP"
            )

        return None


class SpecialRewards:
    """Spezielle Belohnungen für einzigartige Achievements"""

    @staticmethod
    def get_milestone_rewards() -> Dict[int, List[RewardEffect]]:
        """Gibt Milestone-Belohnungen zurück"""
        return {
            10: [  # 10 Achievements
                RewardEffect(
                    type=RewardType.UNLOCK,
                    value="special_customer",
                    description="Spezieller Kunde freigeschaltet!"
                ),
                RewardEffect(
                    type=RewardType.MONEY,
                    value=500.0,
                    description="Milestone Bonus: €500"
                )
            ],
            25: [  # 25 Achievements
                RewardEffect(
                    type=RewardType.UNLOCK,
                    value="special_strain",
                    description="Spezielle Sorte freigeschaltet!"
                ),
                RewardEffect(
                    type=RewardType.MULTIPLIER,
                    value={"stat": "harvest", "multiplier": 1.1},
                    description="Ernte-Bonus: +10%",
                    temporary=False
                )
            ],
            50: [  # 50 Achievements
                RewardEffect(
                    type=RewardType.UNLOCK,
                    value="golden_pfand",
                    description="Goldene Pfandflasche freigeschaltet!"
                ),
                RewardEffect(
                    type=RewardType.MONEY,
                    value=5000.0,
                    description="Master Bonus: €5.000"
                )
            ]
        }

    @staticmethod
    def get_secret_achievement_reward(achievement_id: str) -> Optional[RewardEffect]:
        """Gibt spezielle Belohnung für Secret-Achievement"""
        special_rewards = {
            "secret_420": RewardEffect(
                type=RewardType.UNLOCK,
                value="strain_420_special",
                description="Spezielle 420-Sorte freigeschaltet!",
                temporary=False
            ),
            "secret_from_zero": RewardEffect(
                type=RewardType.UNLOCK,
                value="new_game_plus",
                description="New Game+ Modus freigeschaltet!",
                temporary=False
            ),
            "secret_speedrun": RewardEffect(
                type=RewardType.MULTIPLIER,
                value={"stat": "all", "multiplier": 1.5},
                description="Speedrunner-Buff: +50% auf alles!",
                temporary=False
            )
        }

        return special_rewards.get(achievement_id)


class RewardNotificationSystem:
    """System für Belohnungs-Benachrichtigungen"""

    def __init__(self):
        self.notification_queue: List[str] = []
        self.show_animations: bool = True

    def add_notification(self, achievement_name: str, rewards: List[RewardEffect]):
        """Fügt Benachrichtigung hinzu"""
        notification = self._format_notification(achievement_name, rewards)
        self.notification_queue.append(notification)

    def _format_notification(self, achievement_name: str, rewards: List[RewardEffect]) -> str:
        """Formatiert eine Benachrichtigung"""
        notification = f"""
╔═══════════════════════════════════════════════════════════╗
║               🏆 ACHIEVEMENT FREIGESCHALTET! 🏆            ║
╚═══════════════════════════════════════════════════════════╝

{achievement_name}

Belohnungen:
"""

        for reward in rewards:
            notification += f"  ✓ {reward.description}\n"

        notification += "\n[Enter zum Fortfahren]"

        return notification

    def show_next_notification(self) -> Optional[str]:
        """Zeigt nächste Benachrichtigung"""
        if self.notification_queue:
            return self.notification_queue.pop(0)
        return None

    def has_notifications(self) -> bool:
        """Prüft ob Benachrichtigungen vorhanden"""
        return len(self.notification_queue) > 0

    def get_notification_count(self) -> int:
        """Gibt Anzahl der Benachrichtigungen zurück"""
        return len(self.notification_queue)

    def clear_notifications(self):
        """Löscht alle Benachrichtigungen"""
        self.notification_queue.clear()


# ==================== HELPER FUNCTIONS ====================

def calculate_total_reward_value(rewards: List[RewardEffect]) -> Dict[str, float]:
    """Berechnet Gesamtwert aller Belohnungen"""
    total = {
        "xp": 0,
        "money": 0.0,
        "items": 0
    }

    for reward in rewards:
        if reward.type == RewardType.XP:
            total["xp"] += reward.value
        elif reward.type == RewardType.MONEY:
            total["money"] += reward.value
        elif reward.type == RewardType.ITEM:
            total["items"] += 1

    return total


def format_reward_summary(rewards: List[RewardEffect]) -> str:
    """Formatiert Belohnungs-Zusammenfassung"""
    if not rewards:
        return "Keine Belohnungen"

    summary = []

    total = calculate_total_reward_value(rewards)

    if total["xp"] > 0:
        summary.append(f"{total['xp']} XP")
    if total["money"] > 0:
        summary.append(f"€{total['money']:.2f}")
    if total["items"] > 0:
        summary.append(f"{total['items']} Items")

    return " + ".join(summary)
