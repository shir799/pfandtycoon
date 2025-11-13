"""
Pfandtycoon - Milestone System
Verwaltet große Erfolge, Achievements und Feature-Freischaltungen
"""


class Milestone:
    """
    Repräsentiert einen großen Erfolg oder Achievement
    """

    def __init__(self, id, name, description, category, requirements, rewards):
        """
        Initialisiert einen Milestone

        Args:
            id (str): Eindeutige ID
            name (str): Name des Milestones
            description (str): Beschreibung
            category (str): Kategorie (collection, money, level, cannabis, exploration, story)
            requirements (dict): Anforderungen zum Erreichen
            rewards (dict): Belohnungen beim Erreichen
        """
        self.id = id
        self.name = name
        self.description = description
        self.category = category
        self.requirements = requirements
        self.rewards = rewards
        self.completed = False
        self.progress = 0.0  # 0.0 - 1.0

    def check_completion(self, player_stats):
        """
        Prüft ob der Milestone erreicht wurde

        Args:
            player_stats (dict): Spieler-Statistiken

        Returns:
            tuple: (completed, progress)
        """
        if self.completed:
            return True, 1.0

        # Je nach Typ unterschiedlich prüfen
        req_type = self.requirements.get("type")
        req_value = self.requirements.get("value", 0)

        current_value = 0

        if req_type in player_stats:
            current_value = player_stats[req_type]

        # Fortschritt berechnen
        if req_value > 0:
            self.progress = min(1.0, current_value / req_value)
        else:
            self.progress = 1.0 if current_value > 0 else 0.0

        # Completion prüfen
        if self.progress >= 1.0:
            self.completed = True
            return True, 1.0

        return False, self.progress

    def complete(self):
        """
        Markiert den Milestone als abgeschlossen

        Returns:
            dict: Belohnungen
        """
        if not self.completed:
            self.completed = True
            self.progress = 1.0
            return self.rewards
        return {}

    def get_progress_text(self, player_stats):
        """
        Gibt einen Fortschritts-Text zurück

        Args:
            player_stats (dict): Spieler-Statistiken

        Returns:
            str: Fortschritts-Text
        """
        req_type = self.requirements.get("type")
        req_value = self.requirements.get("value", 0)
        current_value = player_stats.get(req_type, 0)

        if self.completed:
            return "Abgeschlossen!"

        return f"{current_value}/{req_value}"

    def to_dict(self):
        """Serialisiert den Milestone"""
        return {
            "id": self.id,
            "completed": self.completed,
            "progress": self.progress,
        }

    def from_dict(self, data):
        """Lädt den Milestone aus Daten"""
        self.completed = data.get("completed", False)
        self.progress = data.get("progress", 0.0)


