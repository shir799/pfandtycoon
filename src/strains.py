"""
Cannabis-Sorten und Qualitätssystem für Pfandtycoon
"""
from dataclasses import dataclass
from typing import Dict
import random


@dataclass
class Strain:
    """Eine Cannabis-Sorte mit ihren Eigenschaften"""
    name: str
    base_price: float  # Preis pro Gramm
    grow_time: int  # Tage bis zur Ernte
    yield_per_plant: float  # Gramm pro Pflanze
    difficulty: int  # 1-5, höher = schwieriger
    smell_intensity: int  # 1-5, höher = mehr Geruch (mehr Polizei-Risiko)
    thc_content: float  # THC-Gehalt in %
    description: str
    seed_price: float  # Preis pro Samen


class QualityLevel:
    """Qualitätsstufen für Cannabis"""
    SCHWACH = "Schwach"
    MITTEL = "Mittel"
    GUT = "Gut"
    SEHR_GUT = "Sehr Gut"
    PREMIUM = "Premium"

    QUALITY_MULTIPLIERS = {
        SCHWACH: 0.6,
        MITTEL: 0.8,
        GUT: 1.0,
        SEHR_GUT: 1.3,
        PREMIUM: 1.7
    }

    @staticmethod
    def get_quality_from_score(score: float) -> str:
        """Bestimme Qualitätsstufe basierend auf Score (0-100)"""
        if score >= 90:
            return QualityLevel.PREMIUM
        elif score >= 75:
            return QualityLevel.SEHR_GUT
        elif score >= 60:
            return QualityLevel.GUT
        elif score >= 40:
            return QualityLevel.MITTEL
        else:
            return QualityLevel.SCHWACH

    @staticmethod
    def get_multiplier(quality: str) -> float:
        """Hole Preis-Multiplikator für Qualitätsstufe"""
        return QualityLevel.QUALITY_MULTIPLIERS.get(quality, 1.0)


class StrainDatabase:
    """Datenbank aller verfügbaren Cannabis-Sorten"""

    STRAINS: Dict[str, Strain] = {
        "Northern_Lights": Strain(
            name="Northern Lights",
            base_price=12.0,
            grow_time=8,
            yield_per_plant=450.0,
            difficulty=2,
            smell_intensity=2,
            thc_content=18.0,
            description="Klassische Indica-Sorte, perfekt für Anfänger",
            seed_price=50.0
        ),
        "White_Widow": Strain(
            name="White Widow",
            base_price=15.0,
            grow_time=9,
            yield_per_plant=500.0,
            difficulty=2,
            smell_intensity=3,
            thc_content=20.0,
            description="Beliebte Hybrid-Sorte mit gutem Ertrag",
            seed_price=75.0
        ),
        "Sour_Diesel": Strain(
            name="Sour Diesel",
            base_price=18.0,
            grow_time=10,
            yield_per_plant=550.0,
            difficulty=3,
            smell_intensity=5,
            thc_content=22.0,
            description="Starke Sativa mit intensivem Geruch - hohes Risiko!",
            seed_price=100.0
        ),
        "OG_Kush": Strain(
            name="OG Kush",
            base_price=20.0,
            grow_time=9,
            yield_per_plant=475.0,
            difficulty=3,
            smell_intensity=4,
            thc_content=24.0,
            description="Premium-Sorte mit hoher Nachfrage",
            seed_price=120.0
        ),
        "Blue_Dream": Strain(
            name="Blue Dream",
            base_price=16.0,
            grow_time=9,
            yield_per_plant=525.0,
            difficulty=2,
            smell_intensity=3,
            thc_content=19.0,
            description="Ausgewogene Hybrid-Sorte, sehr beliebt",
            seed_price=85.0
        ),
        "Gorilla_Glue": Strain(
            name="Gorilla Glue",
            base_price=22.0,
            grow_time=10,
            yield_per_plant=600.0,
            difficulty=4,
            smell_intensity=4,
            thc_content=26.0,
            description="Extrem potent, für erfahrene Grower",
            seed_price=150.0
        ),
        "Girl_Scout_Cookies": Strain(
            name="Girl Scout Cookies",
            base_price=19.0,
            grow_time=10,
            yield_per_plant=500.0,
            difficulty=3,
            smell_intensity=3,
            thc_content=23.0,
            description="Süßer Geschmack, hohe Qualität",
            seed_price=110.0
        ),
        "Amnesia_Haze": Strain(
            name="Amnesia Haze",
            base_price=21.0,
            grow_time=11,
            yield_per_plant=650.0,
            difficulty=4,
            smell_intensity=5,
            thc_content=25.0,
            description="Legendäre Sativa - lange Blütezeit, hoher Ertrag",
            seed_price=140.0
        ),
        "AK-47": Strain(
            name="AK-47",
            base_price=17.0,
            grow_time=8,
            yield_per_plant=500.0,
            difficulty=2,
            smell_intensity=3,
            thc_content=21.0,
            description="Schnelle Blüte, zuverlässig",
            seed_price=90.0
        ),
        "Skunk_#1": Strain(
            name="Skunk #1",
            base_price=14.0,
            grow_time=8,
            yield_per_plant=425.0,
            difficulty=1,
            smell_intensity=5,
            thc_content=17.0,
            description="Alte Schule - einfach anzubauen, aber sehr riechend!",
            seed_price=60.0
        )
    }

    @staticmethod
    def get_strain(strain_id: str) -> Strain:
        """Hole eine Sorte nach ID"""
        return StrainDatabase.STRAINS.get(strain_id)

    @staticmethod
    def get_all_strains() -> Dict[str, Strain]:
        """Hole alle verfügbaren Sorten"""
        return StrainDatabase.STRAINS

    @staticmethod
    def get_starter_strains() -> Dict[str, Strain]:
        """Hole Anfänger-freundliche Sorten"""
        return {
            k: v for k, v in StrainDatabase.STRAINS.items()
            if v.difficulty <= 2
        }


class CannabisProduct:
    """Ein fertiges Cannabis-Produkt zum Verkaufen"""

    def __init__(self, strain: Strain, quality: str, amount: float):
        self.strain = strain
        self.quality = quality
        self.amount = amount  # Gramm
        self.quality_multiplier = QualityLevel.get_multiplier(quality)

    def get_value(self) -> float:
        """Berechne Gesamtwert des Produkts"""
        base_value = self.strain.base_price * self.amount
        return base_value * self.quality_multiplier

    def get_price_per_gram(self) -> float:
        """Berechne Preis pro Gramm"""
        return self.strain.base_price * self.quality_multiplier

    def __str__(self) -> str:
        return f"{self.amount:.1f}g {self.quality} {self.strain.name}"

    def get_description(self) -> str:
        """Detaillierte Beschreibung"""
        return (
            f"{self.amount:.1f}g {self.quality} {self.strain.name}\n"
            f"THC: {self.strain.thc_content}%\n"
            f"Wert: €{self.get_value():.2f} (€{self.get_price_per_gram():.2f}/g)"
        )
