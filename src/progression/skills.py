"""
Pfandtycoon - Skill System
Verwaltet Spieler-Fähigkeiten und deren Verbesserungen
"""


class Skill:
    """
    Repräsentiert eine einzelne Fähigkeit
    """

    def __init__(self, name, description, max_level=10, base_cost=1):
        """
        Initialisiert einen Skill

        Args:
            name (str): Name des Skills
            description (str): Beschreibung
            max_level (int): Maximales Level
            base_cost (int): Basis-Kosten in Skill-Punkten
        """
        self.name = name
        self.description = description
        self.level = 0
        self.max_level = max_level
        self.base_cost = base_cost

    def can_upgrade(self, available_points):
        """
        Prüft ob der Skill verbessert werden kann

        Args:
            available_points (int): Verfügbare Skill-Punkte

        Returns:
            bool: True wenn Upgrade möglich
        """
        if self.level >= self.max_level:
            return False
        return available_points >= self.get_upgrade_cost()

    def get_upgrade_cost(self):
        """
        Gibt die Kosten für das nächste Level zurück

        Returns:
            int: Kosten in Skill-Punkten
        """
        if self.level >= self.max_level:
            return 0
        # Kosten steigen mit Level: base_cost * (1 + level * 0.5)
        return int(self.base_cost * (1 + self.level * 0.5))

    def upgrade(self):
        """
        Verbessert den Skill um ein Level

        Returns:
            bool: True wenn erfolgreich
        """
        if self.level >= self.max_level:
            return False
        self.level += 1
        return True

    def get_bonus(self):
        """
        Gibt den aktuellen Bonus zurück (wird von Subklassen überschrieben)

        Returns:
            float: Bonus-Wert
        """
        return 0.0

    def to_dict(self):
        """Serialisiert den Skill"""
        return {
            "name": self.name,
            "level": self.level,
        }

    def from_dict(self, data):
        """Lädt den Skill aus Daten"""
        self.level = data.get("level", 0)


class CollectionSpeedSkill(Skill):
    """
    Sammel-Geschwindigkeit: Reduziert Energie-Kosten beim Sammeln
    """

    def __init__(self):
        super().__init__(
            name="Sammel-Geschwindigkeit",
            description="Reduziert Energie-Kosten beim Sammeln und erhöht die Anzahl gefundener Flaschen",
            max_level=10,
            base_cost=1
        )

    def get_energy_reduction(self):
        """
        Gibt die Energie-Reduktion in Prozent zurück

        Returns:
            float: Reduktion (0.0 - 0.5 = 0-50%)
        """
        # 5% pro Level, max 50%
        return min(0.5, self.level * 0.05)

    def get_bottle_bonus(self):
        """
        Gibt den Bonus für gefundene Flaschen zurück

        Returns:
            int: Extra-Flaschen
        """
        # Alle 3 Level: +1 Flasche
        return self.level // 3

    def get_bonus(self):
        return self.get_energy_reduction()


class EnergyEfficiencySkill(Skill):
    """
    Energie-Effizienz: Erhöht maximale Energie und Regeneration
    """

    def __init__(self):
        super().__init__(
            name="Energie-Effizienz",
            description="Erhöht maximale Energie und Energie-Regeneration",
            max_level=10,
            base_cost=1
        )

    def get_max_energy_bonus(self):
        """
        Gibt den Bonus für maximale Energie zurück

        Returns:
            int: Extra-Energie
        """
        # +10 maximale Energie pro Level
        return self.level * 10

    def get_regen_bonus(self):
        """
        Gibt den Regenerations-Bonus zurück

        Returns:
            float: Multiplikator (1.0 - 2.0)
        """
        # +10% Regeneration pro Level
        return 1.0 + (self.level * 0.1)

    def get_bonus(self):
        return self.get_max_energy_bonus()


class LuckSkill(Skill):
    """
    Glücks-Faktor: Erhöht Chance auf seltene und wertvolle Flaschen
    """

    def __init__(self):
        super().__init__(
            name="Glücks-Faktor",
            description="Erhöht die Chance auf seltene und wertvolle Flaschen",
            max_level=10,
            base_cost=2
        )

    def get_rare_chance_bonus(self):
        """
        Gibt den Bonus für seltene Flaschen zurück

        Returns:
            float: Multiplikator (1.0 - 2.5)
        """
        # +15% Chance pro Level
        return 1.0 + (self.level * 0.15)

    def get_value_bonus(self):
        """
        Gibt einen Wert-Bonus zurück

        Returns:
            float: Multiplikator (1.0 - 1.25)
        """
        # +2.5% Wert pro Level
        return 1.0 + (self.level * 0.025)

    def get_bonus(self):
        return self.get_rare_chance_bonus()


