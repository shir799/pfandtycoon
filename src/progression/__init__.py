"""
Pfandtycoon - Progression System
Umfassendes System für Spieler-Fortschritt, Level, Skills, Upgrades, Perks und Milestones
"""

from .level_system import LevelSystem
from .skills import (
    SkillManager,
    CollectionSpeedSkill,
    EnergyEfficiencySkill,
    LuckSkill,
    NegotiationSkill,
    StealthSkill
)
from .upgrades import UpgradeManager, BagUpgrade, TransportUpgrade, EquipmentUpgrade, SecurityUpgrade
from .perks import PerkManager, Perk
from .milestones import MilestoneManager, Milestone


class ProgressionManager:
    """
    Zentrale Klasse die alle Progression-Systeme verwaltet und koordiniert
    """

    def __init__(self):
        """Initialisiert den Progression-Manager"""
        self.level_system = LevelSystem()
        self.skill_manager = SkillManager()
        self.upgrade_manager = UpgradeManager()
        self.perk_manager = PerkManager()
        self.milestone_manager = MilestoneManager()

    def handle_level_up(self, old_level, new_level):
        """
        Behandelt einen Level-Up und verteilt Belohnungen

        Args:
            old_level (int): Altes Level
            new_level (int): Neues Level

        Returns:
            dict: Belohnungen
        """
        rewards = self.level_system.get_level_up_rewards(new_level)

        # Skill-Punkte hinzufügen
        if rewards.get("skill_points", 0) > 0:
            self.skill_manager.add_skill_points(rewards["skill_points"])

        # Perk-Punkte hinzufügen
        if rewards.get("perk_points", 0) > 0:
            self.perk_manager.add_perk_points(rewards["perk_points"])

        return rewards

    def add_xp(self, source, multiplier=1.0, player_stats=None):
        """
        Fügt XP hinzu und behandelt Level-Ups

        Args:
            source (str): XP-Quelle
            multiplier (float): XP-Multiplikator
            player_stats (dict): Optional - Spieler-Stats für Milestone-Check

        Returns:
            dict: Informationen über XP-Gewinn und Level-Up
        """
        # Bonus durch Perks
        perk_effects = self.perk_manager.get_total_effects()
        xp_bonus = perk_effects.get("xp_bonus", 0)
        total_multiplier = multiplier * (1.0 + xp_bonus)

        # XP hinzufügen
        xp_gained, leveled_up, new_level = self.level_system.add_xp(source, total_multiplier)

        result = {
            "xp_gained": xp_gained,
            "leveled_up": leveled_up,
            "new_level": new_level,
            "rewards": {}
        }

        # Bei Level-Up: Belohnungen verteilen
        if leveled_up:
            old_level = new_level - 1  # Approximation, könnte auch mehrere Level sein
            for level in range(old_level + 1, new_level + 1):
                level_rewards = self.handle_level_up(old_level, level)
                # Rewards mergen
                for key, value in level_rewards.items():
                    if key in result["rewards"]:
                        result["rewards"][key] += value
                    else:
                        result["rewards"][key] = value
                old_level = level

        # Milestones checken wenn Stats gegeben
        if player_stats:
            newly_completed = self.milestone_manager.check_all_milestones(player_stats)
            if newly_completed:
                result["milestones_completed"] = newly_completed

        return result

    def check_milestones(self, player_stats):
        """
        Prüft Milestones und gibt Belohnungen aus

        Args:
            player_stats (dict): Spieler-Statistiken

        Returns:
            dict: Neu abgeschlossene Milestones und Belohnungen
        """
        newly_completed = self.milestone_manager.check_all_milestones(player_stats)

        result = {
            "completed": [],
            "rewards": {
                "xp": 0,
                "money": 0,
                "skill_points": 0,
                "perk_points": 0
            }
        }

        for milestone_id in newly_completed:
            rewards = self.milestone_manager.complete_milestone(milestone_id)
            milestone = self.milestone_manager.get_milestone(milestone_id)

            result["completed"].append({
                "id": milestone_id,
                "name": milestone.name,
                "description": milestone.description,
                "rewards": rewards
            })

            # Belohnungen addieren
            for key in result["rewards"]:
                if key in rewards:
                    result["rewards"][key] += rewards[key]

            # Skill- und Perk-Punkte direkt vergeben
            if rewards.get("skill_points", 0) > 0:
                self.skill_manager.add_skill_points(rewards["skill_points"])
            if rewards.get("perk_points", 0) > 0:
                self.perk_manager.add_perk_points(rewards["perk_points"])

        return result

    def get_all_bonuses(self):
        """
        Gibt alle aktiven Boni aus Skills, Upgrades und Perks zurück

        Returns:
            dict: Alle kombinierten Boni
        """
        bonuses = {
            "skills": {},
            "upgrades": {},
            "perks": {},
            "total": {}
        }

        # Skill-Boni
        for skill_id, skill in self.skill_manager.get_all_skills().items():
            if skill.level > 0:
                bonuses["skills"][skill_id] = skill.get_bonus()

        # Upgrade-Effekte
        bonuses["upgrades"] = self.upgrade_manager.get_total_effects()

        # Perk-Effekte
        bonuses["perks"] = self.perk_manager.get_total_effects()

        # Kombinierte Boni berechnen
        all_effects = [bonuses["upgrades"], bonuses["perks"]]
        for effects in all_effects:
            for key, value in effects.items():
                if key in bonuses["total"]:
                    if isinstance(value, (int, float)) and not isinstance(value, bool):
                        bonuses["total"][key] += value
                    else:
                        bonuses["total"][key] = value
                else:
                    bonuses["total"][key] = value

        return bonuses

    def get_complete_stats(self):
        """
        Gibt komplette Statistiken über alle Progression-Systeme zurück

        Returns:
            dict: Alle Statistiken
        """
        return {
            "level": self.level_system.get_stats(),
            "skills": self.skill_manager.get_stats(),
            "upgrades": self.upgrade_manager.get_stats(),
            "perks": self.perk_manager.get_stats(),
            "milestones": self.milestone_manager.get_stats(),
            "bonuses": self.get_all_bonuses()
        }

    def get_progression_summary(self):
        """
        Gibt eine Zusammenfassung des Spieler-Fortschritts zurück

        Returns:
            dict: Zusammenfassung
        """
        level_stats = self.level_system.get_stats()
        milestone_stats = self.milestone_manager.get_stats()
        skill_stats = self.skill_manager.get_stats()
        upgrade_stats = self.upgrade_manager.get_stats()
        perk_stats = self.perk_manager.get_stats()

        return {
            "level": level_stats["level"],
            "title": self.level_system.get_title(),
            "xp_progress": level_stats["xp_percentage"],
            "milestones_completed": milestone_stats["completed_milestones"],
            "milestones_total": milestone_stats["total_milestones"],
            "skill_points_available": skill_stats["skill_points"],
            "perk_points_available": perk_stats["perk_points"],
            "upgrades_owned": upgrade_stats["owned_upgrades"],
            "upgrades_total": upgrade_stats["total_upgrades"],
        }

    def to_dict(self):
        """Serialisiert das gesamte Progression-System"""
        return {
            "level_system": self.level_system.to_dict(),
            "skill_manager": self.skill_manager.to_dict(),
            "upgrade_manager": self.upgrade_manager.to_dict(),
            "perk_manager": self.perk_manager.to_dict(),
            "milestone_manager": self.milestone_manager.to_dict(),
        }

    def from_dict(self, data):
        """Lädt das gesamte Progression-System aus Daten"""
        if "level_system" in data:
            self.level_system.from_dict(data["level_system"])
        if "skill_manager" in data:
            self.skill_manager.from_dict(data["skill_manager"])
        if "upgrade_manager" in data:
            self.upgrade_manager.from_dict(data["upgrade_manager"])
        if "perk_manager" in data:
            self.perk_manager.from_dict(data["perk_manager"])
        if "milestone_manager" in data:
            self.milestone_manager.from_dict(data["milestone_manager"])


# Convenience Exports
__all__ = [
    'ProgressionManager',
    'LevelSystem',
    'SkillManager',
    'UpgradeManager',
    'PerkManager',
    'MilestoneManager',
    'CollectionSpeedSkill',
    'EnergyEfficiencySkill',
    'LuckSkill',
    'NegotiationSkill',
    'StealthSkill',
    'BagUpgrade',
    'TransportUpgrade',
    'EquipmentUpgrade',
    'SecurityUpgrade',
    'Perk',
    'Milestone',
]
