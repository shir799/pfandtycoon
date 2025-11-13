"""
Pfandtycoon - Statistik-System
Detailliertes Tracking aller Spieler-Statistiken
"""

from dataclasses import dataclass, field, asdict
from typing import Dict, List, Optional, Any
from datetime import datetime
import json


@dataclass
class RunStatistics:
    """Statistiken für einen einzelnen Spiellauf"""

    # Grundlegende Info
    run_id: str
    start_time: str
    end_time: Optional[str] = None
    is_active: bool = True

    # Zeit-Statistiken
    days_survived: int = 0
    play_time_seconds: int = 0

    # Flaschen-Statistiken
    bottles_collected: int = 0
    bottles_returned: int = 0
    bottles_lost: int = 0

    # Locations
    locations_visited: Dict[str, int] = field(default_factory=dict)
    best_location: str = ""
    best_location_bottles: int = 0

    # Geld-Statistiken
    money_earned_total: float = 0.0
    money_earned_bottles: float = 0.0
    money_earned_cannabis: float = 0.0
    money_spent_total: float = 0.0
    max_money_held: float = 0.0
    current_money: float = 0.0

    # Cannabis-Statistiken
    cannabis_unlocked: bool = False
    plants_planted: int = 0
    plants_harvested: int = 0
    plants_died: int = 0
    cannabis_sold_grams: float = 0.0
    cannabis_sold_deals: int = 0
    strains_unlocked: List[str] = field(default_factory=list)

    # Kunden-Statistiken
    customers_unlocked: int = 0
    deals_successful: int = 0
    deals_failed: int = 0
    negotiations_won: int = 0
    negotiations_lost: int = 0

    # Polizei-Statistiken
    police_encounters: int = 0
    arrests: int = 0
    raids_survived: int = 0
    raids_failed: int = 0
    escapes_successful: int = 0

    # Upgrades & Fortschritt
    upgrades_purchased: int = 0
    grow_spaces_purchased: int = 0
    equipment_purchased: int = 0
    stealth_upgrades: int = 0

    # Spezielle Ereignisse
    festivals_attended: int = 0
    perfect_plants: int = 0
    inventory_full_count: int = 0

    # Story
    ending_reached: Optional[str] = None
    story_choices: List[str] = field(default_factory=list)


@dataclass
class LifetimeStatistics:
    """Lebenslange Statistiken über alle Runs"""

    # Allgemein
    total_runs: int = 0
    total_play_time_seconds: int = 0
    first_played: Optional[str] = None
    last_played: Optional[str] = None

    # Gesamtstatistiken
    total_bottles_collected: int = 0
    total_money_earned: float = 0.0
    total_cannabis_sold: float = 0.0
    total_days_survived: int = 0
    total_plants_grown: int = 0

    # Beste Werte
    best_run_money: float = 0.0
    best_run_days: int = 0
    best_run_bottles: int = 0
    best_single_harvest: float = 0.0
    best_single_deal: float = 0.0

    # Enden
    endings_reached: Dict[str, int] = field(default_factory=dict)

    # Achievements
    achievements_unlocked: int = 0
    total_achievement_xp: int = 0

    # Spezial
    perfect_runs: int = 0  # Runs ohne Arrests
    speedrun_record: int = 0  # Schnellster 100k Run in Tagen