class MilestoneManager:
    """
    Verwaltet alle Milestones und Achievements
    """

    def __init__(self):
        """Initialisiert den Milestone-Manager"""
        self.milestones = {}
        self._init_milestones()

    def _init_milestones(self):
        """Initialisiert alle Milestones"""

        # === COLLECTION MILESTONES ===
        self.milestones["first_bottle"] = Milestone(
            id="first_bottle",
            name="Erste Flasche",
            description="Sammle deine erste Flasche",
            category="collection",
            requirements={"type": "total_bottles_collected", "value": 1},
            rewards={"xp": 50, "money": 5}
        )

        self.milestones["hundred_bottles"] = Milestone(
            id="hundred_bottles",
            name="Flaschen-Sammler",
            description="Sammle 100 Flaschen",
            category="collection",
            requirements={"type": "total_bottles_collected", "value": 100},
            rewards={"xp": 200, "money": 50, "skill_points": 1}
        )

        self.milestones["thousand_bottles"] = Milestone(
            id="thousand_bottles",
            name="Flaschen-Enthusiast",
            description="Sammle 1.000 Flaschen",
            category="collection",
            requirements={"type": "total_bottles_collected", "value": 1000},
            rewards={"xp": 1000, "money": 200, "skill_points": 2, "perk_points": 1}
        )

        self.milestones["ten_thousand_bottles"] = Milestone(
            id="ten_thousand_bottles",
            name="Flaschen-Meister",
            description="Sammle 10.000 Flaschen",
            category="collection",
            requirements={"type": "total_bottles_collected", "value": 10000},
            rewards={"xp": 5000, "money": 1000, "skill_points": 5, "perk_points": 2}
        )

        self.milestones["hundred_thousand_bottles"] = Milestone(
            id="hundred_thousand_bottles",
            name="Flaschen-Legende",
            description="Sammle 100.000 Flaschen - Eine wahre Legende!",
            category="collection",
            requirements={"type": "total_bottles_collected", "value": 100000},
            rewards={"xp": 25000, "money": 10000, "skill_points": 10, "perk_points": 5}
        )

        # === MONEY MILESTONES ===
        self.milestones["first_hundred"] = Milestone(
            id="first_hundred",
            name="Erste 100€",
            description="Verdiene deine ersten 100€",
            category="money",
            requirements={"type": "total_money_earned", "value": 100},
            rewards={"xp": 100, "skill_points": 1}
        )

        self.milestones["first_thousand"] = Milestone(
            id="first_thousand",
            name="Erste 1.000€",
            description="Verdiene deine ersten 1.000€",
            category="money",
            requirements={"type": "total_money_earned", "value": 1000},
            rewards={"xp": 500, "money": 100, "skill_points": 2}
        )

        self.milestones["ten_thousand"] = Milestone(
            id="ten_thousand",
            name="Wohlhabend",
            description="Verdiene 10.000€",
            category="money",
            requirements={"type": "total_money_earned", "value": 10000},
            rewards={"xp": 2000, "money": 500, "skill_points": 3, "perk_points": 1}
        )

        self.milestones["hundred_thousand"] = Milestone(
            id="hundred_thousand",
            name="Reichtum",
            description="Verdiene 100.000€ - Du bist reich!",
            category="money",
            requirements={"type": "total_money_earned", "value": 100000},
            rewards={"xp": 10000, "money": 5000, "skill_points": 5, "perk_points": 3}
        )

        self.milestones["millionaire"] = Milestone(
            id="millionaire",
            name="Millionär",
            description="Verdiene 1.000.000€ - Der Pfand-Tycoon!",
            category="money",
            requirements={"type": "total_money_earned", "value": 1000000},
            rewards={"xp": 50000, "money": 50000, "skill_points": 10, "perk_points": 5}
        )

        # === LEVEL MILESTONES ===
        self.milestones["level_10"] = Milestone(
            id="level_10",
            name="Level 10",
            description="Erreiche Level 10",
            category="level",
            requirements={"type": "level", "value": 10},
            rewards={"money": 200, "skill_points": 2, "perk_points": 1}
        )

        self.milestones["level_25"] = Milestone(
            id="level_25",
            name="Level 25",
            description="Erreiche Level 25",
            category="level",
            requirements={"type": "level", "value": 25},
            rewards={"money": 500, "skill_points": 3, "perk_points": 2}
        )

        self.milestones["level_50"] = Milestone(
            id="level_50",
            name="Level 50",
            description="Erreiche Level 50 - Ein wahrer Veteran!",
            category="level",
            requirements={"type": "level", "value": 50},
            rewards={"money": 2000, "skill_points": 5, "perk_points": 3}
        )

        self.milestones["level_100"] = Milestone(
            id="level_100",
            name="Level 100",
            description="Erreiche Level 100 - Der Meister!",
            category="level",
            requirements={"type": "level", "value": 100},
            rewards={"money": 10000, "skill_points": 10, "perk_points": 5}
        )

        # === CANNABIS MILESTONES ===
        self.milestones["first_harvest"] = Milestone(
            id="first_harvest",
            name="Erste Ernte",
            description="Ernte deine erste Cannabis-Pflanze",
            category="cannabis",
            requirements={"type": "cannabis_harvested", "value": 1},
            rewards={"xp": 300, "money": 50}
        )

        self.milestones["cannabis_grower"] = Milestone(
            id="cannabis_grower",
            name="Cannabis-Züchter",
            description="Ernte 50 Cannabis-Pflanzen",
            category="cannabis",
            requirements={"type": "cannabis_harvested", "value": 50},
            rewards={"xp": 2000, "money": 500, "skill_points": 2}
        )

        self.milestones["cannabis_master"] = Milestone(
            id="cannabis_master",
            name="Cannabis-Meister",
            description="Ernte 500 Cannabis-Pflanzen",
            category="cannabis",
            requirements={"type": "cannabis_harvested", "value": 500},
            rewards={"xp": 10000, "money": 5000, "skill_points": 5, "perk_points": 2}
        )

        self.milestones["first_deal"] = Milestone(
            id="first_deal",
            name="Erster Deal",
            description="Verkaufe Cannabis zum ersten Mal",
            category="cannabis",
            requirements={"type": "cannabis_deals", "value": 1},
            rewards={"xp": 200, "money": 25}
        )

        self.milestones["dealer"] = Milestone(
            id="dealer",
            name="Dealer",
            description="Mache 100 Cannabis-Deals",
            category="cannabis",
            requirements={"type": "cannabis_deals", "value": 100},
            rewards={"xp": 5000, "money": 1000, "skill_points": 3, "perk_points": 1}
        )

        # === EXPLORATION MILESTONES ===
        self.milestones["explorer"] = Milestone(
            id="explorer",
            name="Entdecker",
            description="Besuche alle Locations mindestens einmal",
            category="exploration",
            requirements={"type": "locations_visited", "value": 7},  # 7 Locations total
            rewards={"xp": 500, "money": 100, "skill_points": 1}
        )

        self.milestones["frequent_traveler"] = Milestone(
            id="frequent_traveler",
            name="Vielreisender",
            description="Reise 100 Mal zwischen Locations",
            category="exploration",
            requirements={"type": "total_travels", "value": 100},
            rewards={"xp": 1000, "money": 200, "skill_points": 2}
        )

        self.milestones["world_traveler"] = Milestone(
            id="world_traveler",
            name="Weltreisender",
            description="Reise 1.000 Mal zwischen Locations",
            category="exploration",
            requirements={"type": "total_travels", "value": 1000},
            rewards={"xp": 5000, "money": 1000, "skill_points": 3, "perk_points": 1}
        )

        # === POLICE MILESTONES ===
        self.milestones["close_call"] = Milestone(
            id="close_call",
            name="Knappe Sache",
            description="Entkome der Polizei zum ersten Mal",
            category="police",
            requirements={"type": "police_escapes", "value": 1},
            rewards={"xp": 500, "money": 100}
        )

        self.milestones["escape_artist"] = Milestone(
            id="escape_artist",
            name="Flucht-Künstler",
            description="Entkome der Polizei 25 Mal",
            category="police",
            requirements={"type": "police_escapes", "value": 25},
            rewards={"xp": 5000, "money": 1000, "skill_points": 3, "perk_points": 1}
        )

        self.milestones["untouchable"] = Milestone(
            id="untouchable",
            name="Unantastbar",
            description="Entkome der Polizei 100 Mal - Sie können dich nicht kriegen!",
            category="police",
            requirements={"type": "police_escapes", "value": 100},
            rewards={"xp": 20000, "money": 5000, "skill_points": 5, "perk_points": 3}
        )

        # === TIME MILESTONES ===
        self.milestones["week_played"] = Milestone(
            id="week_played",
            name="Eine Woche",
            description="Spiele 7 Tage",
            category="time",
            requirements={"type": "days_played", "value": 7},
            rewards={"xp": 300, "money": 50}
        )

        self.milestones["month_played"] = Milestone(
            id="month_played",
            name="Ein Monat",
            description="Spiele 30 Tage",
            category="time",
            requirements={"type": "days_played", "value": 30},
            rewards={"xp": 1500, "money": 300, "skill_points": 2}
        )

        self.milestones["year_played"] = Milestone(
            id="year_played",
            name="Ein Jahr",
            description="Spiele 365 Tage - Du bist dabei!",
            category="time",
            requirements={"type": "days_played", "value": 365},
            rewards={"xp": 10000, "money": 2000, "skill_points": 5, "perk_points": 2}
        )

        # === SPECIAL MILESTONES ===
        self.milestones["rare_collector"] = Milestone(
            id="rare_collector",
            name="Seltene Sammlung",
            description="Finde 100 seltene Flaschen",
            category="special",
            requirements={"type": "rare_bottles_found", "value": 100},
            rewards={"xp": 3000, "money": 500, "skill_points": 2, "perk_points": 1}
        )

        self.milestones["night_owl"] = Milestone(
            id="night_owl",
            name="Nachteule",
            description="Sammle 500 Flaschen nachts",
            category="special",
            requirements={"type": "bottles_collected_at_night", "value": 500},
            rewards={"xp": 2000, "money": 300, "skill_points": 2}
        )

        self.milestones["weekend_warrior"] = Milestone(
            id="weekend_warrior",
            name="Wochenend-Krieger",
            description="Sammle 1000 Flaschen am Wochenende",
            category="special",
            requirements={"type": "bottles_collected_weekend", "value": 1000},
            rewards={"xp": 2500, "money": 400, "skill_points": 2}
        )

    def get_milestone(self, milestone_id):
        """
        Gibt einen Milestone zurück

        Args:
            milestone_id (str): ID des Milestones

        Returns:
            Milestone: Der Milestone oder None
        """
        return self.milestones.get(milestone_id)

    def get_milestones_by_category(self, category):
        """
        Gibt alle Milestones einer Kategorie zurück

        Args:
            category (str): Kategorie

        Returns:
            list: Liste von Milestones
        """
        return [m for m in self.milestones.values() if m.category == category]

    def get_completed_milestones(self):
        """
        Gibt alle abgeschlossenen Milestones zurück

        Returns:
            list: Liste von Milestone-IDs
        """
        return [mid for mid, milestone in self.milestones.items() if milestone.completed]

    def check_all_milestones(self, player_stats):
        """
        Prüft alle Milestones und gibt neu erreichte zurück

        Args:
            player_stats (dict): Spieler-Statistiken

        Returns:
            list: Liste von neu erreichten Milestone-IDs
        """
        newly_completed = []

        for milestone_id, milestone in self.milestones.items():
            if not milestone.completed:
                completed, progress = milestone.check_completion(player_stats)
                if completed:
                    newly_completed.append(milestone_id)

        return newly_completed

    def complete_milestone(self, milestone_id):
        """
        Schließt einen Milestone ab und gibt Belohnungen zurück

        Args:
            milestone_id (str): ID des Milestones

        Returns:
            dict: Belohnungen
        """
        milestone = self.get_milestone(milestone_id)
        if milestone:
            return milestone.complete()
        return {}

    def get_stats(self):
        """
        Gibt Statistiken zurück

        Returns:
            dict: Statistiken
        """
        completed = self.get_completed_milestones()
        total_xp = sum(self.milestones[mid].rewards.get("xp", 0) for mid in completed)
        total_money = sum(self.milestones[mid].rewards.get("money", 0) for mid in completed)
        total_skill_points = sum(self.milestones[mid].rewards.get("skill_points", 0) for mid in completed)
        total_perk_points = sum(self.milestones[mid].rewards.get("perk_points", 0) for mid in completed)

        return {
            "total_milestones": len(self.milestones),
            "completed_milestones": len(completed),
            "completion_percentage": (len(completed) / len(self.milestones) * 100) if self.milestones else 0,
            "total_rewards": {
                "xp": total_xp,
                "money": total_money,
                "skill_points": total_skill_points,
                "perk_points": total_perk_points,
            }
        }

    def get_category_stats(self):
        """
        Gibt Statistiken pro Kategorie zurück

        Returns:
            dict: Kategorie-Statistiken
        """
        categories = {}
        for milestone in self.milestones.values():
            if milestone.category not in categories:
                categories[milestone.category] = {"total": 0, "completed": 0}
            categories[milestone.category]["total"] += 1
            if milestone.completed:
                categories[milestone.category]["completed"] += 1

        return categories

    def to_dict(self):
        """Serialisiert den Milestone-Manager"""
        return {
            "milestones": {mid: milestone.to_dict() for mid, milestone in self.milestones.items()}
        }

    def from_dict(self, data):
        """Lädt den Milestone-Manager aus Daten"""
        milestones_data = data.get("milestones", {})
        for mid, milestone_data in milestones_data.items():
            if mid in self.milestones:
                self.milestones[mid].from_dict(milestone_data)
