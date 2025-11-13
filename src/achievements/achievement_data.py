"""
Pfandtycoon - Achievement-Definitionen
Enthält alle Achievement-Definitionen mit über 50 verschiedenen Achievements
"""

from enum import Enum
from dataclasses import dataclass
from typing import Dict, List, Optional, Callable


class AchievementRarity(Enum):
    """Achievement-Seltenheit"""
    COMMON = "Common"
    RARE = "Rare"
    EPIC = "Epic"
    LEGENDARY = "Legendary"
    SECRET = "Secret"


class AchievementCategory(Enum):
    """Achievement-Kategorien"""
    BOTTLE_COLLECTING = "Flaschen sammeln"
    MONEY = "Geld verdienen"
    CANNABIS = "Cannabis-Geschäft"
    STORY = "Story-Fortschritt"
    TIME = "Zeit & Ausdauer"
    SPECIAL = "Spezial"
    CHALLENGE = "Herausforderungen"
    HIDDEN = "Versteckt"


@dataclass
class AchievementReward:
    """Belohnung für Achievement"""
    xp: int = 0
    money: float = 0.0
    items: List[str] = None

    def __post_init__(self):
        if self.items is None:
            self.items = []


@dataclass
class Achievement:
    """Achievement-Definition"""
    id: str
    name: str
    description: str
    category: AchievementCategory
    rarity: AchievementRarity
    reward: AchievementReward

    # Fortschritts-Tracking
    requirement_value: int = 1
    hidden: bool = False

    # Steam-kompatibel
    steam_api_name: Optional[str] = None

    def get_display_name(self) -> str:
        """Gibt den Anzeigenamen zurück"""
        rarity_emoji = {
            AchievementRarity.COMMON: "⚪",
            AchievementRarity.RARE: "🔵",
            AchievementRarity.EPIC: "🟣",
            AchievementRarity.LEGENDARY: "🟡",
            AchievementRarity.SECRET: "⭐"
        }
        return f"{rarity_emoji.get(self.rarity, '')} {self.name}"

    def get_full_description(self) -> str:
        """Gibt vollständige Beschreibung mit Belohnung zurück"""
        desc = f"{self.description}\n"
        desc += f"Kategorie: {self.category.value}\n"
        desc += f"Seltenheit: {self.rarity.value}\n"
        desc += f"Belohnung: "

        rewards = []
        if self.reward.xp > 0:
            rewards.append(f"{self.reward.xp} XP")
        if self.reward.money > 0:
            rewards.append(f"€{self.reward.money:.2f}")
        if self.reward.items:
            rewards.append(f"{len(self.reward.items)} Items")

        desc += ", ".join(rewards) if rewards else "Keine"
        return desc


# ==================== ACHIEVEMENT-DEFINITIONEN ====================

ACHIEVEMENTS: Dict[str, Achievement] = {}


def register_achievement(achievement: Achievement):
    """Registriert ein Achievement"""
    ACHIEVEMENTS[achievement.id] = achievement


# ==================== FLASCHEN-SAMMELN ====================

# Anfänger
register_achievement(Achievement(
    id="first_bottle",
    name="Erste Schritte",
    description="Sammle deine erste Flasche",
    category=AchievementCategory.BOTTLE_COLLECTING,
    rarity=AchievementRarity.COMMON,
    reward=AchievementReward(xp=10, money=5.0),
    requirement_value=1,
    steam_api_name="ACH_FIRST_BOTTLE"
))

register_achievement(Achievement(
    id="bottles_10",
    name="Flaschen-Anfänger",
    description="Sammle 10 Flaschen",
    category=AchievementCategory.BOTTLE_COLLECTING,
    rarity=AchievementRarity.COMMON,
    reward=AchievementReward(xp=25, money=10.0),
    requirement_value=10,
    steam_api_name="ACH_BOTTLES_10"
))

