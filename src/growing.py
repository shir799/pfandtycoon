"""
Cannabis-Anbau-Mechanik für Pfandtycoon
"""
from dataclasses import dataclass
from typing import List, Optional
import random
from datetime import datetime, timedelta
from strains import Strain, QualityLevel, CannabisProduct


@dataclass
class GrowEquipment:
    """Anbau-Ausrüstung"""
    name: str
    price: float
    quality_bonus: float  # Bonus auf Qualitäts-Score
    yield_bonus: float  # Multiplikator für Ertrag
    smell_reduction: float  # Reduziert Geruch (0.0-1.0)
    description: str


class EquipmentShop:
    """Shop für Anbau-Ausrüstung"""

    EQUIPMENT = {
        "basic_lights": GrowEquipment(
            name="Einfache LED-Lampen",
            price=200.0,
            quality_bonus=5.0,
            yield_bonus=1.0,
            smell_reduction=0.0,
            description="Grundlegende Beleuchtung"
        ),
        "premium_lights": GrowEquipment(
            name="Premium LED-System",
            price=800.0,
            quality_bonus=15.0,
            yield_bonus=1.2,
            smell_reduction=0.0,
            description="Hochwertige Beleuchtung für bessere Erträge"
        ),
        "carbon_filter": GrowEquipment(
            name="Aktivkohlefilter",
            price=300.0,
            quality_bonus=0.0,
            yield_bonus=1.0,
            smell_reduction=0.5,
            description="Reduziert Geruch um 50%"
        ),
        "premium_filter": GrowEquipment(
            name="Premium Luftfilter-System",
            price=1000.0,
            quality_bonus=5.0,
            yield_bonus=1.0,
            smell_reduction=0.8,
            description="Reduziert Geruch um 80% und verbessert Luftqualität"
        ),
        "nutrients_basic": GrowEquipment(
            name="Basis-Nährstoffe",
            price=100.0,
            quality_bonus=10.0,
            yield_bonus=1.1,
            smell_reduction=0.0,
            description="Grundlegende Nährstoffe für gesundes Wachstum"
        ),
        "nutrients_premium": GrowEquipment(
            name="Premium-Nährstoffe",
            price=400.0,
            quality_bonus=25.0,
            yield_bonus=1.3,
            smell_reduction=0.0,
            description="Hochwertige Nährstoffe für maximale Qualität"
        ),
        "ventilation": GrowEquipment(
            name="Belüftungs-System",
            price=500.0,
            quality_bonus=10.0,
            yield_bonus=1.15,
            smell_reduction=0.3,
            description="Verbessert Luftzirkulation und reduziert Geruch"
        ),
        "humidity_control": GrowEquipment(
            name="Luftfeuchtigkeits-Kontrolle",
            price=600.0,
            quality_bonus=15.0,
            yield_bonus=1.2,
            smell_reduction=0.1,
            description="Optimale Luftfeuchtigkeit für beste Ergebnisse"
        ),
        "grow_tent": GrowEquipment(
            name="Grow-Zelt (groß)",
            price=1500.0,
            quality_bonus=20.0,
            yield_bonus=1.5,
            smell_reduction=0.4,
            description="Professionelles Zelt - mehr Pflanzen möglich!"
        )
    }


class GrowSpace:
    """Anbau-Raum/-Fläche"""

    def __init__(self, name: str, max_plants: int):
        self.name = name
        self.max_plants = max_plants
        self.plants: List['Plant'] = []
        self.equipment: List[GrowEquipment] = []

    def can_add_plant(self) -> bool:
        """Prüfe ob noch Platz für Pflanzen ist"""
        return len(self.plants) < self.max_plants

    def add_plant(self, plant: 'Plant') -> bool:
        """Füge Pflanze hinzu"""
        if self.can_add_plant():
            self.plants.append(plant)
            return True
        return False

    def remove_plant(self, plant: 'Plant'):
        """Entferne Pflanze"""
        if plant in self.plants:
            self.plants.remove(plant)

    def add_equipment(self, equipment: GrowEquipment):
        """Füge Ausrüstung hinzu"""
        self.equipment.append(equipment)

    def get_total_quality_bonus(self) -> float:
        """Berechne Gesamt-Qualitätsbonus"""
        return sum(eq.quality_bonus for eq in self.equipment)

    def get_total_yield_bonus(self) -> float:
        """Berechne Gesamt-Ertragsbonus"""
        bonus = 1.0
        for eq in self.equipment:
            bonus *= eq.yield_bonus
        return bonus

    def get_total_smell_reduction(self) -> float:
        """Berechne Gesamt-Geruchsreduzierung"""
        # Mehrere Filter addieren sich, aber max 0.95
        reduction = sum(eq.smell_reduction for eq in self.equipment)
        return min(reduction, 0.95)

    def get_max_plants_with_equipment(self) -> int:
        """Berechne maximale Pflanzenanzahl mit Ausrüstung"""
        base_max = self.max_plants
        # Grow-Zelt erhöht Kapazität
        for eq in self.equipment:
            if "Zelt" in eq.name:
                base_max += 6
        return base_max

    def update_all_plants(self, days: int = 1):
        """Update alle Pflanzen"""
        for plant in self.plants[:]:  # Copy to avoid modification during iteration
            plant.grow(days)