class StatisticsTracker:
    """Verwaltet alle Statistiken"""

    def __init__(self):
        self.current_run: Optional[RunStatistics] = None
        self.lifetime: LifetimeStatistics = LifetimeStatistics()
        self.past_runs: List[RunStatistics] = []

    def start_new_run(self, run_id: Optional[str] = None) -> RunStatistics:
        """Startet einen neuen Spiellauf"""
        if run_id is None:
            run_id = datetime.now().strftime("%Y%m%d_%H%M%S")

        # Beende alten Run falls aktiv
        if self.current_run and self.current_run.is_active:
            self.end_current_run()

        # Erstelle neuen Run
        self.current_run = RunStatistics(
            run_id=run_id,
            start_time=datetime.now().isoformat()
        )

        # Update Lifetime
        self.lifetime.total_runs += 1
        if self.lifetime.first_played is None:
            self.lifetime.first_played = self.current_run.start_time
        self.lifetime.last_played = self.current_run.start_time

        return self.current_run

    def end_current_run(self):
        """Beendet den aktuellen Spiellauf"""
        if self.current_run and self.current_run.is_active:
            self.current_run.is_active = False
            self.current_run.end_time = datetime.now().isoformat()

            # Füge zu past_runs hinzu
            self.past_runs.append(self.current_run)

            # Update Lifetime-Stats
            self._update_lifetime_from_run(self.current_run)

    def _update_lifetime_from_run(self, run: RunStatistics):
        """Aktualisiert Lifetime-Statistiken von einem Run"""
        self.lifetime.total_play_time_seconds += run.play_time_seconds
        self.lifetime.total_bottles_collected += run.bottles_collected
        self.lifetime.total_money_earned += run.money_earned_total
        self.lifetime.total_cannabis_sold += run.cannabis_sold_grams
        self.lifetime.total_days_survived += run.days_survived
        self.lifetime.total_plants_grown += run.plants_planted

        # Beste Werte
        if run.money_earned_total > self.lifetime.best_run_money:
            self.lifetime.best_run_money = run.money_earned_total

        if run.days_survived > self.lifetime.best_run_days:
            self.lifetime.best_run_days = run.days_survived

        if run.bottles_collected > self.lifetime.best_run_bottles:
            self.lifetime.best_run_bottles = run.bottles_collected

        # Enden
        if run.ending_reached:
            self.lifetime.endings_reached[run.ending_reached] = \
                self.lifetime.endings_reached.get(run.ending_reached, 0) + 1

        # Perfect Run
        if run.arrests == 0 and run.days_survived >= 30:
            self.lifetime.perfect_runs += 1

        # Speedrun
        if run.money_earned_total >= 100000:
            if self.lifetime.speedrun_record == 0 or run.days_survived < self.lifetime.speedrun_record:
                self.lifetime.speedrun_record = run.days_survived

    # ==================== TRACKING-METHODEN ====================

    def track_bottle_collected(self, location: str, count: int = 1):
        """Trackt gesammelte Flaschen"""
        if not self.current_run:
            return

        self.current_run.bottles_collected += count

        # Update Location-Stats
        current = self.current_run.locations_visited.get(location, 0)
        self.current_run.locations_visited[location] = current + count

        # Update beste Location
        if current + count > self.current_run.best_location_bottles:
            self.current_run.best_location = location
            self.current_run.best_location_bottles = current + count

    def track_bottles_returned(self, count: int):
        """Trackt zurückgegebene Flaschen"""
        if self.current_run:
            self.current_run.bottles_returned += count

    def track_money_earned(self, amount: float, source: str = "other"):
        """Trackt verdientes Geld"""
        if not self.current_run:
            return

        self.current_run.money_earned_total += amount

        if source == "bottles":
            self.current_run.money_earned_bottles += amount
        elif source == "cannabis":
            self.current_run.money_earned_cannabis += amount

    def track_money_spent(self, amount: float):
        """Trackt ausgegebenes Geld"""
        if self.current_run:
            self.current_run.money_spent_total += amount

    def update_current_money(self, money: float):
        """Aktualisiert aktuelles Geld"""
        if not self.current_run:
            return

        self.current_run.current_money = money
        if money > self.current_run.max_money_held:
            self.current_run.max_money_held = money

    def track_cannabis_unlocked(self):
        """Trackt Cannabis-Freischaltung"""
        if self.current_run:
            self.current_run.cannabis_unlocked = True

    def track_plant_planted(self, strain: str):
        """Trackt gepflanzte Pflanze"""
        if not self.current_run:
            return

        self.current_run.plants_planted += 1

        if strain not in self.current_run.strains_unlocked:
            self.current_run.strains_unlocked.append(strain)

    def track_plant_harvested(self, grams: float, perfect: bool = False):
        """Trackt geerntete Pflanze"""
        if not self.current_run:
            return

        self.current_run.plants_harvested += 1

        if perfect:
            self.current_run.perfect_plants += 1

        if grams > self.lifetime.best_single_harvest:
            self.lifetime.best_single_harvest = grams

    def track_plant_died(self):
        """Trackt gestorbene Pflanze"""
        if self.current_run:
            self.current_run.plants_died += 1

    def track_deal(self, success: bool, amount: float, negotiation_won: bool = False):
        """Trackt einen Deal"""
        if not self.current_run:
            return

        if success:
            self.current_run.deals_successful += 1
            self.current_run.cannabis_sold_deals += 1
            self.current_run.cannabis_sold_grams += amount

            if amount > self.lifetime.best_single_deal:
                self.lifetime.best_single_deal = amount

            if negotiation_won:
                self.current_run.negotiations_won += 1
        else:
            self.current_run.deals_failed += 1
            self.current_run.negotiations_lost += 1

    def track_customer_unlocked(self):
        """Trackt freigeschalteten Kunden"""
        if self.current_run:
            self.current_run.customers_unlocked += 1

    def track_police_encounter(self):
        """Trackt Polizei-Begegnung"""
        if self.current_run:
            self.current_run.police_encounters += 1

    def track_arrest(self):
        """Trackt Verhaftung"""
        if self.current_run:
            self.current_run.arrests += 1

    def track_raid(self, survived: bool):
        """Trackt Razzia"""
        if not self.current_run:
            return

        if survived:
            self.current_run.raids_survived += 1
        else:
            self.current_run.raids_failed += 1

    def track_escape(self):
        """Trackt erfolgreiche Flucht"""
        if self.current_run:
            self.current_run.escapes_successful += 1

    def track_upgrade_purchased(self, upgrade_type: str):
        """Trackt gekaufte Upgrades"""
        if not self.current_run:
            return

        self.current_run.upgrades_purchased += 1

        if upgrade_type == "grow_space":
            self.current_run.grow_spaces_purchased += 1
        elif upgrade_type == "equipment":
            self.current_run.equipment_purchased += 1
        elif upgrade_type == "stealth":
            self.current_run.stealth_upgrades += 1

    def track_festival_attended(self):
        """Trackt Festival-Besuch"""
        if self.current_run:
            self.current_run.festivals_attended += 1

    def track_inventory_full(self):
        """Trackt volles Inventar"""
        if self.current_run:
            self.current_run.inventory_full_count += 1

    def track_day_passed(self):
        """Trackt vergangenen Tag"""
        if self.current_run:
            self.current_run.days_survived += 1

    def track_ending(self, ending: str):
        """Trackt erreichtes Ende"""
        if self.current_run:
            self.current_run.ending_reached = ending

    def track_story_choice(self, choice: str):
        """Trackt Story-Entscheidung"""
        if self.current_run:
            self.current_run.story_choices.append(choice)

    # ==================== ABFRAGE-METHODEN ====================

    def get_current_stats(self) -> Dict[str, Any]:
        """Gibt aktuelle Run-Statistiken zurück"""
        if not self.current_run:
            return {}
        return asdict(self.current_run)

    def get_lifetime_stats(self) -> Dict[str, Any]:
        """Gibt Lifetime-Statistiken zurück"""
        return asdict(self.lifetime)

    def get_stat_value(self, stat_name: str) -> Any:
        """Gibt einen spezifischen Statistik-Wert zurück"""
        if not self.current_run:
            return 0

        return getattr(self.current_run, stat_name, 0)

    def get_lifetime_stat_value(self, stat_name: str) -> Any:
        """Gibt einen spezifischen Lifetime-Statistik-Wert zurück"""
        return getattr(self.lifetime, stat_name, 0)

    def compare_to_best(self, stat_name: str) -> Dict[str, Any]:
        """Vergleicht aktuelle Stats mit Best-Run"""
        if not self.current_run:
            return {}

        current = self.get_stat_value(stat_name)

        # Finde besten Wert aus vergangenen Runs
        best = 0
        for run in self.past_runs:
            val = getattr(run, stat_name, 0)
            if val > best:
                best = val

        return {
            "current": current,
            "best": best,
            "better": current > best,
            "difference": current - best
        }

    def get_statistics_summary(self) -> str:
        """Gibt eine formatierte Zusammenfassung zurück"""
        if not self.current_run:
            return "Kein aktiver Run"

        run = self.current_run

        summary = f"""
╔═══════════════════════════════════════════════════════════╗
║                    STATISTIK-ÜBERSICHT                     ║
╚═══════════════════════════════════════════════════════════╝

=== AKTUELLER RUN ===
Tage überlebt: {run.days_survived}
Geld verdient: €{run.money_earned_total:.2f}
Aktuelles Geld: €{run.current_money:.2f}

=== FLASCHEN ===
Gesammelt: {run.bottles_collected}
Zurückgegeben: {run.bottles_returned}
Beste Location: {run.best_location} ({run.best_location_bottles} Flaschen)

=== CANNABIS ===
Pflanzen gepflanzt: {run.plants_planted}
Pflanzen geerntet: {run.plants_harvested}
Cannabis verkauft: {run.cannabis_sold_grams:.1f}g in {run.cannabis_sold_deals} Deals
Perfekte Pflanzen: {run.perfect_plants}

=== POLIZEI ===
Begegnungen: {run.police_encounters}
Verhaftungen: {run.arrests}
Razzien überlebt: {run.raids_survived}
Erfolgreiche Fluchten: {run.escapes_successful}

=== FORTSCHRITT ===
Upgrades gekauft: {run.upgrades_purchased}
Kunden freigeschaltet: {run.customers_unlocked}
Sorten freigeschaltet: {len(run.strains_unlocked)}
"""

        return summary

    def get_lifetime_summary(self) -> str:
        """Gibt Lifetime-Statistiken formatiert zurück"""
        lt = self.lifetime

        summary = f"""
╔═══════════════════════════════════════════════════════════╗
║                  LIFETIME-STATISTIKEN                      ║
╚═══════════════════════════════════════════════════════════╝

=== GESAMT ===
Runs gespielt: {lt.total_runs}
Tage überlebt: {lt.total_days_survived}
Flaschen gesammelt: {lt.total_bottles_collected}
Geld verdient: €{lt.total_money_earned:.2f}
Cannabis verkauft: {lt.total_cannabis_sold:.1f}g
Pflanzen gewachsen: {lt.total_plants_grown}

=== REKORDE ===
Bester Run (Geld): €{lt.best_run_money:.2f}
Bester Run (Tage): {lt.best_run_days}
Bester Run (Flaschen): {lt.best_run_bottles}
Beste Ernte: {lt.best_single_harvest:.1f}g
Bester Deal: {lt.best_single_deal:.1f}g
Speedrun-Rekord: {lt.speedrun_record} Tage (100k)

=== ENDEN ===
"""

        for ending, count in lt.endings_reached.items():
            summary += f"{ending}: {count}x\n"

        summary += f"""
=== ACHIEVEMENTS ===
Freigeschaltet: {lt.achievements_unlocked}
Gesamt-XP: {lt.total_achievement_xp}

=== SPEZIAL ===
Perfect Runs: {lt.perfect_runs}
"""

        return summary

    # ==================== SPEICHERN & LADEN ====================

    def to_dict(self) -> Dict[str, Any]:
        """Konvertiert zu Dictionary für Speicherung"""
        return {
            "current_run": asdict(self.current_run) if self.current_run else None,
            "lifetime": asdict(self.lifetime),
            "past_runs": [asdict(run) for run in self.past_runs]
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'StatisticsTracker':
        """Erstellt StatisticsTracker aus Dictionary"""
        tracker = cls()

        # Lifetime
        if "lifetime" in data:
            tracker.lifetime = LifetimeStatistics(**data["lifetime"])

        # Past Runs
        if "past_runs" in data:
            tracker.past_runs = [
                RunStatistics(**run_data) for run_data in data["past_runs"]
            ]

        # Current Run
        if data.get("current_run"):
            tracker.current_run = RunStatistics(**data["current_run"])

        return tracker

    def save_to_file(self, filepath: str):
        """Speichert Statistiken in Datei"""
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(self.to_dict(), f, indent=2, ensure_ascii=False)

    @classmethod
    def load_from_file(cls, filepath: str) -> 'StatisticsTracker':
        """Lädt Statistiken aus Datei"""
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                data = json.load(f)
            return cls.from_dict(data)
        except FileNotFoundError:
            return cls()
