"""
Pfandtycoon - Game Integration Layer
Verbindet alle Systeme nahtlos miteinander
"""

from typing import Dict, List, Any, Optional, Tuple
import random

from src.config import *


class SystemIntegrator:
    """
    Integriert alle Spielsysteme und verwaltet deren Interaktionen
    """

    def __init__(self, game_controller):
        self.controller = game_controller
        self.active_integrations = []

    def integrate_bottle_with_progression(self, bottles_found: int, total_value: float):
        """Integriert Flaschen-System mit Progression"""
        # Erfahrung basierend auf gefundenen Flaschen
        exp_gain = bottles_found * 10

        # Bonus für wertvollere Flaschen
        if total_value > 2.0:
            exp_gain = int(exp_gain * 1.5)

        self.controller.level_system.add_experience(exp_gain)

        # Prüfe Skills
        if self.controller.skill_tree.has_skill("efficient_search"):
            # Chance auf extra Flasche
            if random.random() < 0.15:
                return {"bonus_bottle": True}

        return {}

    def integrate_cannabis_with_story(self):
        """Integriert Cannabis-System mit Story-Events"""
        if not self.controller.cannabis_system.started:
            return

        # Story-Trigger basierend auf Cannabis-Fortschritt
        if self.controller.cannabis_system.first_harvest:
            self.controller.story_engine.trigger_event("first_harvest")

        if self.controller.cannabis_system.first_sale:
            self.controller.story_engine.trigger_event("first_sale")

        # Polizei-Heat triggert Story-Events
        heat = self.controller.cannabis_system.police_system.heat_level

        if heat > 50 and not self.controller.story_engine.has_seen_event("police_warning"):
            self.controller.story_engine.trigger_event("police_warning")

        if heat > 80 and not self.controller.story_engine.has_seen_event("police_investigation"):
            self.controller.story_engine.trigger_event("police_investigation")

    def integrate_npcs_with_events(self):
        """Integriert NPC-System mit Event-System"""
        # NPCs reagieren auf Events
        active_events = self.controller.event_manager.get_active_events()

        for event in active_events:
            if hasattr(event, "npc_reactions"):
                for npc_id, reaction in event.npc_reactions.items():
                    npc = self.controller.npc_manager.get_npc(npc_id)
                    if npc:
                        npc.add_reaction(reaction)

    def integrate_progression_with_all(self):
        """Integriert Progression-System mit allen anderen Systemen"""
        player = self.controller.player
        if not player:
            return

        # Level-Ups schalten Features frei
        level = self.controller.level_system.current_level

        # Cannabis-System ab Level 5
        if level >= 5 and not self.controller.cannabis_system.started:
            self.controller.story_engine.trigger_event("unlock_cannabis")

        # Erweiterte Locations ab Level 10
        if level >= 10:
            self._unlock_advanced_locations()

        # Skill-Effekte anwenden
        self._apply_skill_effects()

    def _unlock_advanced_locations(self):
        """Schaltet erweiterte Locations frei"""
        # Implementierung für erweiterte Locations
        pass

    def _apply_skill_effects(self):
        """Wendet Skill-Effekte an"""
        skills = self.controller.skill_tree

        # Energy-Bonus
        if skills.has_skill("endurance"):
            bonus = skills.get_skill_bonus("energy_max")
            self.controller.player.max_energy = int(MAX_ENERGY * (1 + bonus))

        # Inventory-Bonus
        if skills.has_skill("backpack_upgrade"):
            bonus = skills.get_skill_bonus("inventory_size")
            self.controller.player.inventory.max_size = int(MAX_INVENTORY_SIZE * (1 + bonus))

    def create_cross_system_event(self, event_type: str) -> Optional[Dict]:
        """
        Erstellt Events die mehrere Systeme betreffen
        """
        if event_type == "police_raid_bottles":
            # Polizei findet sowohl Flaschen als auch Cannabis
            return {
                "type": "police_raid",
                "affects": ["cannabis", "bottles"],
                "description": "Polizei-Razzia! Sie finden deine Cannabis-Pflanzen UND deine Flaschen-Sammlung!",
                "consequences": {
                    "lose_bottles": True,
                    "lose_cannabis": True,
                    "fine": 500.0
                }
            }

        elif event_type == "npc_bottle_deal":
            # NPC will Flaschen UND Cannabis kaufen
            return {
                "type": "special_deal",
                "affects": ["npc", "bottles", "cannabis"],
                "description": "Ein NPC bietet an, sowohl deine Flaschen als auch Cannabis zu kaufen!",
                "bonus_multiplier": 1.5
            }

        elif event_type == "story_milestone":
            # Story-Milestone schaltet Progression frei
            return {
                "type": "story_progression",
                "affects": ["story", "progression"],
                "description": "Du hast einen wichtigen Story-Punkt erreicht!",
                "rewards": {
                    "experience": 500,
                    "skill_point": 1,
                    "money": 100.0
                }
            }

        return None