register_achievement(Achievement(
    id="bottles_50",
    name="Flaschen-Sammler",
    description="Sammle 50 Flaschen",
    category=AchievementCategory.BOTTLE_COLLECTING,
    rarity=AchievementRarity.COMMON,
    reward=AchievementReward(xp=50, money=25.0),
    requirement_value=50,
    steam_api_name="ACH_BOTTLES_50"
))

register_achievement(Achievement(
    id="bottles_100",
    name="Flaschen-Veteran",
    description="Sammle 100 Flaschen",
    category=AchievementCategory.BOTTLE_COLLECTING,
    rarity=AchievementRarity.RARE,
    reward=AchievementReward(xp=100, money=50.0),
    requirement_value=100,
    steam_api_name="ACH_BOTTLES_100"
))

register_achievement(Achievement(
    id="bottles_500",
    name="Flaschen-Profi",
    description="Sammle 500 Flaschen",
    category=AchievementCategory.BOTTLE_COLLECTING,
    rarity=AchievementRarity.RARE,
    reward=AchievementReward(xp=250, money=100.0),
    requirement_value=500,
    steam_api_name="ACH_BOTTLES_500"
))

register_achievement(Achievement(
    id="bottles_1000",
    name="Flaschen-Meister",
    description="Sammle 1000 Flaschen",
    category=AchievementCategory.BOTTLE_COLLECTING,
    rarity=AchievementRarity.EPIC,
    reward=AchievementReward(xp=500, money=250.0),
    requirement_value=1000,
    steam_api_name="ACH_BOTTLES_1000"
))

register_achievement(Achievement(
    id="bottles_5000",
    name="Flaschen-Legende",
    description="Sammle 5000 Flaschen",
    category=AchievementCategory.BOTTLE_COLLECTING,
    rarity=AchievementRarity.LEGENDARY,
    reward=AchievementReward(xp=1000, money=500.0),
    requirement_value=5000,
    steam_api_name="ACH_BOTTLES_5000"
))

register_achievement(Achievement(
    id="bottles_10000",
    name="Der Flaschen-Gott",
    description="Sammle 10000 Flaschen - Du bist verrückt!",
    category=AchievementCategory.BOTTLE_COLLECTING,
    rarity=AchievementRarity.LEGENDARY,
    reward=AchievementReward(xp=2500, money=1000.0),
    requirement_value=10000,
    steam_api_name="ACH_BOTTLES_10000"
))


# ==================== GELD VERDIENEN ====================

register_achievement(Achievement(
    id="first_euro",
    name="Erste Einnahmen",
    description="Verdiene dein erstes Pfandgeld",
    category=AchievementCategory.MONEY,
    rarity=AchievementRarity.COMMON,
    reward=AchievementReward(xp=10, money=5.0),
    requirement_value=1,
    steam_api_name="ACH_FIRST_EURO"
))

register_achievement(Achievement(
    id="money_100",
    name="Hundert Euro",
    description="Verdiene insgesamt 100€",
    category=AchievementCategory.MONEY,
    rarity=AchievementRarity.COMMON,
    reward=AchievementReward(xp=50, money=25.0),
    requirement_value=100,
    steam_api_name="ACH_MONEY_100"
))

register_achievement(Achievement(
    id="money_1000",
    name="Tausender",
    description="Verdiene insgesamt 1.000€",
    category=AchievementCategory.MONEY,
    rarity=AchievementRarity.RARE,
    reward=AchievementReward(xp=100, money=50.0),
    requirement_value=1000,
    steam_api_name="ACH_MONEY_1000"
))

register_achievement(Achievement(
    id="money_10000",
    name="Zehntausend",
    description="Verdiene insgesamt 10.000€",
    category=AchievementCategory.MONEY,
    rarity=AchievementRarity.EPIC,
    reward=AchievementReward(xp=250, money=100.0),
    requirement_value=10000,
    steam_api_name="ACH_MONEY_10000"
))

register_achievement(Achievement(
    id="money_100000",
    name="Sechsstellig",
    description="Verdiene insgesamt 100.000€",
    category=AchievementCategory.MONEY,
    rarity=AchievementRarity.EPIC,
    reward=AchievementReward(xp=500, money=250.0),
    requirement_value=100000,
    steam_api_name="ACH_MONEY_100000"
))