class NegotiationSkill(Skill):
    """
    Verhandlungs-Geschick: Bessere Preise beim Verkauf und Kauf
    """

    def __init__(self):
        super().__init__(
            name="Verhandlungs-Geschick",
            description="Bessere Preise beim Verkauf von Cannabis und Kauf von Upgrades",
            max_level=10,
            base_cost=2
        )

    def get_sell_bonus(self):
        """
        Gibt den Verkaufs-Bonus zurück

        Returns:
            float: Multiplikator (1.0 - 1.5)
        """
        # +5% Verkaufspreis pro Level
        return 1.0 + (self.level * 0.05)

    def get_buy_discount(self):
        """
        Gibt den Kauf-Rabatt zurück

        Returns:
            float: Rabatt (0.0 - 0.3 = 0-30%)
        """
        # 3% Rabatt pro Level
        return min(0.3, self.level * 0.03)

    def get_bonus(self):
        return self.get_sell_bonus()


class StealthSkill(Skill):
    """
    Stealth: Reduziert Polizei-Aufmerksamkeit und Verhaftungsrisiko
    """

    def __init__(self):
        super().__init__(
            name="Stealth",
            description="Reduziert Polizei-Aufmerksamkeit beim Cannabis-Anbau und -Verkauf",
            max_level=10,
            base_cost=2
        )

    def get_detection_reduction(self):
        """
        Gibt die Reduktion der Entdeckungs-Chance zurück

        Returns:
            float: Reduktion (0.0 - 0.5 = 0-50%)
        """
        # 5% weniger Entdeckung pro Level
        return min(0.5, self.level * 0.05)

    def get_escape_bonus(self):
        """
        Gibt den Flucht-Bonus zurück

        Returns:
            float: Multiplikator (1.0 - 2.0)
        """
        # +10% Flucht-Chance pro Level
        return 1.0 + (self.level * 0.1)

    def get_suspicion_decay(self):
        """
        Gibt den Verdachts-Abbau-Bonus zurück

        Returns:
            float: Multiplikator (1.0 - 2.5)
        """
        # +15% schnellerer Verdachts-Abbau pro Level
        return 1.0 + (self.level * 0.15)

    def get_bonus(self):
        return self.get_detection_reduction()


class SkillManager:
    """
    Verwaltet alle Skills des Spielers
    """

    def __init__(self):
        """Initialisiert den Skill-Manager"""
        self.skill_points = 0
        self.total_skill_points_earned = 0

        # Alle verfügbaren Skills
        self.skills = {
            "collection_speed": CollectionSpeedSkill(),
            "energy_efficiency": EnergyEfficiencySkill(),
            "luck": LuckSkill(),
            "negotiation": NegotiationSkill(),
            "stealth": StealthSkill(),
        }

    def add_skill_points(self, points):
        """
        Fügt Skill-Punkte hinzu

        Args:
            points (int): Anzahl der Punkte
        """
        if points > 0:
            self.skill_points += points
            self.total_skill_points_earned += points

    def get_skill(self, skill_id):
        """
        Gibt einen Skill zurück

        Args:
            skill_id (str): ID des Skills

        Returns:
            Skill: Der Skill oder None
        """
        return self.skills.get(skill_id)

    def can_upgrade_skill(self, skill_id):
        """
        Prüft ob ein Skill verbessert werden kann

        Args:
            skill_id (str): ID des Skills

        Returns:
            bool: True wenn möglich
        """
        skill = self.get_skill(skill_id)
        if not skill:
            return False
        return skill.can_upgrade(self.skill_points)

    def upgrade_skill(self, skill_id):
        """
        Verbessert einen Skill

        Args:
            skill_id (str): ID des Skills

        Returns:
            bool: True wenn erfolgreich
        """
        skill = self.get_skill(skill_id)
        if not skill:
            return False

        if not skill.can_upgrade(self.skill_points):
            return False

        cost = skill.get_upgrade_cost()
        if skill.upgrade():
            self.skill_points -= cost
            return True

        return False

    def get_all_skills(self):
        """
        Gibt alle Skills zurück

        Returns:
            dict: Alle Skills
        """
        return self.skills

    def get_stats(self):
        """
        Gibt Statistiken zurück

        Returns:
            dict: Statistiken
        """
        stats = {
            "skill_points": self.skill_points,
            "total_skill_points_earned": self.total_skill_points_earned,
            "skills": {}
        }

        for skill_id, skill in self.skills.items():
            stats["skills"][skill_id] = {
                "name": skill.name,
                "level": skill.level,
                "max_level": skill.max_level,
                "bonus": skill.get_bonus(),
                "upgrade_cost": skill.get_upgrade_cost(),
            }

        return stats

    def to_dict(self):
        """Serialisiert den Skill-Manager"""
        return {
            "skill_points": self.skill_points,
            "total_skill_points_earned": self.total_skill_points_earned,
            "skills": {skill_id: skill.to_dict() for skill_id, skill in self.skills.items()}
        }

    def from_dict(self, data):
        """Lädt den Skill-Manager aus Daten"""
        self.skill_points = data.get("skill_points", 0)
        self.total_skill_points_earned = data.get("total_skill_points_earned", 0)

        skills_data = data.get("skills", {})
        for skill_id, skill_data in skills_data.items():
            if skill_id in self.skills:
                self.skills[skill_id].from_dict(skill_data)