class PlantStage:
    """Wachstumsstadien einer Pflanze"""
    SEED = "Samen"
    SEEDLING = "Keimling"
    VEGETATIVE = "Wachstumsphase"
    FLOWERING = "Blütephase"
    READY = "Erntereif"


class Plant:
    """Eine Cannabis-Pflanze"""

    def __init__(self, strain: Strain, grow_space: GrowSpace):
        self.strain = strain
        self.grow_space = grow_space
        self.age = 0  # Tage
        self.health = 100.0
        self.stage = PlantStage.SEED
        self.watered_today = False
        self.fed_today = False
        self.plant_date = datetime.now()
        self.harvest_ready = False

        # Zufälliger Faktor für diese spezifische Pflanze
        self.genetic_quality = random.uniform(0.8, 1.2)

    def get_stage(self) -> str:
        """Bestimme aktuelles Wachstumsstadium"""
        if self.harvest_ready:
            return PlantStage.READY
        elif self.age < 2:
            return PlantStage.SEED
        elif self.age < 7:
            return PlantStage.SEEDLING
        elif self.age < self.strain.grow_time // 2:
            return PlantStage.VEGETATIVE
        else:
            return PlantStage.FLOWERING

    def grow(self, days: int = 1):
        """Lasse Pflanze wachsen"""
        for _ in range(days):
            self.age += 1
            self.stage = self.get_stage()

            # Gesundheit verschlechtert sich ohne Pflege
            if not self.watered_today:
                self.health -= random.uniform(5, 10)
            if not self.fed_today:
                self.health -= random.uniform(2, 5)

            # Zufällige Events
            if random.random() < 0.05:  # 5% Chance
                self._random_event()

            # Reset tägliche Pflege
            self.watered_today = False
            self.fed_today = False

            # Prüfe ob erntereif
            if self.age >= self.strain.grow_time:
                self.harvest_ready = True

            # Gesundheit kann nicht unter 0 fallen
            self.health = max(0, min(100, self.health))

    def water(self):
        """Pflanze gießen"""
        if not self.watered_today:
            self.watered_today = True
            self.health += random.uniform(1, 3)
            self.health = min(100, self.health)
            return True
        return False

    def feed(self):
        """Pflanze düngen"""
        if not self.fed_today:
            self.fed_today = True
            self.health += random.uniform(2, 5)
            self.health = min(100, self.health)
            return True
        return False

    def _random_event(self):
        """Zufälliges Event (meist negativ)"""
        events = [
            ("Schädlingsbefall!", -15),
            ("Nährstoffmangel!", -10),
            ("Überwässerung!", -8),
            ("Hitzestress!", -12),
            ("Pilzbefall!", -20),
            ("Perfekte Bedingungen!", 10),  # Selten positiv
        ]
        event, health_change = random.choice(events)
        self.health += health_change
        return event

    def harvest(self) -> Optional[CannabisProduct]:
        """Ernte die Pflanze"""
        if not self.harvest_ready:
            return None

        # Berechne Qualitäts-Score
        quality_score = self._calculate_quality_score()

        # Berechne Ertrag
        base_yield = self.strain.yield_per_plant
        yield_bonus = self.grow_space.get_total_yield_bonus()
        health_factor = self.health / 100.0

        final_yield = base_yield * yield_bonus * health_factor * self.genetic_quality

        # Erstelle Produkt
        quality = QualityLevel.get_quality_from_score(quality_score)
        product = CannabisProduct(self.strain, quality, final_yield)

        return product

    def _calculate_quality_score(self) -> float:
        """Berechne Qualitäts-Score (0-100)"""
        # Basis-Score von Gesundheit
        score = self.health

        # Bonus von Ausrüstung
        score += self.grow_space.get_total_quality_bonus()

        # Genetischer Faktor
        score *= self.genetic_quality

        # Schwierigkeitsgrad der Sorte (schwierigere Sorten können höhere Qualität erreichen)
        difficulty_bonus = (self.strain.difficulty - 1) * 5
        score += difficulty_bonus

        # Ob optimal lange gewachsen (nicht zu früh/spät geerntet)
        optimal_harvest_time = self.strain.grow_time
        time_difference = abs(self.age - optimal_harvest_time)
        if time_difference <= 1:
            score += 10
        elif time_difference <= 3:
            score += 5
        else:
            score -= time_difference * 2

        return max(0, min(100, score))

    def get_status(self) -> str:
        """Status-String der Pflanze"""
        return (
            f"{self.strain.name} - {self.stage}\n"
            f"Alter: {self.age} Tage (Ernte bei {self.strain.grow_time})\n"
            f"Gesundheit: {self.health:.1f}%\n"
            f"Gegossen heute: {'Ja' if self.watered_today else 'Nein'}\n"
            f"Gedüngt heute: {'Ja' if self.fed_today else 'Nein'}\n"
            f"{'ERNTEREIF!' if self.harvest_ready else ''}"
        )

    def is_alive(self) -> bool:
        """Prüfe ob Pflanze noch lebt"""
        return self.health > 0