register_achievement(Achievement(
    id="money_1000000",
    name="Millionär",
    description="Verdiene insgesamt 1.000.000€",
    category=AchievementCategory.MONEY,
    rarity=AchievementRarity.LEGENDARY,
    reward=AchievementReward(xp=2000, money=1000.0),
    requirement_value=1000000,
    steam_api_name="ACH_MONEY_1000000"
))

register_achievement(Achievement(
    id="cash_50000",
    name="Reich",
    description="Besitze 50.000€ gleichzeitig",
    category=AchievementCategory.MONEY,
    rarity=AchievementRarity.EPIC,
    reward=AchievementReward(xp=500, money=500.0),
    requirement_value=50000,
    steam_api_name="ACH_CASH_50000"
))


# ==================== CANNABIS-GESCHÄFT ====================

register_achievement(Achievement(
    id="cannabis_start",
    name="Breaking Bad",
    description="Starte deine Cannabis-Operation",
    category=AchievementCategory.CANNABIS,
    rarity=AchievementRarity.COMMON,
    reward=AchievementReward(xp=50, money=25.0),
    requirement_value=1,
    steam_api_name="ACH_CANNABIS_START"
))

register_achievement(Achievement(
    id="first_plant",
    name="Erster Grow",
    description="Pflanze deine erste Cannabis-Pflanze",
    category=AchievementCategory.CANNABIS,
    rarity=AchievementRarity.COMMON,
    reward=AchievementReward(xp=25, money=10.0),
    requirement_value=1,
    steam_api_name="ACH_FIRST_PLANT"
))

register_achievement(Achievement(
    id="first_harvest",
    name="Erste Ernte",
    description="Ernte deine erste Cannabis-Pflanze",
    category=AchievementCategory.CANNABIS,
    rarity=AchievementRarity.COMMON,
    reward=AchievementReward(xp=50, money=25.0),
    requirement_value=1,
    steam_api_name="ACH_FIRST_HARVEST"
))

register_achievement(Achievement(
    id="first_sale",
    name="Erster Deal",
    description="Verkaufe Cannabis zum ersten Mal",
    category=AchievementCategory.CANNABIS,
    rarity=AchievementRarity.COMMON,
    reward=AchievementReward(xp=75, money=50.0),
    requirement_value=1,
    steam_api_name="ACH_FIRST_SALE"
))

register_achievement(Achievement(
    id="plants_10",
    name="Kleiner Gärtner",
    description="Pflanze 10 Cannabis-Pflanzen",
    category=AchievementCategory.CANNABIS,
    rarity=AchievementRarity.COMMON,
    reward=AchievementReward(xp=100, money=50.0),
    requirement_value=10,
    steam_api_name="ACH_PLANTS_10"
))

register_achievement(Achievement(
    id="plants_50",
    name="Großer Gärtner",
    description="Pflanze 50 Cannabis-Pflanzen",
    category=AchievementCategory.CANNABIS,
    rarity=AchievementRarity.RARE,
    reward=AchievementReward(xp=250, money=100.0),
    requirement_value=50,
    steam_api_name="ACH_PLANTS_50"
))

register_achievement(Achievement(
    id="plants_100",
    name="Meister-Gärtner",
    description="Pflanze 100 Cannabis-Pflanzen",
    category=AchievementCategory.CANNABIS,
    rarity=AchievementRarity.EPIC,
    reward=AchievementReward(xp=500, money=250.0),
    requirement_value=100,
    steam_api_name="ACH_PLANTS_100"
))

register_achievement(Achievement(
    id="harvests_10",
    name="Erntezeit",
    description="Ernte 10 Cannabis-Pflanzen",
    category=AchievementCategory.CANNABIS,
    rarity=AchievementRarity.RARE,
    reward=AchievementReward(xp=200, money=100.0),
    requirement_value=10,
    steam_api_name="ACH_HARVESTS_10"
))

