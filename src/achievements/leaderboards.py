"""
Pfandtycoon - Leaderboard-System
Lokale Bestenlisten für verschiedene Kategorien
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any, Tuple
from datetime import datetime
from enum import Enum
import json


class LeaderboardCategory(Enum):
    """Leaderboard-Kategorien"""
    MONEY_TOTAL = "Geld (Gesamt)"
    MONEY_RUN = "Geld (Single Run)"
    BOTTLES_TOTAL = "Flaschen (Gesamt)"
    BOTTLES_RUN = "Flaschen (Single Run)"
    CANNABIS_TOTAL = "Cannabis verkauft (Gesamt)"
    DAYS_SURVIVED = "Tage überlebt"
    ACHIEVEMENTS = "Achievements"
    SPEEDRUN_100K = "Speedrun (100k)"
    PERFECT_PLANTS = "Perfekte Pflanzen"
    DEALS = "Erfolgreiche Deals"


@dataclass
class LeaderboardEntry:
    """Eintrag in einer Bestenliste"""
    rank: int
    player_name: str
    value: float
    run_id: str
    timestamp: str
    details: Dict[str, Any] = field(default_factory=dict)

    def format_value(self, category: LeaderboardCategory) -> str:
        """Formatiert den Wert je nach Kategorie"""
        if "MONEY" in category.name:
            return f"€{self.value:,.2f}"
        elif category == LeaderboardCategory.SPEEDRUN_100K:
            return f"{int(self.value)} Tage"
        else:
            return f"{int(self.value)}"


@dataclass
class Leaderboard:
    """Eine Bestenliste"""
    category: LeaderboardCategory
    entries: List[LeaderboardEntry] = field(default_factory=list)
    max_entries: int = 100
    ascending: bool = False  # False = höher ist besser

    def add_entry(self, player_name: str, value: float, run_id: str,
                  details: Optional[Dict[str, Any]] = None) -> Optional[int]:
        """Fügt einen Eintrag hinzu und gibt den Rang zurück"""
        if details is None:
            details = {}

        # Erstelle neuen Eintrag
        new_entry = LeaderboardEntry(
            rank=0,
            player_name=player_name,
            value=value,
            run_id=run_id,
            timestamp=datetime.now().isoformat(),
            details=details
        )

        # Füge hinzu und sortiere
        self.entries.append(new_entry)
        self._sort_entries()

        # Begrenze auf max_entries
        if len(self.entries) > self.max_entries:
            self.entries = self.entries[:self.max_entries]

        # Finde Rang des neuen Eintrags
        for i, entry in enumerate(self.entries, 1):
            entry.rank = i
            if entry.run_id == run_id and entry.timestamp == new_entry.timestamp:
                return i

        return None

    def _sort_entries(self):
        """Sortiert Einträge nach Wert"""
        self.entries.sort(
            key=lambda x: x.value,
            reverse=not self.ascending
        )

    def get_top(self, n: int = 10) -> List[LeaderboardEntry]:
        """Gibt Top N Einträge zurück"""
        return self.entries[:n]

    def get_rank(self, run_id: str) -> Optional[int]:
        """Gibt Rang eines Runs zurück"""
        for entry in self.entries:
            if entry.run_id == run_id:
                return entry.rank
        return None

    def get_entry(self, run_id: str) -> Optional[LeaderboardEntry]:
        """Gibt Eintrag eines Runs zurück"""
        for entry in self.entries:
            if entry.run_id == run_id:
                return entry
        return None

    def is_high_score(self, value: float) -> bool:
        """Prüft ob ein Wert ein High-Score ist"""
        if not self.entries:
            return True

        worst_value = self.entries[-1].value
        if self.ascending:
            return value < worst_value
        else:
            return value > worst_value

    def format(self) -> str:
        """Formatiert Leaderboard als String"""
        output = f"\n{'='*60}\n"
        output += f"{self.category.value.upper()}\n"
        output += f"{'='*60}\n\n"

        if not self.entries:
            output += "Noch keine Einträge\n"
            return output

        for entry in self.get_top(10):
            output += f"#{entry.rank:2d}  {entry.player_name:20s}  "
            output += f"{entry.format_value(self.category):>15s}\n"

        return output


class LeaderboardManager:
    """Verwaltet alle Leaderboards"""

    def __init__(self, player_name: str = "Spieler"):
        self.player_name = player_name
        self.leaderboards: Dict[LeaderboardCategory, Leaderboard] = {}

        # Initialisiere alle Leaderboards
        self._initialize_leaderboards()

    def _initialize_leaderboards(self):
        """Initialisiert alle Leaderboard-Kategorien"""
        for category in LeaderboardCategory:
            # Speedrun ist aufsteigend (weniger Tage = besser)
            ascending = category == LeaderboardCategory.SPEEDRUN_100K

            self.leaderboards[category] = Leaderboard(
                category=category,
                ascending=ascending
            )

    def submit_score(self, category: LeaderboardCategory, value: float,
                     run_id: str, details: Optional[Dict[str, Any]] = None) -> Optional[int]:
        """Submitted einen Score zum Leaderboard"""
        leaderboard = self.leaderboards.get(category)
        if not leaderboard:
            return None

        return leaderboard.add_entry(
            player_name=self.player_name,
            value=value,
            run_id=run_id,
            details=details
        )

    def get_leaderboard(self, category: LeaderboardCategory) -> Optional[Leaderboard]:
        """Gibt ein Leaderboard zurück"""
        return self.leaderboards.get(category)

    def get_rank(self, category: LeaderboardCategory, run_id: str) -> Optional[int]:
        """Gibt Rang in einer Kategorie zurück"""
        leaderboard = self.leaderboards.get(category)
        if leaderboard:
            return leaderboard.get_rank(run_id)
        return None

    def get_all_ranks(self, run_id: str) -> Dict[LeaderboardCategory, int]:
        """Gibt alle Ränge eines Runs zurück"""
        ranks = {}
        for category, leaderboard in self.leaderboards.items():
            rank = leaderboard.get_rank(run_id)
            if rank:
                ranks[category] = rank
        return ranks

    def update_from_statistics(self, run_stats: Dict[str, Any], run_id: str):
        """Aktualisiert Leaderboards von Statistiken"""
        # Geld (Run)
        if "money_earned_total" in run_stats:
            self.submit_score(
                LeaderboardCategory.MONEY_RUN,
                run_stats["money_earned_total"],
                run_id
            )

        # Flaschen (Run)
        if "bottles_collected" in run_stats:
            self.submit_score(
                LeaderboardCategory.BOTTLES_RUN,
                run_stats["bottles_collected"],
                run_id
            )

        # Cannabis
        if "cannabis_sold_grams" in run_stats:
            self.submit_score(
                LeaderboardCategory.CANNABIS_TOTAL,
                run_stats["cannabis_sold_grams"],
                run_id
            )

        # Tage überlebt
        if "days_survived" in run_stats:
            self.submit_score(
                LeaderboardCategory.DAYS_SURVIVED,
                run_stats["days_survived"],
                run_id
            )

        # Perfekte Pflanzen
        if "perfect_plants" in run_stats:
            self.submit_score(
                LeaderboardCategory.PERFECT_PLANTS,
                run_stats["perfect_plants"],
                run_id
            )

        # Deals
        if "deals_successful" in run_stats:
            self.submit_score(
                LeaderboardCategory.DEALS,
                run_stats["deals_successful"],
                run_id
            )

        # Speedrun (wenn 100k+ verdient)
        if run_stats.get("money_earned_total", 0) >= 100000:
            self.submit_score(
                LeaderboardCategory.SPEEDRUN_100K,
                run_stats["days_survived"],
                run_id
            )

    def get_all_leaderboards_formatted(self) -> str:
        """Gibt alle Leaderboards formatiert zurück"""
        output = "\n"
        output += "╔═══════════════════════════════════════════════════════════╗\n"
        output += "║                      BESTENLISTEN                          ║\n"
        output += "╚═══════════════════════════════════════════════════════════╝\n"

        for category in LeaderboardCategory:
            leaderboard = self.leaderboards[category]
            output += leaderboard.format()
            output += "\n"

        return output

    def get_personal_bests(self) -> Dict[LeaderboardCategory, LeaderboardEntry]:
        """Gibt persönliche Bestleistungen zurück"""
        bests = {}

        for category, leaderboard in self.leaderboards.items():
            # Finde beste Entry des Spielers
            best_entry = None
            for entry in leaderboard.entries:
                if entry.player_name == self.player_name:
                    if best_entry is None:
                        best_entry = entry
                    elif leaderboard.ascending:
                        if entry.value < best_entry.value:
                            best_entry = entry
                    else:
                        if entry.value > best_entry.value:
                            best_entry = entry

            if best_entry:
                bests[category] = best_entry

        return bests

    def get_personal_bests_formatted(self) -> str:
        """Gibt persönliche Bestleistungen formatiert zurück"""
        bests = self.get_personal_bests()

        output = "\n"
        output += "╔═══════════════════════════════════════════════════════════╗\n"
        output += "║                  PERSÖNLICHE BESTLEISTUNGEN                ║\n"
        output += "╚═══════════════════════════════════════════════════════════╝\n\n"

        if not bests:
            output += "Noch keine Bestleistungen\n"
            return output

        for category, entry in bests.items():
            output += f"{category.value:30s}  "
            output += f"#{entry.rank:2d}  "
            output += f"{entry.format_value(category):>15s}\n"

        return output

    def compare_to_best(self, category: LeaderboardCategory, value: float) -> Dict[str, Any]:
        """Vergleicht einen Wert mit der Bestleistung"""
        leaderboard = self.leaderboards.get(category)
        if not leaderboard or not leaderboard.entries:
            return {
                "is_first": True,
                "difference": 0,
                "rank_estimate": 1
            }

        best = leaderboard.entries[0]

        # Schätze Rang
        rank_estimate = 1
        for entry in leaderboard.entries:
            if leaderboard.ascending:
                if value > entry.value:
                    rank_estimate += 1
            else:
                if value < entry.value:
                    rank_estimate += 1

        return {
            "is_first": False,
            "best_value": best.value,
            "difference": value - best.value,
            "is_better": (value < best.value if leaderboard.ascending else value > best.value),
            "rank_estimate": rank_estimate
        }

    # ==================== SPEICHERN & LADEN ====================

    def to_dict(self) -> Dict[str, Any]:
        """Konvertiert zu Dictionary"""
        return {
            "player_name": self.player_name,
            "leaderboards": {
                category.name: {
                    "category": category.name,
                    "entries": [
                        {
                            "rank": e.rank,
                            "player_name": e.player_name,
                            "value": e.value,
                            "run_id": e.run_id,
                            "timestamp": e.timestamp,
                            "details": e.details
                        }
                        for e in lb.entries
                    ],
                    "ascending": lb.ascending
                }
                for category, lb in self.leaderboards.items()
            }
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'LeaderboardManager':
        """Erstellt LeaderboardManager aus Dictionary"""
        manager = cls(player_name=data.get("player_name", "Spieler"))

        if "leaderboards" in data:
            for cat_name, lb_data in data["leaderboards"].items():
                try:
                    category = LeaderboardCategory[cat_name]
                    leaderboard = Leaderboard(
                        category=category,
                        ascending=lb_data.get("ascending", False)
                    )

                    # Lade Entries
                    for entry_data in lb_data.get("entries", []):
                        entry = LeaderboardEntry(**entry_data)
                        leaderboard.entries.append(entry)

                    manager.leaderboards[category] = leaderboard
                except (KeyError, ValueError):
                    continue

        return manager

    def save_to_file(self, filepath: str):
        """Speichert Leaderboards in Datei"""
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(self.to_dict(), f, indent=2, ensure_ascii=False)

    @classmethod
    def load_from_file(cls, filepath: str) -> 'LeaderboardManager':
        """Lädt Leaderboards aus Datei"""
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                data = json.load(f)
            return cls.from_dict(data)
        except FileNotFoundError:
            return cls()


class ChallengeLeaderboard:
    """Spezielle Leaderboards für Challenges"""

    def __init__(self):
        self.challenges: Dict[str, List[LeaderboardEntry]] = {
            "speedrun_10k": [],
            "speedrun_100k": [],
            "speedrun_1m": [],
            "no_cannabis_challenge": [],
            "perfect_run": [],
            "all_achievements": []
        }

    def submit_challenge(self, challenge_id: str, player_name: str,
                        value: float, run_id: str):
        """Submitted Challenge-Score"""
        if challenge_id not in self.challenges:
            return

        entry = LeaderboardEntry(
            rank=0,
            player_name=player_name,
            value=value,
            run_id=run_id,
            timestamp=datetime.now().isoformat()
        )

        self.challenges[challenge_id].append(entry)

        # Sortiere (aufsteigend für Speedruns)
        self.challenges[challenge_id].sort(key=lambda x: x.value)

        # Update Ranks
        for i, e in enumerate(self.challenges[challenge_id], 1):
            e.rank = i

    def get_challenge_leaderboard(self, challenge_id: str) -> List[LeaderboardEntry]:
        """Gibt Challenge-Leaderboard zurück"""
        return self.challenges.get(challenge_id, [])

    def format_challenge(self, challenge_id: str) -> str:
        """Formatiert Challenge-Leaderboard"""
        entries = self.get_challenge_leaderboard(challenge_id)

        output = f"\n{'='*60}\n"
        output += f"{challenge_id.upper()}\n"
        output += f"{'='*60}\n\n"

        if not entries:
            output += "Noch keine Einträge\n"
            return output

        for entry in entries[:10]:
            output += f"#{entry.rank:2d}  {entry.player_name:20s}  "
            output += f"{int(entry.value)} Tage\n"

        return output
