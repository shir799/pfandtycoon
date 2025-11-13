"""
Pfandtycoon - Achievement-System

Ein vollständiges Achievement-System mit:
- 50+ verschiedenen Achievements
- Fortschritts-Tracking
- Statistik-System
- Belohnungen (XP, Geld, Items)
- Leaderboards
- Benachrichtigungen
- Steam-kompatibel

Verwendung:
    from achievements import AchievementSystem

    # Initialisiere System
    achievements = AchievementSystem(player_name="Spieler")

    # Tracke Aktionen
    achievements.track_bottle_collected("park", 5)
    achievements.track_money_earned(25.0, "bottles")

    # Prüfe Freischaltungen
    achievements.check_all_achievements()

    # Zeige Benachrichtigungen
    if achievements.has_notifications():
        print(achievements.show_notifications())

    # Wende Belohnungen an
    game_state = {"money": 100, "xp": 0}
    achievements.apply_rewards(game_state)
"""

from .achievement_system import AchievementSystem, AchievementProgress
from .achievement_data import (
    Achievement,
    AchievementRarity,
    AchievementCategory,
    AchievementReward,
    get_achievement,
    get_all_achievements,
    get_achievements_by_category,
    get_achievements_by_rarity,
    get_visible_achievements,
    get_hidden_achievements,
    ACHIEVEMENTS
)
from .statistics import (
    StatisticsTracker,
    RunStatistics,
    LifetimeStatistics
)
from .rewards import (
    RewardManager,
    RewardEffect,
    RewardType,
    RewardNotificationSystem,
    BonusRewardGenerator,
    SpecialRewards
)
from .leaderboards import (
    LeaderboardManager,
    Leaderboard,
    LeaderboardEntry,
    LeaderboardCategory,
    ChallengeLeaderboard
)


__all__ = [
    # Haupt-System
    'AchievementSystem',
    'AchievementProgress',

    # Achievement-Daten
    'Achievement',
    'AchievementRarity',
    'AchievementCategory',
    'AchievementReward',
    'get_achievement',
    'get_all_achievements',
    'get_achievements_by_category',
    'get_achievements_by_rarity',
    'get_visible_achievements',
    'get_hidden_achievements',
    'ACHIEVEMENTS',

    # Statistiken
    'StatisticsTracker',
    'RunStatistics',
    'LifetimeStatistics',

    # Belohnungen
    'RewardManager',
    'RewardEffect',
    'RewardType',
    'RewardNotificationSystem',
    'BonusRewardGenerator',
    'SpecialRewards',

    # Leaderboards
    'LeaderboardManager',
    'Leaderboard',
    'LeaderboardEntry',
    'LeaderboardCategory',
    'ChallengeLeaderboard',
]


# Version
__version__ = '1.0.0'


def create_achievement_system(player_name: str = "Spieler") -> AchievementSystem:
    """
    Erstellt ein neues Achievement-System.

    Args:
        player_name: Name des Spielers

    Returns:
        AchievementSystem: Initialisiertes Achievement-System
    """
    return AchievementSystem(player_name=player_name)


def load_achievement_system(filepath: str) -> AchievementSystem:
    """
    Lädt ein Achievement-System aus einer Datei.

    Args:
        filepath: Pfad zur Speicherdatei

    Returns:
        AchievementSystem: Geladenes Achievement-System
    """
    return AchievementSystem.load_from_file(filepath)


# Info beim Import
print(f"✓ Achievement-System geladen (v{__version__})")
print(f"  {len(ACHIEVEMENTS)} Achievements verfügbar")