register_achievement(Achievement(
    id="harvests_50",
    name="Ernte-Meister",
    description="Ernte 50 Cannabis-Pflanzen",
    category=AchievementCategory.CANNABIS,
    rarity=AchievementRarity.EPIC,
    reward=AchievementReward(xp=500, money=250.0),
    requirement_value=50,
    steam_api_name="ACH_HARVESTS_50"
))

register_achievement(Achievement(
    id="sales_10",
    name="Kleiner Dealer",
    description="Verkaufe Cannabis 10 Mal",
    category=AchievementCategory.CANNABIS,
    rarity=AchievementRarity.RARE,
    reward=AchievementReward(xp=200, money=100.0),
    requirement_value=10,
    steam_api_name="ACH_SALES_10"
))

register_achievement(Achievement(
    id="sales_50",
    name="Großer Dealer",
    description="Verkaufe Cannabis 50 Mal",
    category=AchievementCategory.CANNABIS,
    rarity=AchievementRarity.EPIC,
    reward=AchievementReward(xp=500, money=250.0),
    requirement_value=50,
    steam_api_name="ACH_SALES_50"
))

register_achievement(Achievement(
    id="sales_100",
    name="Dealer-Legende",
    description="Verkaufe Cannabis 100 Mal",
    category=AchievementCategory.CANNABIS,
    rarity=AchievementRarity.LEGENDARY,
    reward=AchievementReward(xp=1000, money=500.0),
    requirement_value=100,
    steam_api_name="ACH_SALES_100"
))

register_achievement(Achievement(
    id="cannabis_1kg",
    name="Ein Kilo",
    description="Ernte insgesamt 1 Kilogramm Cannabis",
    category=AchievementCategory.CANNABIS,
    rarity=AchievementRarity.EPIC,
    reward=AchievementReward(xp=500, money=250.0),
    requirement_value=1000,  # in Gramm
    steam_api_name="ACH_CANNABIS_1KG"
))

register_achievement(Achievement(
    id="cannabis_10kg",
    name="Zehn Kilo",
    description="Ernte insgesamt 10 Kilogramm Cannabis",
    category=AchievementCategory.CANNABIS,
    rarity=AchievementRarity.LEGENDARY,
    reward=AchievementReward(xp=1500, money=1000.0),
    requirement_value=10000,
    steam_api_name="ACH_CANNABIS_10KG"
))


# ==================== ZEIT & AUSDAUER ====================

register_achievement(Achievement(
    id="days_7",
    name="Eine Woche",
    description="Überlebe 7 Tage",
    category=AchievementCategory.TIME,
    rarity=AchievementRarity.COMMON,
    reward=AchievementReward(xp=50, money=25.0),
    requirement_value=7,
    steam_api_name="ACH_DAYS_7"
))

register_achievement(Achievement(
    id="days_30",
    name="Ein Monat",
    description="Überlebe 30 Tage",
    category=AchievementCategory.TIME,
    rarity=AchievementRarity.RARE,
    reward=AchievementReward(xp=150, money=75.0),
    requirement_value=30,
    steam_api_name="ACH_DAYS_30"
))

register_achievement(Achievement(
    id="days_90",
    name="Ein Quartal",
    description="Überlebe 90 Tage",
    category=AchievementCategory.TIME,
    rarity=AchievementRarity.EPIC,
    reward=AchievementReward(xp=300, money=150.0),
    requirement_value=90,
    steam_api_name="ACH_DAYS_90"
))

register_achievement(Achievement(
    id="days_180",
    name="Ein halbes Jahr",
    description="Überlebe 180 Tage",
    category=AchievementCategory.TIME,
    rarity=AchievementRarity.EPIC,
    reward=AchievementReward(xp=500, money=250.0),
    requirement_value=180,
    steam_api_name="ACH_DAYS_180"
))

register_achievement(Achievement(
    id="days_365",
    name="Ein Jahr",
    description="Überlebe 365 Tage - Respekt!",
    category=AchievementCategory.TIME,
    rarity=AchievementRarity.LEGENDARY,
    reward=AchievementReward(xp=1000, money=500.0),
    requirement_value=365,
    steam_api_name="ACH_DAYS_365"
))