class EventBridge:
    """
    Brücke zwischen verschiedenen Event-Systemen
    """

    @staticmethod
    def story_event_to_game_effect(story_event, game_controller):
        """Konvertiert Story-Event zu Spiel-Effekt"""
        effects = {}

        if hasattr(story_event, "money_change"):
            effects["money"] = story_event.money_change

        if hasattr(story_event, "reputation_change"):
            effects["reputation"] = story_event.reputation_change

        if hasattr(story_event, "unlock_feature"):
            effects["unlock"] = story_event.unlock_feature

        return effects

    @staticmethod
    def game_event_to_npc_reaction(game_event, npc_manager):
        """Konvertiert Spiel-Event zu NPC-Reaktion"""
        reactions = []

        if game_event.get("type") == "police_raid":
            # NPCs reagieren auf Polizei-Razzia
            for npc in npc_manager.get_all_npcs():
                if npc.personality == "cautious":
                    reactions.append({
                        "npc_id": npc.id,
                        "reaction": "scared",
                        "message": f"{npc.name} hat Angst und will nichts mehr mit dir zu tun haben!"
                    })

        return reactions

    @staticmethod
    def progression_milestone_to_story_unlock(milestone, story_engine):
        """Konvertiert Progression-Milestone zu Story-Unlock"""
        if milestone.id == "first_100_bottles":
            story_engine.unlock_chapter("bottle_master")

        elif milestone.id == "reach_level_10":
            story_engine.unlock_chapter("experienced_collector")


class DataSynchronizer:
    """
    Synchronisiert Daten zwischen Systemen
    """

    @staticmethod
    def sync_player_data(player, level_system, skill_tree):
        """Synchronisiert Spieler-Daten mit Progression"""
        # Level → Player Stats
        player.level = level_system.current_level

        # Skills → Player Bonuses
        player.search_bonus = skill_tree.get_skill_bonus("search_efficiency")
        player.value_bonus = skill_tree.get_skill_bonus("bottle_value")
        player.energy_bonus = skill_tree.get_skill_bonus("energy_max")

    @staticmethod
    def sync_cannabis_with_police(cannabis_system, police_system):
        """Synchronisiert Cannabis-System mit Polizei"""
        # Pflanzen-Anzahl → Police Heat
        plant_count = len(cannabis_system.growing_manager.get_all_plants())
        smell_level = cannabis_system.growing_manager.get_total_smell_level()

        base_risk = plant_count * 2 + smell_level
        police_system.base_risk_level = base_risk

    @staticmethod
    def sync_npc_relationships(npc_manager, player, story_engine):
        """Synchronisiert NPC-Beziehungen mit Story"""
        for npc in npc_manager.get_all_npcs():
            relationship = npc_manager.get_relationship_level(npc.id)

            # Story-Einfluss
            if relationship > 75:
                story_engine.unlock_dialogue(f"{npc.id}_friend")
            elif relationship < 25:
                story_engine.unlock_dialogue(f"{npc.id}_enemy")


class BalanceManager:
    """
    Verwaltet Balance zwischen verschiedenen Systemen
    """

    def __init__(self, game_controller):
        self.controller = game_controller

    def balance_income_sources(self) -> Dict[str, float]:
        """Balanciert Einkommensquellen"""
        # Berechne Einkommen aus verschiedenen Quellen
        bottle_income = self._calculate_bottle_income()
        cannabis_income = self._calculate_cannabis_income()

        total_income = bottle_income + cannabis_income

        # Wenn eine Quelle dominiert, reduziere Erträge
        if cannabis_income > bottle_income * 5:
            # Cannabis zu profitabel
            cannabis_multiplier = 0.8
        else:
            cannabis_multiplier = 1.0

        if bottle_income > cannabis_income * 3:
            # Flaschen zu profitabel
            bottle_multiplier = 0.9
        else:
            bottle_multiplier = 1.0

        return {
            "bottle_multiplier": bottle_multiplier,
            "cannabis_multiplier": cannabis_multiplier
        }

    def _calculate_bottle_income(self) -> float:
        """Berechnet durchschnittliches Flaschen-Einkommen"""
        player = self.controller.player
        if not player:
            return 0.0

        # Durchschnitt der letzten X Tage
        if player.days_played > 0:
            return player.total_money_earned / player.days_played

        return 0.0

    def _calculate_cannabis_income(self) -> float:
        """Berechnet durchschnittliches Cannabis-Einkommen"""
        cannabis = self.controller.cannabis_system
        if not cannabis.started:
            return 0.0

        stats = cannabis.dealing_manager.get_statistics()
        if stats["total_deals"] > 0:
            return stats["total_money"] / max(1, cannabis.current_day)

        return 0.0

    def adjust_difficulty_dynamically(self):
        """Passt Schwierigkeit dynamisch an"""
        player = self.controller.player
        if not player:
            return

        # Zu viel Geld? Erhöhe Kosten
        if player.money > 10000:
            self._increase_costs(1.2)

        # Zu wenig Geld? Erhöhe Erträge
        if player.money < 50 and player.days_played > 5:
            self._increase_rewards(1.3)

    def _increase_costs(self, multiplier: float):
        """Erhöht Kosten im Spiel"""
        # Implementierung
        pass

    def _increase_rewards(self, multiplier: float):
        """Erhöht Belohnungen im Spiel"""
        # Implementierung
        pass


