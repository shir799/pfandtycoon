"""
Polizei- und Risiko-System für Pfandtycoon
"""
import random
from typing import Tuple, Optional
from dataclasses import dataclass


@dataclass
class StealthUpgrade:
    """Stealth/Tarnung-Upgrades"""
    name: str
    price: float
    heat_reduction: float  # Reduziert Polizei-Aufmerksamkeit
    description: str


class StealthShop:
    """Shop für Tarnung und Stealth"""

    UPGRADES = {
        "fake_business": StealthUpgrade(
            name="Tarn-Geschäft",
            price=2000.0,
            heat_reduction=0.3,
            description="Tarnt deine Operation als legales Geschäft"
        ),
        "security_system": StealthUpgrade(
            name="Sicherheitssystem",
            price=1500.0,
            heat_reduction=0.2,
            description="Warnt dich vor Polizei-Besuchen"
        ),
        "soundproofing": StealthUpgrade(
            name="Schallisolierung",
            price=1000.0,
            heat_reduction=0.15,
            description="Reduziert verdächtige Geräusche"
        ),
        "window_blocking": StealthUpgrade(
            name="Fenster-Verdunkelung",
            price=500.0,
            heat_reduction=0.1,
            description="Verhindert, dass Licht nach außen dringt"
        ),
        "false_walls": StealthUpgrade(
            name="Geheimfach/Falsche Wände",
            price=3000.0,
            heat_reduction=0.4,
            description="Versteckt deine Operation komplett"
        ),
        "legal_consultant": StealthUpgrade(
            name="Rechtsberater",
            price=5000.0,
            heat_reduction=0.25,
            description="Reduziert Strafen bei Verhaftung"
        )
    }


class HeatLevel:
    """Polizei-Aufmerksamkeitslevel"""
    NONE = "Keine Aufmerksamkeit"
    LOW = "Niedrig"
    MEDIUM = "Mittel"
    HIGH = "Hoch"
    VERY_HIGH = "Sehr Hoch"
    CRITICAL = "KRITISCH"

    @staticmethod
    def get_level_from_heat(heat: float) -> str:
        """Bestimme Level basierend auf Heat-Wert"""
        if heat >= 90:
            return HeatLevel.CRITICAL
        elif heat >= 70:
            return HeatLevel.VERY_HIGH
        elif heat >= 50:
            return HeatLevel.HIGH
        elif heat >= 30:
            return HeatLevel.MEDIUM
        elif heat >= 10:
            return HeatLevel.LOW
        else:
            return HeatLevel.NONE


class PoliceEvent:
    """Ein Polizei-Event"""

    def __init__(self, event_type: str, severity: int, description: str):
        self.event_type = event_type
        self.severity = severity  # 1-5
        self.description = description