# ==================== HERAUSFORDERUNGEN ====================

register_achievement(Achievement(
    id="challenge_no_cannabis",
    name="Der ehrliche Weg",
    description="Verdiene 10.000€ nur mit Flaschen",
    category=AchievementCategory.CHALLENGE,
    rarity=AchievementRarity.EPIC,
    reward=AchievementReward(xp=500, money=500.0),
    requirement_value=10000,
    steam_api_name="ACH_CHALLENGE_NO_CANNABIS"
))

register_achievement(Achievement(
    id="challenge_fast_money",
    name="Schnelles Geld",
    description="Verdiene 1.000€ in den ersten 7 Tagen",
    category=AchievementCategory.CHALLENGE,
    rarity=AchievementRarity.RARE,
    reward=AchievementReward(xp=250, money=250.0),
    requirement_value=1,
    steam_api_name="ACH_CHALLENGE_FAST_MONEY"
))

register_achievement(Achievement(
    id="challenge_perfect_plant",
    name="Perfekte Pflanze",
    description="Ernte eine Pflanze mit 100% Gesundheit",
    category=AchievementCategory.CHALLENGE,
    rarity=AchievementRarity.RARE,
    reward=AchievementReward(xp=200, money=100.0),
    requirement_value=1,
    steam_api_name="ACH_CHALLENGE_PERFECT_PLANT"
))

register_achievement(Achievement(
    id="challenge_no_arrests",
    name="Vorsichtig",
    description="Überlebe 100 Tage ohne Verhaftung",
    category=AchievementCategory.CHALLENGE,
    rarity=AchievementRarity.EPIC,
    reward=AchievementReward(xp=500, money=500.0),
    requirement_value=100,
    steam_api_name="ACH_CHALLENGE_NO_ARRESTS"
))

register_achievement(Achievement(
    id="challenge_all_strains",
    name="Sortenvielfalt",
    description="Pflanze alle Cannabis-Sorten mindestens einmal",
    category=AchievementCategory.CHALLENGE,
    rarity=AchievementRarity.EPIC,
    reward=AchievementReward(xp=500, money=500.0),
    requirement_value=1,
    steam_api_name="ACH_CHALLENGE_ALL_STRAINS"
))


# ==================== SPEZIAL & VERSTECKT ====================

register_achievement(Achievement(
    id="secret_festival_jackpot",
    name="Festival-Jackpot",
    description="Finde 50+ Flaschen auf einem Festival",
    category=AchievementCategory.SPECIAL,
    rarity=AchievementRarity.SECRET,
    reward=AchievementReward(xp=200, money=200.0),
    requirement_value=50,
    hidden=True,
    steam_api_name="ACH_SECRET_FESTIVAL"
))

register_achievement(Achievement(
    id="secret_from_zero",
    name="Vom Tellerwäscher zum Millionär",
    description="Starte mit 0€ und verdiene 1.000.000€",
    category=AchievementCategory.SPECIAL,
    rarity=AchievementRarity.SECRET,
    reward=AchievementReward(xp=2000, money=2000.0),
    requirement_value=1,
    hidden=True,
    steam_api_name="ACH_SECRET_FROM_ZERO"
))

register_achievement(Achievement(
    id="secret_police_escape",
    name="Houdini",
    description="Entkomme 10 Mal der Polizei",
    category=AchievementCategory.SPECIAL,
    rarity=AchievementRarity.SECRET,
    reward=AchievementReward(xp=500, money=500.0),
    requirement_value=10,
    hidden=True,
    steam_api_name="ACH_SECRET_POLICE_ESCAPE"
))

register_achievement(Achievement(
    id="secret_all_locations",
    name="Flaschen-Entdecker",
    description="Sammle an allen Locations mindestens 10 Flaschen",
    category=AchievementCategory.SPECIAL,
    rarity=AchievementRarity.SECRET,
    reward=AchievementReward(xp=300, money=300.0),
    requirement_value=1,
    hidden=True,
    steam_api_name="ACH_SECRET_ALL_LOCATIONS"
))