class AchievementIntegration:
    """
    Integriert Achievements über alle Systeme hinweg
    """

    def __init__(self, game_controller):
        self.controller = game_controller
        self.achievements = self._create_achievements()

    def _create_achievements(self) -> Dict[str, Dict]:
        """Erstellt Cross-System Achievements"""
        return {
            "jack_of_all_trades": {
                "name": "Alleskönner",
                "description": "Verdiene 1000€ aus Flaschen UND Cannabis",
                "requirements": {
                    "bottle_income": 1000.0,
                    "cannabis_income": 1000.0
                },
                "reward": {"skill_points": 3}
            },
            "social_butterfly": {
                "name": "Sozialer Schmetterling",
                "description": "Erreiche Level 5 Freundschaft mit 5 NPCs",
                "requirements": {
                    "npc_friendships": 5
                },
                "reward": {"reputation": 50}
            },
            "story_master": {
                "name": "Story-Meister",
                "description": "Schließe alle Story-Kapitel ab",
                "requirements": {
                    "completed_chapters": "all"
                },
                "reward": {"money": 5000.0}
            },
            "completionist": {
                "name": "Komplettist",
                "description": "Erreiche alle Milestones im Spiel",
                "requirements": {
                    "all_milestones": True
                },
                "reward": {"special_ending": True}
            }
        }

    def check_achievements(self) -> List[str]:
        """Prüft alle Achievements"""
        unlocked = []

        for achievement_id, achievement in self.achievements.items():
            if self._check_achievement(achievement_id, achievement):
                unlocked.append(achievement_id)
                self._grant_achievement_reward(achievement["reward"])

        return unlocked

    def _check_achievement(self, achievement_id: str, achievement: Dict) -> bool:
        """Prüft ein einzelnes Achievement"""
        reqs = achievement["requirements"]

        if "bottle_income" in reqs and "cannabis_income" in reqs:
            bottle_income = self.controller.player.total_money_earned
            cannabis_stats = self.controller.cannabis_system.dealing_manager.get_statistics()
            cannabis_income = cannabis_stats.get("total_money", 0)

            return (bottle_income >= reqs["bottle_income"] and
                   cannabis_income >= reqs["cannabis_income"])

        # Weitere Achievement-Prüfungen...
        return False

    def _grant_achievement_reward(self, reward: Dict):
        """Gewährt Achievement-Belohnung"""
        if "skill_points" in reward:
            self.controller.skill_tree.skill_points += reward["skill_points"]

        if "reputation" in reward:
            self.controller.player.reputation += reward["reputation"]

        if "money" in reward:
            self.controller.player.money += reward["money"]


class TutorialIntegration:
    """
    Integriert Tutorial-System über alle Features
    """

    def __init__(self, game_controller):
        self.controller = game_controller
        self.tutorial_steps = self._create_tutorial_steps()
        self.current_step = 0

    def _create_tutorial_steps(self) -> List[Dict]:
        """Erstellt Tutorial-Schritte"""
        return [
            {
                "id": "welcome",
                "title": "Willkommen bei Pfandtycoon!",
                "text": "Sammle Flaschen, verdiene Geld und werde zum Pfand-König!",
                "action": "show_ui"
            },
            {
                "id": "search_bottles",
                "title": "Flaschen suchen",
                "text": "Gehe zu verschiedenen Orten und suche nach Pfandflaschen!",
                "action": "highlight_search",
                "completion_trigger": "bottles_found"
            },
            {
                "id": "return_bottles",
                "title": "Flaschen abgeben",
                "text": "Gehe zum Pfandautomaten und gib deine Flaschen ab!",
                "action": "highlight_automat",
                "completion_trigger": "bottles_returned"
            },
            {
                "id": "progression",
                "title": "Progression-System",
                "text": "Sammle Erfahrung, steige im Level auf und schalte Skills frei!",
                "action": "show_progression",
                "completion_trigger": "level_2"
            },
            {
                "id": "cannabis_intro",
                "title": "Cannabis-System",
                "text": "Ab Level 5 kannst du Cannabis anbauen und verkaufen!",
                "action": "show_cannabis",
                "completion_trigger": "level_5"
            }
        ]

    def update(self) -> Optional[Dict]:
        """Aktualisiert Tutorial"""
        if self.current_step >= len(self.tutorial_steps):
            return None

        step = self.tutorial_steps[self.current_step]

        # Prüfe Completion
        if self._check_step_completion(step):
            self.current_step += 1
            if self.current_step < len(self.tutorial_steps):
                return self.tutorial_steps[self.current_step]

        return step

    def _check_step_completion(self, step: Dict) -> bool:
        """Prüft ob Tutorial-Schritt abgeschlossen ist"""
        trigger = step.get("completion_trigger")

        if trigger == "bottles_found":
            return self.controller.player.total_bottles_collected > 0

        elif trigger == "bottles_returned":
            return self.controller.player.total_money_earned > 0

        elif trigger == "level_2":
            return self.controller.level_system.current_level >= 2

        elif trigger == "level_5":
            return self.controller.level_system.current_level >= 5

        return False