class GrowingManager:
    """Manager für alle Anbau-Operationen"""

    def __init__(self):
        self.grow_spaces: List[GrowSpace] = []
        self.inventory: List[CannabisProduct] = []
        self.seeds: dict = {}  # strain_id -> anzahl

    def add_grow_space(self, space: GrowSpace):
        """Füge Anbau-Raum hinzu"""
        self.grow_spaces.append(space)

    def plant_seed(self, strain: Strain, grow_space: GrowSpace) -> Optional[Plant]:
        """Pflanze einen Samen"""
        strain_id = self._get_strain_id(strain)

        if self.seeds.get(strain_id, 0) <= 0:
            return None

        if not grow_space.can_add_plant():
            return None

        plant = Plant(strain, grow_space)
        grow_space.add_plant(plant)
        self.seeds[strain_id] -= 1

        return plant

    def _get_strain_id(self, strain: Strain) -> str:
        """Hole Strain ID (Name ohne Leerzeichen)"""
        return strain.name.replace(" ", "_")

    def add_seeds(self, strain: Strain, amount: int = 1):
        """Füge Samen hinzu"""
        strain_id = self._get_strain_id(strain)
        self.seeds[strain_id] = self.seeds.get(strain_id, 0) + amount

    def get_seed_count(self, strain: Strain) -> int:
        """Hole Anzahl Samen für Sorte"""
        strain_id = self._get_strain_id(strain)
        return self.seeds.get(strain_id, 0)

    def harvest_plant(self, plant: Plant) -> Optional[CannabisProduct]:
        """Ernte eine Pflanze"""
        product = plant.harvest()
        if product:
            self.inventory.append(product)
            plant.grow_space.remove_plant(plant)
        return product

    def update_all_plants(self, days: int = 1):
        """Update alle Pflanzen in allen Räumen"""
        for space in self.grow_spaces:
            space.update_all_plants(days)

        # Entferne tote Pflanzen
        for space in self.grow_spaces:
            for plant in space.plants[:]:
                if not plant.is_alive():
                    space.remove_plant(plant)

    def get_all_plants(self) -> List[Plant]:
        """Hole alle Pflanzen"""
        plants = []
        for space in self.grow_spaces:
            plants.extend(space.plants)
        return plants

    def get_total_smell_level(self) -> float:
        """Berechne Gesamt-Geruchslevel (für Polizei-Risiko)"""
        total_smell = 0.0

        for space in self.grow_spaces:
            for plant in space.plants:
                # Pflanzen im Blütestadium riechen am meisten
                if plant.stage == PlantStage.FLOWERING or plant.stage == PlantStage.READY:
                    plant_smell = plant.strain.smell_intensity * 2.0
                else:
                    plant_smell = plant.strain.smell_intensity * 0.5

                # Reduziere durch Ausrüstung
                reduction = space.get_total_smell_reduction()
                plant_smell *= (1.0 - reduction)

                total_smell += plant_smell

        return total_smell