register_achievement(Achievement(
    id="secret_full_inventory",
    name="Hoarder",
    description="Fülle dein Inventar 100 Mal komplett",
    category=AchievementCategory.SPECIAL,
    rarity=AchievementRarity.SECRET,
    reward=AchievementReward(xp=500, money=500.0),
    requirement_value=100,
    hidden=True,
    steam_api_name="ACH_SECRET_FULL_INVENTORY"
))

register_achievement(Achievement(
    id="secret_all_upgrades",
    name="Vollständig Aufgerüstet",
    description="Kaufe alle Upgrades im Spiel",
    category=AchievementCategory.SPECIAL,
    rarity=AchievementRarity.SECRET,
    reward=AchievementReward(xp=1000, money=1000.0),
    requirement_value=1,
    hidden=True,
    steam_api_name="ACH_SECRET_ALL_UPGRADES"
))

register_achievement(Achievement(
    id="secret_negotiation_master",
    name="Verhandlungsmeister",
    description="Schließe 50 Deals über dem Basispreis ab",
    category=AchievementCategory.SPECIAL,
    rarity=AchievementRarity.SECRET,
    reward=AchievementReward(xp=500, money=500.0),
    requirement_value=50,
    hidden=True,
    steam_api_name="ACH_SECRET_NEGOTIATION"
))

register_achievement(Achievement(
    id="secret_speedrun",
    name="Speedrunner",
    description="Verdiene 100.000€ in unter 30 Tagen",
    category=AchievementCategory.SPECIAL,
    rarity=AchievementRarity.SECRET,
    reward=AchievementReward(xp=1000, money=1000.0),
    requirement_value=1,
    hidden=True,
    steam_api_name="ACH_SECRET_SPEEDRUN"
))

register_achievement(Achievement(
    id="secret_420",
    name="420",
    description="Besitze exakt 420g Cannabis",
    category=AchievementCategory.SPECIAL,
    rarity=AchievementRarity.SECRET,
    reward=AchievementReward(xp=420, money=420.0),
    requirement_value=1,
    hidden=True,
    steam_api_name="ACH_SECRET_420"
))

register_achievement(Achievement(
    id="secret_never_sleep",
    name="Schlaflos",
    description="Spiele 10 Tage ohne zu schlafen",
    category=AchievementCategory.SPECIAL,
    rarity=AchievementRarity.SECRET,
    reward=AchievementReward(xp=500, money=500.0),
    requirement_value=10,
    hidden=True,
    steam_api_name="ACH_SECRET_NEVER_SLEEP"
))


# ==================== STORY-ACHIEVEMENTS ====================

register_achievement(Achievement(
    id="story_good_ending",
    name="Das gute Ende",
    description="Erreiche das gute Ende",
    category=AchievementCategory.STORY,
    rarity=AchievementRarity.EPIC,
    reward=AchievementReward(xp=1000, money=1000.0),
    requirement_value=1,
    steam_api_name="ACH_STORY_GOOD"
))

register_achievement(Achievement(
    id="story_bad_ending",
    name="Das schlechte Ende",
    description="Erreiche das schlechte Ende",
    category=AchievementCategory.STORY,
    rarity=AchievementRarity.EPIC,
    reward=AchievementReward(xp=1000, money=0.0),
    requirement_value=1,
    steam_api_name="ACH_STORY_BAD"
))

register_achievement(Achievement(
    id="story_neutral_ending",
    name="Das neutrale Ende",
    description="Erreiche das neutrale Ende",
    category=AchievementCategory.STORY,
    rarity=AchievementRarity.EPIC,
    reward=AchievementReward(xp=1000, money=500.0),
    requirement_value=1,
    steam_api_name="ACH_STORY_NEUTRAL"
))

register_achievement(Achievement(
    id="story_all_endings",
    name="Alle Wege",
    description="Erreiche alle Enden mindestens einmal",
    category=AchievementCategory.STORY,
    rarity=AchievementRarity.LEGENDARY,
    reward=AchievementReward(xp=2500, money=2500.0),
    requirement_value=1,
    steam_api_name="ACH_STORY_ALL_ENDINGS"
))


