"""
Pfandtycoon - Achievement-System
Hauptsystem für Achievement-Verwaltung, Fortschritts-Tracking und Freischaltungen
"""

from typing import Dict, List, Optional, Any, Callable
from dataclasses import dataclass, field
from datetime import datetime
import json

from .achievement_data import (
    Achievement, AchievementRarity, AchievementCategory,
    get_achievement, get_all_achievements
)
from .statistics import StatisticsTracker
from .rewards import RewardManager, RewardNotificationSystem, BonusRewardGenerator
from .leaderboards import LeaderboardManager, LeaderboardCategory


@dataclass
class AchievementProgress:
    """Fortschritt eines Achievements"""
    achievement_id: str
    current_value: float = 0.0
    unlocked: bool = False
    unlock_time: Optional[str] = None
    notification_shown: bool = False


class AchievementSystem:
    """Haupt-Achievement-System"""

    def __init__(self, player_name: str = "Spieler"):
        self.player_name = player_name

        # Subsysteme
        self.statistics = StatisticsTracker()
        self.rewards = RewardManager()
        self.notifications = RewardNotificationSystem()
        self.leaderboards = LeaderboardManager(player_name)

        # Achievement-Tracking
        self.progress: Dict[str, AchievementProgress] = {}
        self.unlocked_achievements: List[str] = []
        self.newly_unlocked: List[str] = []

        # Streak-Tracking
        self.unlock_streak: int = 0
        self.last_unlock_day: int = 0

        # Callbacks
        self.unlock_callbacks: List[Callable] = []

        # Initialisiere Progress für alle Achievements
        self._initialize_progress()

        # Setup Reward-Callbacks
        self._setup_reward_callbacks()

        # Starte einen Run falls noch keiner aktiv
        if not self.statistics.current_run:
            self.statistics.start_new_run()

    def _initialize_progress(self):
        """Initialisiert Progress-Tracking für alle Achievements"""
        for ach_id in get_all_achievements().keys():
            if ach_id not in self.progress:
                self.progress[ach_id] = AchievementProgress(achievement_id=ach_id)

    def _setup_reward_callbacks(self):
        """Richtet Reward-Callbacks ein"""
        from .rewards import RewardType

        # Diese werden beim Integrieren mit dem Spiel angepasst
        self.rewards.register_callback(
            RewardType.XP,
            lambda xp, state: self._apply_xp(xp, state)
        )
        self.rewards.register_callback(
            RewardType.MONEY,
            lambda money, state: self._apply_money(money, state)
        )

    def _apply_xp(self, xp: int, game_state: Dict[str, Any]):
        """Wendet XP an"""
        if "xp" in game_state:
            game_state["xp"] += xp

    def _apply_money(self, money: float, game_state: Dict[str, Any]):
        """Wendet Geld an"""
        if "money" in game_state:
            game_state["money"] += money

    # ==================== FORTSCHRITTS-TRACKING ====================

    def update_progress(self, achievement_id: str, value: float,
                        check_unlock: bool = True) -> bool:
        """Aktualisiert Fortschritt eines Achievements"""
        if achievement_id not in self.progress:
            return False

        progress = self.progress[achievement_id]

        # Bereits freigeschaltet
        if progress.unlocked:
            return False

        # Update Wert
        old_value = progress.current_value
        progress.current_value = max(progress.current_value, value)

        # Prüfe Freischaltung
        if check_unlock:
            return self._check_unlock(achievement_id)

        return old_value != progress.current_value

    def increment_progress(self, achievement_id: str, amount: float = 1.0,
                           check_unlock: bool = True) -> bool:
        """Erhöht Fortschritt eines Achievements"""
        if achievement_id not in self.progress:
            return False

        progress = self.progress[achievement_id]

        if progress.unlocked:
            return False

        progress.current_value += amount

        if check_unlock:
            return self._check_unlock(achievement_id)

        return True

    def set_progress(self, achievement_id: str, value: float) -> bool:
        """Setzt Fortschritt direkt"""
        return self.update_progress(achievement_id, value, check_unlock=True)

    def _check_unlock(self, achievement_id: str) -> bool:
        """Prüft ob Achievement freigeschaltet werden soll"""
        achievement = get_achievement(achievement_id)
        if not achievement:
            return False

        progress = self.progress[achievement_id]

        if progress.unlocked:
            return False

        # Prüfe Anforderung
        if progress.current_value >= achievement.requirement_value:
            return self._unlock_achievement(achievement_id)

        return False

    def _unlock_achievement(self, achievement_id: str) -> bool:
        """Schaltet Achievement frei"""
        achievement = get_achievement(achievement_id)
        if not achievement:
            return False

        progress = self.progress[achievement_id]
        if progress.unlocked:
            return False

        # Markiere als freigeschaltet
        progress.unlocked = True
        progress.unlock_time = datetime.now().isoformat()

        self.unlocked_achievements.append(achievement_id)
        self.newly_unlocked.append(achievement_id)

        # Update Streak
        current_day = self.statistics.get_stat_value("days_survived")
        if current_day == self.last_unlock_day or current_day == self.last_unlock_day + 1:
            self.unlock_streak += 1
        else:
            self.unlock_streak = 1
        self.last_unlock_day = current_day

        # Belohnungen hinzufügen
        rewards = self.rewards.add_reward(achievement_id, achievement.reward)

        # Bonus-Belohnungen
        bonus_rewards = []

        # Rarity Bonus
        rarity_bonus = BonusRewardGenerator.generate_rarity_bonus(achievement.rarity)
        if rarity_bonus:
            bonus_rewards.append(rarity_bonus)

        # Streak Bonus
        if self.unlock_streak >= 3:
            streak_bonuses = BonusRewardGenerator.generate_streak_bonus(self.unlock_streak)
            bonus_rewards.extend(streak_bonuses)

        # Kategorie-Completion Bonus
        completion = self.get_category_completion(achievement.category)
        completion_bonus = BonusRewardGenerator.generate_completion_bonus(completion)
        if completion_bonus:
            bonus_rewards.append(completion_bonus)

        # Füge Bonus-Belohnungen hinzu
        for bonus in bonus_rewards:
            self.rewards.pending_rewards.append(bonus)

        # Benachrichtigung erstellen
        all_rewards = rewards + bonus_rewards
        self.notifications.add_notification(achievement.get_display_name(), all_rewards)

        # Callbacks ausführen
        for callback in self.unlock_callbacks:
            callback(achievement_id, achievement)

        # Update Lifetime-Stats
        self.statistics.lifetime.achievements_unlocked = len(self.unlocked_achievements)
        self.statistics.lifetime.total_achievement_xp += achievement.reward.xp

        return True

    def register_unlock_callback(self, callback: Callable):
        """Registriert Callback für Achievement-Freischaltung"""
        self.unlock_callbacks.append(callback)

    # ==================== BATCH-CHECKS ====================

    def check_all_achievements(self):
        """Prüft alle Achievements auf Freischaltung"""
        for ach_id in get_all_achievements().keys():
            if not self.is_unlocked(ach_id):
                self._check_unlock(ach_id)

    def check_category_achievements(self, category: AchievementCategory):
        """Prüft alle Achievements einer Kategorie"""
        from .achievement_data import get_achievements_by_category

        for achievement in get_achievements_by_category(category):
            if not self.is_unlocked(achievement.id):
                self._check_unlock(achievement.id)

    # ==================== SPEZIELLE ACHIEVEMENT-TRACKING ====================

    def track_bottle_collected(self, location: str, count: int = 1):
        """Trackt gesammelte Flaschen"""
        self.statistics.track_bottle_collected(location, count)

        # Update Achievements
        total = self.statistics.get_stat_value("bottles_collected")

        self.update_progress("first_bottle", total)
        self.update_progress("bottles_10", total)
        self.update_progress("bottles_50", total)
        self.update_progress("bottles_100", total)
        self.update_progress("bottles_500", total)
        self.update_progress("bottles_1000", total)
        self.update_progress("bottles_5000", total)
        self.update_progress("bottles_10000", total)

        # Special: Festival Jackpot
        if location == "festival" and count >= 50:
            self.update_progress("secret_festival_jackpot", count)

    def track_money_earned(self, amount: float, source: str = "other"):
        """Trackt verdientes Geld"""
        self.statistics.track_money_earned(amount, source)

        total = self.statistics.get_stat_value("money_earned_total")

        self.update_progress("first_euro", 1 if total > 0 else 0)
        self.update_progress("money_100", total)
        self.update_progress("money_1000", total)
        self.update_progress("money_10000", total)
        self.update_progress("money_100000", total)
        self.update_progress("money_1000000", total)

        # Challenge: Nur Flaschen
        if source == "bottles" and not self.statistics.get_stat_value("cannabis_unlocked"):
            bottle_money = self.statistics.get_stat_value("money_earned_bottles")
            self.update_progress("challenge_no_cannabis", bottle_money)

    def track_current_money(self, money: float):
        """Trackt aktuelles Geld"""
        self.statistics.update_current_money(money)

        self.update_progress("cash_50000", money)

        # Special: 420
        if 419.5 <= money <= 420.5:
            self.update_progress("secret_420", 1)

    def track_cannabis_unlocked(self):
        """Trackt Cannabis-Freischaltung"""
        self.statistics.track_cannabis_unlocked()
        self.update_progress("cannabis_start", 1)

    def track_plant_planted(self, strain: str):
        """Trackt gepflanzte Pflanze"""
        self.statistics.track_plant_planted(strain)

        total = self.statistics.get_stat_value("plants_planted")

        self.update_progress("first_plant", total)
        self.update_progress("plants_10", total)
        self.update_progress("plants_50", total)
        self.update_progress("plants_100", total)

        # Check all strains
        strains = self.statistics.get_stat_value("strains_unlocked")
        if len(strains) >= 5:  # Annahme: 5+ verschiedene Sorten
            self.update_progress("challenge_all_strains", 1)

    def track_plant_harvested(self, grams: float, health: float = 100.0):
        """Trackt Ernte"""
        perfect = health >= 100.0
        self.statistics.track_plant_harvested(grams, perfect)

        total = self.statistics.get_stat_value("plants_harvested")
        total_grams = self.statistics.get_stat_value("cannabis_sold_grams")

        self.update_progress("first_harvest", total)
        self.update_progress("harvests_10", total)
        self.update_progress("harvests_50", total)
        self.update_progress("cannabis_1kg", total_grams)
        self.update_progress("cannabis_10kg", total_grams)

        if perfect:
            self.update_progress("challenge_perfect_plant", 1)

    def track_sale(self, amount_grams: float, price: float, base_price: float):
        """Trackt Verkauf"""
        negotiation_won = price > base_price
        self.statistics.track_deal(True, amount_grams, negotiation_won)

        total = self.statistics.get_stat_value("deals_successful")

        self.update_progress("first_sale", total)
        self.update_progress("sales_10", total)
        self.update_progress("sales_50", total)
        self.update_progress("sales_100", total)

        if negotiation_won:
            won = self.statistics.get_stat_value("negotiations_won")
            self.update_progress("secret_negotiation_master", won)

    def track_day_passed(self):
        """Trackt vergangenen Tag"""
        self.statistics.track_day_passed()

        days = self.statistics.get_stat_value("days_survived")

        self.update_progress("days_7", days)
        self.update_progress("days_30", days)
        self.update_progress("days_90", days)
        self.update_progress("days_180", days)
        self.update_progress("days_365", days)

        # Check Challenges
        if days == 7:
            money = self.statistics.get_stat_value("money_earned_total")
            if money >= 1000:
                self.update_progress("challenge_fast_money", 1)

        if days == 30:
            money = self.statistics.get_stat_value("money_earned_total")
            if money >= 100000:
                self.update_progress("secret_speedrun", 1)

        # No Arrests Challenge
        arrests = self.statistics.get_stat_value("arrests")
        if days >= 100 and arrests == 0:
            self.update_progress("challenge_no_arrests", days)

    def track_arrest(self):
        """Trackt Verhaftung"""
        self.statistics.track_arrest()
        self.update_progress("survival_arrest", 1)

    def track_raid(self, survived: bool):
        """Trackt Razzia"""
        self.statistics.track_raid(survived)
        if survived:
            self.update_progress("survival_raid", 1)

    def track_escape(self):
        """Trackt Flucht"""
        self.statistics.track_escape()
        escapes = self.statistics.get_stat_value("escapes_successful")
        self.update_progress("secret_police_escape", escapes)

    def track_upgrade_purchased(self, upgrade_type: str):
        """Trackt Upgrade-Kauf"""
        self.statistics.track_upgrade_purchased(upgrade_type)

        if upgrade_type == "grow_space":
            spaces = self.statistics.get_stat_value("grow_spaces_purchased")
            if spaces >= 3:  # Größter Space
                self.update_progress("upgrade_max_space", 1)

    def track_customer_unlocked(self):
        """Trackt freigeschalteten Kunden"""
        self.statistics.track_customer_unlocked()
        customers = self.statistics.get_stat_value("customers_unlocked")

        if customers >= 5:  # Annahme: 5+ Kunden
            self.update_progress("social_all_customers", 1)

    def track_customer_trust(self, trust: float):
        """Trackt Kunden-Vertrauen"""
        if trust >= 1.0:
            self.update_progress("social_trust_100", 1)

    def track_ending(self, ending: str):
        """Trackt erreichtes Ende"""
        self.statistics.track_ending(ending)

        ending_map = {
            "good": "story_good_ending",
            "bad": "story_bad_ending",
            "neutral": "story_neutral_ending"
        }

        if ending in ending_map:
            self.update_progress(ending_map[ending], 1)

        # Check all endings
        endings_reached = set()
        for run in self.statistics.past_runs:
            if run.ending_reached:
                endings_reached.add(run.ending_reached)

        if len(endings_reached) >= 3:
            self.update_progress("story_all_endings", 1)

    # ==================== ABFRAGEN ====================

    def is_unlocked(self, achievement_id: str) -> bool:
        """Prüft ob Achievement freigeschaltet ist"""
        return achievement_id in self.progress and self.progress[achievement_id].unlocked

    def get_progress(self, achievement_id: str) -> Optional[AchievementProgress]:
        """Gibt Progress eines Achievements zurück"""
        return self.progress.get(achievement_id)

    def get_progress_percentage(self, achievement_id: str) -> float:
        """Gibt Fortschritt in Prozent zurück"""
        achievement = get_achievement(achievement_id)
        progress = self.get_progress(achievement_id)

        if not achievement or not progress:
            return 0.0

        if progress.unlocked:
            return 100.0

        return min(100.0, (progress.current_value / achievement.requirement_value) * 100)

    def get_unlocked_count(self) -> int:
        """Gibt Anzahl freigeschalteter Achievements zurück"""
        return len(self.unlocked_achievements)

    def get_total_count(self) -> int:
        """Gibt Gesamtanzahl der Achievements zurück"""
        return len(get_all_achievements())

    def get_completion_percentage(self) -> float:
        """Gibt Gesamt-Completion in Prozent zurück"""
        total = self.get_total_count()
        if total == 0:
            return 0.0
        return (self.get_unlocked_count() / total) * 100

    def get_category_completion(self, category: AchievementCategory) -> float:
        """Gibt Completion einer Kategorie zurück"""
        from .achievement_data import get_achievements_by_category

        category_achievements = get_achievements_by_category(category)
        if not category_achievements:
            return 0.0

        unlocked = sum(1 for ach in category_achievements if self.is_unlocked(ach.id))
        return unlocked / len(category_achievements)

    def get_rarity_counts(self) -> Dict[AchievementRarity, Dict[str, int]]:
        """Gibt Anzahl freigeschalteter Achievements pro Seltenheit zurück"""
        from .achievement_data import get_achievements_by_rarity

        counts = {}
        for rarity in AchievementRarity:
            achievements = get_achievements_by_rarity(rarity)
            unlocked = sum(1 for ach in achievements if self.is_unlocked(ach.id))
            counts[rarity] = {
                "unlocked": unlocked,
                "total": len(achievements)
            }

        return counts

    # ==================== UI & ANZEIGE ====================

    def get_achievement_list(self, category: Optional[AchievementCategory] = None,
                            show_locked: bool = True) -> List[Dict[str, Any]]:
        """Gibt Liste von Achievements für UI zurück"""
        from .achievement_data import get_achievements_by_category

        if category:
            achievements = get_achievements_by_category(category)
        else:
            achievements = list(get_all_achievements().values())

        result = []
        for ach in achievements:
            progress = self.get_progress(ach.id)
            if not progress:
                continue

            # Versteckte Achievements
            if ach.hidden and not progress.unlocked:
                if show_locked:
                    result.append({
                        "id": ach.id,
                        "name": "???",
                        "description": "Verstecktes Achievement",
                        "locked": True,
                        "hidden": True
                    })
                continue

            result.append({
                "id": ach.id,
                "name": ach.name,
                "description": ach.description,
                "category": ach.category.value,
                "rarity": ach.rarity.value,
                "progress": progress.current_value,
                "requirement": ach.requirement_value,
                "percentage": self.get_progress_percentage(ach.id),
                "unlocked": progress.unlocked,
                "unlock_time": progress.unlock_time,
                "hidden": ach.hidden
            })

        return result

    def format_achievement_overview(self) -> str:
        """Formatiert Achievement-Übersicht"""
        output = "\n"
        output += "╔═══════════════════════════════════════════════════════════╗\n"
        output += "║                   ACHIEVEMENT-ÜBERSICHT                    ║\n"
        output += "╚═══════════════════════════════════════════════════════════╝\n\n"

        total = self.get_total_count()
        unlocked = self.get_unlocked_count()
        completion = self.get_completion_percentage()

        output += f"Fortschritt: {unlocked}/{total} ({completion:.1f}%)\n"
        output += f"Unlock-Streak: {self.unlock_streak}\n\n"

        # Seltenheit
        output += "=== NACH SELTENHEIT ===\n"
        rarity_counts = self.get_rarity_counts()
        for rarity, counts in rarity_counts.items():
            output += f"{rarity.value:12s}: {counts['unlocked']}/{counts['total']}\n"

        # Kategorien
        output += "\n=== NACH KATEGORIE ===\n"
        for category in AchievementCategory:
            completion = self.get_category_completion(category)
            output += f"{category.value:20s}: {completion*100:5.1f}%\n"

        return output

    def format_recent_unlocks(self, count: int = 5) -> str:
        """Formatiert kürzlich freigeschaltete Achievements"""
        recent = self.unlocked_achievements[-count:]

        output = "\n=== KÜRZLICH FREIGESCHALTET ===\n\n"

        for ach_id in reversed(recent):
            achievement = get_achievement(ach_id)
            if achievement:
                output += f"{achievement.get_display_name()}\n"
                output += f"  {achievement.description}\n\n"

        return output

    # ==================== INTEGRATION ====================

    def apply_rewards(self, game_state: Dict[str, Any]) -> List[str]:
        """Wendet ausstehende Belohnungen an"""
        return self.rewards.apply_pending_rewards(game_state)

    def show_notifications(self) -> Optional[str]:
        """Zeigt nächste Benachrichtigung"""
        return self.notifications.show_next_notification()

    def has_notifications(self) -> bool:
        """Prüft ob Benachrichtigungen vorhanden"""
        return self.notifications.has_notifications()

    def update_leaderboards(self):
        """Aktualisiert Leaderboards von aktuellen Stats"""
        if self.statistics.current_run:
            run_id = self.statistics.current_run.run_id
            stats = self.statistics.get_current_stats()
            self.leaderboards.update_from_statistics(stats, run_id)

    # ==================== SPEICHERN & LADEN ====================

    def to_dict(self) -> Dict[str, Any]:
        """Konvertiert zu Dictionary"""
        return {
            "player_name": self.player_name,
            "progress": {
                ach_id: {
                    "achievement_id": p.achievement_id,
                    "current_value": p.current_value,
                    "unlocked": p.unlocked,
                    "unlock_time": p.unlock_time,
                    "notification_shown": p.notification_shown
                }
                for ach_id, p in self.progress.items()
            },
            "unlocked_achievements": self.unlocked_achievements,
            "unlock_streak": self.unlock_streak,
            "last_unlock_day": self.last_unlock_day,
            "statistics": self.statistics.to_dict(),
            "leaderboards": self.leaderboards.to_dict()
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'AchievementSystem':
        """Erstellt AchievementSystem aus Dictionary"""
        system = cls(player_name=data.get("player_name", "Spieler"))

        # Progress
        if "progress" in data:
            for ach_id, p_data in data["progress"].items():
                system.progress[ach_id] = AchievementProgress(**p_data)

        # Unlocked
        system.unlocked_achievements = data.get("unlocked_achievements", [])
        system.unlock_streak = data.get("unlock_streak", 0)
        system.last_unlock_day = data.get("last_unlock_day", 0)

        # Statistics
        if "statistics" in data:
            system.statistics = StatisticsTracker.from_dict(data["statistics"])

        # Leaderboards
        if "leaderboards" in data:
            system.leaderboards = LeaderboardManager.from_dict(data["leaderboards"])

        return system

    def save_to_file(self, filepath: str):
        """Speichert Achievement-System in Datei"""
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(self.to_dict(), f, indent=2, ensure_ascii=False)

    @classmethod
    def load_from_file(cls, filepath: str) -> 'AchievementSystem':
        """Lädt Achievement-System aus Datei"""
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                data = json.load(f)
            return cls.from_dict(data)
        except FileNotFoundError:
            return cls()