class PoliceSystem:
    """Polizei- und Risiko-Management"""

    def __init__(self):
        self.heat = 0.0  # Aktueller Heat-Level (0-100)
        self.suspicion = 0.0  # Verdacht (baut sich langsam ab)
        self.stealth_upgrades: list = []
        self.warnings_received = 0
        self.times_arrested = 0
        self.last_raid_day = -999

    def add_stealth_upgrade(self, upgrade: StealthUpgrade):
        """Füge Stealth-Upgrade hinzu"""
        self.stealth_upgrades.append(upgrade)

    def get_total_heat_reduction(self) -> float:
        """Berechne totale Heat-Reduzierung"""
        reduction = sum(u.heat_reduction for u in self.stealth_upgrades)
        return min(0.85, reduction)  # Max 85% Reduzierung

    def increase_heat(self, amount: float, reason: str = ""):
        """Erhöhe Heat-Level"""
        # Reduziere durch Stealth-Upgrades
        reduction = self.get_total_heat_reduction()
        actual_increase = amount * (1.0 - reduction)

        self.heat += actual_increase
        self.heat = min(100, self.heat)

        if amount > 10:
            self.suspicion += actual_increase * 0.5

    def decrease_heat(self, amount: float):
        """Verringere Heat-Level (mit der Zeit)"""
        self.heat -= amount
        self.heat = max(0, self.heat)

    def natural_heat_decay(self):
        """Natürlicher Heat-Abbau pro Tag"""
        # Heat baut sich langsam ab
        decay_rate = 2.0
        if self.heat > 50:
            decay_rate = 1.0  # Langsamer bei hohem Heat
        self.decrease_heat(decay_rate)

        # Suspicion baut sich auch ab
        self.suspicion *= 0.95
        self.suspicion = max(0, self.suspicion)

    def calculate_raid_chance(self, current_day: int) -> float:
        """Berechne Raid-Wahrscheinlichkeit"""
        base_chance = 0.0

        # Heat beeinflusst Chance
        if self.heat >= 90:
            base_chance = 0.15  # 15% pro Tag bei kritischem Heat
        elif self.heat >= 70:
            base_chance = 0.08
        elif self.heat >= 50:
            base_chance = 0.04
        elif self.heat >= 30:
            base_chance = 0.02
        elif self.heat >= 10:
            base_chance = 0.005

        # Suspicion erhöht auch Chance
        base_chance += self.suspicion / 1000.0

        # Kein Raid kurz nach letztem Raid
        days_since_raid = current_day - self.last_raid_day
        if days_since_raid < 10:
            base_chance *= 0.1

        return min(0.25, base_chance)  # Max 25% Chance

    def check_for_raid(self, current_day: int) -> Tuple[bool, Optional[PoliceEvent]]:
        """Prüfe ob ein Raid stattfindet"""
        chance = self.calculate_raid_chance(current_day)

        if random.random() < chance:
            self.last_raid_day = current_day
            severity = self._determine_raid_severity()
            event = self._generate_raid_event(severity)
            return True, event

        # Kleinere Events auch möglich
        if self.heat >= 40 and random.random() < 0.05:
            event = self._generate_minor_event()
            return False, event

        return False, None

    def _determine_raid_severity(self) -> int:
        """Bestimme Schweregrad des Raids"""
        if self.heat >= 80:
            return random.randint(4, 5)
        elif self.heat >= 60:
            return random.randint(3, 4)
        elif self.heat >= 40:
            return random.randint(2, 3)
        else:
            return random.randint(1, 2)

    def _generate_raid_event(self, severity: int) -> PoliceEvent:
        """Generiere Raid-Event"""
        events_by_severity = {
            1: [
                "Polizei klopft an - Routine-Kontrolle. Sie finden nichts Verdächtiges.",
                "Nachbarn haben sich beschwert. Polizei schaut vorbei, findet aber nichts."
            ],
            2: [
                "Polizei-Streife beobachtet dein Haus. Du solltest vorsichtig sein!",
                "Undercover-Ermittler in der Nähe. Zeit für mehr Stealth!"
            ],
            3: [
                "HAUSDURCHSUCHUNG! Polizei findet einen Teil deiner Operation!",
                "Razzia! Deine Pflanzen wurden entdeckt!"
            ],
            4: [
                "GROßRAZZIA! Polizei stürmt dein Haus!",
                "BUSTED! Spezialeinheit hat deine komplette Operation hochgenommen!"
            ],
            5: [
                "MAJOR BUST! SEK-Einsatz! Du wirst verhaftet!",
                "FBI-RAZZIA! Deine gesamte Operation wurde zerschlagen!"
            ]
        }

        descriptions = events_by_severity.get(severity, events_by_severity[1])
        description = random.choice(descriptions)

        return PoliceEvent("raid", severity, description)

    def _generate_minor_event(self) -> PoliceEvent:
        """Generiere kleineres Polizei-Event"""
        events = [
            ("Nachbarn sind misstrauisch geworden.", 1),
            ("Polizei-Streife fährt häufiger vorbei.", 1),
            ("Verdächtige Person beobachtet dein Haus.", 2),
            ("Anonyme Anzeige bei der Polizei.", 2),
            ("Stromverbrauch aufgefallen - Stadtwerke prüfen.", 2)
        ]

        description, severity = random.choice(events)
        self.warnings_received += 1

        return PoliceEvent("warning", severity, description)

    def handle_raid_consequences(self, severity: int, player_money: float,
                                 plants_count: int, inventory_value: float) -> dict:
        """Berechne Konsequenzen eines Raids"""
        consequences = {
            "arrested": False,
            "plants_lost": 0,
            "money_lost": 0.0,
            "inventory_lost": 0.0,
            "jail_time": 0,
            "fine": 0.0
        }

        if severity >= 5:
            # Volle Verhaftung
            consequences["arrested"] = True
            consequences["plants_lost"] = plants_count
            consequences["inventory_lost"] = inventory_value
            consequences["money_lost"] = player_money * 0.5
            consequences["jail_time"] = random.randint(30, 90)  # Tage
            consequences["fine"] = random.uniform(5000, 15000)
            self.times_arrested += 1

        elif severity >= 4:
            # Schwere Razzia
            consequences["arrested"] = True
            consequences["plants_lost"] = int(plants_count * 0.8)
            consequences["inventory_lost"] = inventory_value * 0.8
            consequences["money_lost"] = player_money * 0.3
            consequences["jail_time"] = random.randint(10, 30)
            consequences["fine"] = random.uniform(2000, 5000)
            self.times_arrested += 1

        elif severity >= 3:
            # Mittlere Razzia
            consequences["plants_lost"] = int(plants_count * 0.5)
            consequences["inventory_lost"] = inventory_value * 0.5
            consequences["fine"] = random.uniform(1000, 3000)

        elif severity >= 2:
            # Kleine Razzia
            consequences["plants_lost"] = int(plants_count * 0.3)
            consequences["fine"] = random.uniform(500, 1500)

        else:
            # Warnung
            consequences["fine"] = random.uniform(100, 500)

        # Rechtsberater reduziert Strafen
        has_lawyer = any(u.name == "Rechtsberater" for u in self.stealth_upgrades)
        if has_lawyer:
            consequences["fine"] *= 0.6
            consequences["jail_time"] = int(consequences["jail_time"] * 0.7)

        # Heat reduzieren nach Raid
        self.heat *= 0.3

        return consequences

    def get_heat_level(self) -> str:
        """Hole aktuelles Heat-Level als String"""
        return HeatLevel.get_level_from_heat(self.heat)

    def get_status_report(self) -> str:
        """Detaillierter Status-Report"""
        heat_level = self.get_heat_level()
        heat_reduction = self.get_total_heat_reduction() * 100

        report = f"""
=== POLIZEI-STATUS ===
Heat-Level: {self.heat:.1f}/100 ({heat_level})
Verdacht: {self.suspicion:.1f}
Stealth-Reduzierung: {heat_reduction:.0f}%

Warnungen erhalten: {self.warnings_received}
Verhaftungen: {self.times_arrested}

Aktive Stealth-Upgrades:
"""
        if self.stealth_upgrades:
            for upgrade in self.stealth_upgrades:
                report += f"  - {upgrade.name}\n"
        else:
            report += "  - Keine\n"

        # Risiko-Bewertung
        if self.heat >= 80:
            report += "\n⚠️  EXTREME GEFAHR! Razzia sehr wahrscheinlich!"
        elif self.heat >= 60:
            report += "\n⚠️  HOHE GEFAHR! Sei sehr vorsichtig!"
        elif self.heat >= 40:
            report += "\n⚠️  MITTLERE GEFAHR! Polizei ist aufmerksam."
        elif self.heat >= 20:
            report += "\nℹ️  Niedriges Risiko, aber sei vorsichtig."
        else:
            report += "\n✓  Aktuell sicher."

        return report


class RiskCalculator:
    """Berechnet Risiken für verschiedene Aktionen"""

    @staticmethod
    def calculate_dealing_risk(amount: float, location: str, customer_trust: float) -> float:
        """Berechne Risiko beim Dealen"""
        base_risk = 5.0

        # Menge erhöht Risiko
        if amount > 100:
            base_risk += 15
        elif amount > 50:
            base_risk += 10
        elif amount > 20:
            base_risk += 5

        # Location-Risiko
        location_risks = {
            "street": 20,
            "park": 15,
            "home": 5,
            "customer_place": 8,
            "public": 25
        }
        base_risk += location_risks.get(location, 10)

        # Kunden-Vertrauen reduziert Risiko
        base_risk *= (1.0 - customer_trust * 0.5)

        return base_risk

    @staticmethod
    def calculate_growing_risk(plant_count: int, smell_level: float, stealth_level: float) -> float:
        """Berechne Risiko beim Anbauen"""
        base_risk = 2.0

        # Anzahl Pflanzen
        base_risk += plant_count * 2

        # Geruch
        base_risk += smell_level * 5

        # Stealth reduziert
        base_risk *= (1.0 - stealth_level)

        return base_risk