# ==================== WEITERE ACHIEVEMENTS ====================

register_achievement(Achievement(
    id="social_trust_100",
    name="Vertrauenswürdig",
    description="Erreiche 100% Vertrauen bei einem Kunden",
    category=AchievementCategory.CANNABIS,
    rarity=AchievementRarity.RARE,
    reward=AchievementReward(xp=200, money=200.0),
    requirement_value=1,
    steam_api_name="ACH_TRUST_100"
))

register_achievement(Achievement(
    id="social_all_customers",
    name="Netzwerker",
    description="Verkaufe an alle verfügbaren Kunden",
    category=AchievementCategory.CANNABIS,
    rarity=AchievementRarity.EPIC,
    reward=AchievementReward(xp=500, money=500.0),
    requirement_value=1,
    steam_api_name="ACH_ALL_CUSTOMERS"
))

register_achievement(Achievement(
    id="upgrade_max_space",
    name="Grow-Imperium",
    description="Kaufe den größten Grow-Space",
    category=AchievementCategory.CANNABIS,
    rarity=AchievementRarity.RARE,
    reward=AchievementReward(xp=300, money=300.0),
    requirement_value=1,
    steam_api_name="ACH_MAX_SPACE"
))

register_achievement(Achievement(
    id="survival_arrest",
    name="Gesetzesbrecher",
    description="Lass dich verhaften",
    category=AchievementCategory.SPECIAL,
    rarity=AchievementRarity.COMMON,
    reward=AchievementReward(xp=50, money=0.0),
    requirement_value=1,
    steam_api_name="ACH_ARREST"
))

register_achievement(Achievement(
    id="survival_raid",
    name="Durchsucht",
    description="Überlebe eine Razzia",
    category=AchievementCategory.SPECIAL,
    rarity=AchievementRarity.RARE,
    reward=AchievementReward(xp=200, money=100.0),
    requirement_value=1,
    steam_api_name="ACH_RAID"
))


# ==================== HILFSFUNKTIONEN ====================

def get_achievement(achievement_id: str) -> Optional[Achievement]:
    """Gibt ein Achievement anhand der ID zurück"""
    return ACHIEVEMENTS.get(achievement_id)


def get_all_achievements() -> Dict[str, Achievement]:
    """Gibt alle Achievements zurück"""
    return ACHIEVEMENTS


def get_achievements_by_category(category: AchievementCategory) -> List[Achievement]:
    """Gibt alle Achievements einer Kategorie zurück"""
    return [ach for ach in ACHIEVEMENTS.values() if ach.category == category]


def get_achievements_by_rarity(rarity: AchievementRarity) -> List[Achievement]:
    """Gibt alle Achievements einer Seltenheit zurück"""
    return [ach for ach in ACHIEVEMENTS.values() if ach.rarity == rarity]


def get_visible_achievements() -> List[Achievement]:
    """Gibt alle sichtbaren (nicht versteckten) Achievements zurück"""
    return [ach for ach in ACHIEVEMENTS.values() if not ach.hidden]


def get_hidden_achievements() -> List[Achievement]:
    """Gibt alle versteckten Achievements zurück"""
    return [ach for ach in ACHIEVEMENTS.values() if ach.hidden]


# Statistik
print(f"✓ {len(ACHIEVEMENTS)} Achievements geladen!")
print(f"  - Common: {len(get_achievements_by_rarity(AchievementRarity.COMMON))}")
print(f"  - Rare: {len(get_achievements_by_rarity(AchievementRarity.RARE))}")
print(f"  - Epic: {len(get_achievements_by_rarity(AchievementRarity.EPIC))}")
print(f"  - Legendary: {len(get_achievements_by_rarity(AchievementRarity.LEGENDARY))}")
print(f"  - Secret: {len(get_achievements_by_rarity(AchievementRarity.SECRET))}")
