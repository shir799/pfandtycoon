"""
Pfandtycoon - Haupt-Game-Controller
Verwaltet den gesamten Spielablauf und koordiniert alle Systeme
"""

import pygame
from typing import Dict, List, Optional, Any
from datetime import datetime
import random

from src.config import *
from src.player import Player
from src.locations import LocationManager
from src.bottle_system import BottleSystem
from src.cannabis_system import CannabisSystem
from src.story.story_engine import StoryEngine
from src.ui.ui_manager import UIManager
from src.progression.level_system import LevelSystem
from src.progression.skills import SkillTree
from src.progression.upgrades import UpgradeManager
from src.progression.milestones import MilestoneTracker
from src.npcs.npc_system import NPCManager
from src.events.event_manager import EventManager
from src.save_system.save_manager import SaveManager


class GameTime:
    """Verwaltet die Spielzeit"""

    def __init__(self):
        self.current_time = datetime(2024, 1, 1, 8, 0)
        self.time_speed = MINUTES_PER_SECOND
        self.day_count = 0

    def update(self, delta_time: float):
        """Aktualisiert die Zeit"""
        from datetime import timedelta
        minutes_passed = delta_time * self.time_speed
        old_day = self.current_time.day
        self.current_time += timedelta(minutes=minutes_passed)

        # Prüfe ob neuer Tag
        if self.current_time.day != old_day:
            self.day_count += 1
            return True
        return False

    def get_hour(self) -> int:
        return self.current_time.hour

    def get_minute(self) -> int:
        return self.current_time.minute

    def get_day_of_week(self) -> int:
        return self.current_time.weekday()

    def get_day_name(self) -> str:
        return DAYS_OF_WEEK[self.get_day_of_week()]

    def is_weekend(self) -> bool:
        return self.get_day_of_week() >= 5

    def is_night(self) -> bool:
        hour = self.get_hour()
        return hour >= 22 or hour < 6

    def get_time_string(self) -> str:
        return self.current_time.strftime("%H:%M")

    def get_date_string(self) -> str:
        return self.current_time.strftime("%d.%m.%Y")

    def advance_to_next_day(self):
        from datetime import timedelta
        next_day = self.current_time + timedelta(days=1)
        self.current_time = next_day.replace(hour=8, minute=0, second=0)
        self.day_count += 1


class GameState:
    """Verwaltet den Spielzustand"""

    MENU = "menu"
    PLAYING = "playing"
    PAUSED = "paused"
    STORY = "story"
    SHOP = "shop"
    INVENTORY = "inventory"
    CANNABIS = "cannabis"
    NPC_INTERACTION = "npc_interaction"
    GAME_OVER = "game_over"

    def __init__(self):
        self.current_state = self.MENU
        self.previous_state = None

    def change_state(self, new_state: str):
        """Ändert den Spielzustand"""
        self.previous_state = self.current_state
        self.current_state = new_state

    def go_back(self):
        """Kehrt zum vorherigen Zustand zurück"""
        if self.previous_state:
            self.current_state = self.previous_state
            self.previous_state = None


class GameController:
    """
    Haupt-Game-Controller der alle Systeme koordiniert
    """

    def __init__(self):
        """Initialisiert den Game Controller"""
        # Core Systems
        self.player = None
        self.game_time = GameTime()
        self.game_state = GameState()

        # Game Systems
        self.bottle_system = BottleSystem()
        self.cannabis_system = CannabisSystem()
        self.location_manager = LocationManager()
        self.story_engine = StoryEngine()
        self.event_manager = EventManager()
        self.npc_manager = NPCManager()

        # Progression Systems
        self.level_system = LevelSystem()
        self.skill_tree = SkillTree()
        self.upgrade_manager = UpgradeManager()
        self.milestone_tracker = MilestoneTracker()

        # Save System
        self.save_manager = SaveManager()

        # UI System (wird später initialisiert mit screen)
        self.ui_manager = None

        # Game State
        self.running = False
        self.messages = []
        self.achievements_unlocked = []

    def initialize_player(self, name: str = "Spieler"):
        """Initialisiert den Spieler"""
        self.player = Player()
        self.player.name = name

        # Verbinde Player mit Progression-Systemen
        self.level_system.set_player(self.player)

    def initialize_ui(self, screen: pygame.Surface):
        """Initialisiert das UI-System"""
        self.ui_manager = UIManager(screen)

    def start_new_game(self, difficulty: str = "normal"):
        """Startet ein neues Spiel"""
        self.initialize_player()

        # Setze Schwierigkeitsgrad
        self.apply_difficulty(difficulty)

        # Starte Story
        self.story_engine.start_story()

        # Initialisiere Cannabis-System
        self.cannabis_system.start_operation(self.player.money)

        # Erste Events
        self.event_manager.initialize()

        # Tutorial-Flag
        self.player.data["tutorial_completed"] = False

        self.game_state.change_state(GameState.PLAYING)
        self.add_message("Willkommen bei Pfandtycoon!", COLOR_GOLD)

    def apply_difficulty(self, difficulty: str):
        """Wendet Schwierigkeitsgrad an"""
        if difficulty == "easy":
            self.player.money *= 1.5
            self.player.max_energy = 120
        elif difficulty == "hard":
            self.player.money *= 0.7
            self.player.max_energy = 80

    def load_game(self, save_slot: int = 0) -> bool:
        """Lädt ein gespeichertes Spiel"""
        try:
            save_data = self.save_manager.load_game(save_slot)

            if save_data:
                self._restore_from_save(save_data)
                self.game_state.change_state(GameState.PLAYING)
                self.add_message("Spiel geladen!", COLOR_GREEN)
                return True
            return False
        except Exception as e:
            print(f"Fehler beim Laden: {e}")
            return False

    def save_game(self, save_slot: int = 0) -> bool:
        """Speichert das aktuelle Spiel"""
        try:
            save_data = self._create_save_data()
            success = self.save_manager.save_game(save_data, save_slot)

            if success:
                self.add_message("Spiel gespeichert!", COLOR_GREEN)
            return success
        except Exception as e:
            print(f"Fehler beim Speichern: {e}")
            return False

    def _create_save_data(self) -> Dict[str, Any]:
        """Erstellt Save-Daten"""
        return {
            "version": "1.0.0",
            "timestamp": datetime.now().isoformat(),
            "player": self.player.to_dict() if self.player else {},
            "game_time": {
                "current_time": self.game_time.current_time.isoformat(),
                "day_count": self.game_time.day_count
            },
            "bottle_system": self.bottle_system.to_dict(),
            "cannabis_system": {
                "money": self.cannabis_system.money,
                "current_day": self.cannabis_system.current_day,
                "started": self.cannabis_system.started
            },
            "story": self.story_engine.to_dict(),
            "progression": {
                "level": self.level_system.to_dict(),
                "skills": self.skill_tree.to_dict(),
                "upgrades": self.upgrade_manager.to_dict(),
                "milestones": self.milestone_tracker.to_dict()
            },
            "npcs": self.npc_manager.to_dict(),
            "events": self.event_manager.to_dict()
        }

    def _restore_from_save(self, save_data: Dict[str, Any]):
        """Stellt Spiel aus Save-Daten wieder her"""
        # Player
        if "player" in save_data:
            self.initialize_player()
            self.player.from_dict(save_data["player"])

        # Game Time
        if "game_time" in save_data:
            gt = save_data["game_time"]
            self.game_time.current_time = datetime.fromisoformat(gt["current_time"])
            self.game_time.day_count = gt["day_count"]

        # Systems
        if "bottle_system" in save_data:
            self.bottle_system.from_dict(save_data["bottle_system"])

        if "story" in save_data:
            self.story_engine.from_dict(save_data["story"])

        if "progression" in save_data:
            prog = save_data["progression"]
            if "level" in prog:
                self.level_system.from_dict(prog["level"])
            if "skills" in prog:
                self.skill_tree.from_dict(prog["skills"])
            if "upgrades" in prog:
                self.upgrade_manager.from_dict(prog["upgrades"])
            if "milestones" in prog:
                self.milestone_tracker.from_dict(prog["milestones"])

        if "npcs" in save_data:
            self.npc_manager.from_dict(save_data["npcs"])

        if "events" in save_data:
            self.event_manager.from_dict(save_data["events"])

    def update(self, delta_time: float):
        """Aktualisiert alle Spielsysteme"""
        if self.game_state.current_state != GameState.PLAYING:
            return

        # Zeit aktualisieren
        new_day = self.game_time.update(delta_time)

        if new_day:
            self._handle_new_day()

        # Event-System
        events = self.event_manager.update(self.game_time.day_count)
        for event in events:
            self._handle_event(event)

        # Story-System
        self.story_engine.update(self.player)

        # NPC-System
        self.npc_manager.update(delta_time)

        # Milestone-System
        self._check_milestones()

        # Nachrichten aktualisieren
        self.messages = [msg for msg in self.messages if not msg.is_expired()]

    def _handle_new_day(self):
        """Behandelt neuen Tag"""
        # Cannabis-System
        if self.cannabis_system.started:
            events = self.cannabis_system.advance_day()
            for event in events:
                self.add_message(event, COLOR_YELLOW)

        # Event-System
        self.event_manager.trigger_daily_events(self.game_time.day_count)

        # NPC-System
        self.npc_manager.new_day()

        self.add_message(f"Neuer Tag: {self.game_time.get_day_name()}", COLOR_GREEN)

    def _handle_event(self, event):
        """Behandelt ein Event"""
        if hasattr(event, "message"):
            self.add_message(event.message, COLOR_YELLOW)

        if hasattr(event, "effects"):
            self._apply_event_effects(event.effects)

    def _apply_event_effects(self, effects: Dict):
        """Wendet Event-Effekte an"""
        if "money" in effects:
            self.player.money += effects["money"]
        if "energy" in effects:
            self.player.energy = min(self.player.max_energy,
                                    self.player.energy + effects["energy"])
        if "reputation" in effects:
            self.player.reputation += effects["reputation"]

    def _check_milestones(self):
        """Prüft Milestones"""
        if not self.player:
            return

        # Prüfe verschiedene Milestones
        player_stats = {
            "bottles_collected": self.player.total_bottles_collected,
            "money_earned": self.player.total_money_earned,
            "days_played": self.player.days_played,
            "level": self.level_system.current_level
        }

        unlocked = self.milestone_tracker.check_milestones(player_stats)

        for milestone in unlocked:
            self.add_message(f"Milestone erreicht: {milestone.name}!", COLOR_GOLD)
            if milestone.reward:
                self._apply_milestone_reward(milestone.reward)

    def _apply_milestone_reward(self, reward: Dict):
        """Wendet Milestone-Belohnung an"""
        if "money" in reward:
            self.player.money += reward["money"]
            self.add_message(f"+{reward['money']}€ Belohnung!", COLOR_GOLD)
        if "skill_points" in reward:
            self.skill_tree.skill_points += reward["skill_points"]
            self.add_message(f"+{reward['skill_points']} Skill-Punkte!", COLOR_GOLD)

    def add_message(self, text: str, color=COLOR_WHITE):
        """Fügt eine Nachricht hinzu"""
        from src.game import Message
        self.messages.append(Message(text, color))

    # === SPIELER-AKTIONEN ===

    def search_for_bottles(self) -> bool:
        """Sucht nach Flaschen"""
        if not self.player.has_energy(ENERGY_COST_SEARCH):
            self.add_message("Nicht genug Energie!", COLOR_RED)
            return False

        location = self.location_manager.get_location(self.player.current_location)

        if not location or not location.search_enabled:
            self.add_message("Hier kann man nicht suchen!", COLOR_RED)
            return False

        # Energie verbrauchen
        self.player.use_energy(ENERGY_COST_SEARCH)

        # Suchen mit Skill-Bonus
        search_bonus = self.skill_tree.get_skill_bonus("search_efficiency")
        success, bottles, msg = self.location_manager.search_current_location(
            self.player,
            self.game_time.is_weekend(),
            bonus_multiplier=1.0 + search_bonus
        )

        if not success or not bottles:
            self.add_message(msg or "Keine Flaschen gefunden!", COLOR_ORANGE)
            return False

        # Flaschen sammeln
        added, not_added = self.player.collect_bottles(bottles)

        if added > 0:
            total_value = sum(b.value for b in bottles[:added])
            self.add_message(f"{added} Flaschen gefunden! Wert: {total_value:.2f}€", COLOR_GREEN)

            # Erfahrung
            self.level_system.add_experience(added * 10)

            return True

        return False

    def return_bottles(self) -> bool:
        """Gibt Flaschen ab"""
        if self.player.current_location != "Pfandautomat":
            self.add_message("Du musst am Pfandautomaten sein!", COLOR_RED)
            return False

        if self.player.inventory.is_empty():
            self.add_message("Keine Flaschen zum Abgeben!", COLOR_ORANGE)
            return False

        count, money = self.player.return_bottles()

        # Skill-Bonus
        value_bonus = self.skill_tree.get_skill_bonus("bottle_value")
        bonus_money = money * value_bonus
        money += bonus_money

        self.player.money += bonus_money

        self.add_message(f"{count} Flaschen abgegeben! +{money:.2f}€", COLOR_GOLD)

        # Erfahrung
        self.level_system.add_experience(count * 5)

        return True

    def travel_to(self, location_name: str) -> bool:
        """Reist zu einer Location"""
        if not self.player.has_energy(ENERGY_COST_TRAVEL):
            self.add_message("Nicht genug Energie zum Reisen!", COLOR_RED)
            return False

        success, message = self.location_manager.travel_to(location_name, self.player)

        if success:
            self.player.use_energy(ENERGY_COST_TRAVEL)
            self.add_message(message, COLOR_GREEN)

            # NPC-Encounter-Chance
            if random.random() < 0.3:  # 30% Chance
                npc = self.npc_manager.get_random_npc_at_location(location_name)
                if npc:
                    self._trigger_npc_encounter(npc)

            return True
        else:
            self.add_message(message, COLOR_RED)
            return False

    def _trigger_npc_encounter(self, npc):
        """Triggert NPC-Begegnung"""
        self.game_state.change_state(GameState.NPC_INTERACTION)
        self.add_message(f"Du triffst {npc.name}!", COLOR_YELLOW)

    def sleep(self) -> bool:
        """Schläft bis zum nächsten Tag"""
        if self.player.current_location != "Zuhause":
            self.add_message("Du kannst nur Zuhause schlafen!", COLOR_RED)
            return False

        self.player.sleep()
        self.game_time.advance_to_next_day()
        self.player.increment_day()

        self._handle_new_day()

        self.add_message(f"Guten Morgen! {self.game_time.get_day_name()}", COLOR_GREEN)

        return True

    def get_status(self) -> Dict[str, Any]:
        """Gibt den aktuellen Spielstatus zurück"""
        return {
            "player": {
                "name": self.player.name if self.player else "N/A",
                "money": self.player.money if self.player else 0,
                "energy": self.player.energy if self.player else 0,
                "max_energy": self.player.max_energy if self.player else 0,
                "level": self.level_system.current_level,
                "experience": self.level_system.current_experience,
                "location": self.player.current_location if self.player else "N/A"
            },
            "time": {
                "time": self.game_time.get_time_string(),
                "date": self.game_time.get_date_string(),
                "day": self.game_time.get_day_name(),
                "is_weekend": self.game_time.is_weekend(),
                "is_night": self.game_time.is_night()
            },
            "game_state": self.game_state.current_state
        }

    def quit(self):
        """Beendet das Spiel"""
        self.running = False

        # Auto-Save
        if self.player and self.game_state.current_state == GameState.PLAYING:
            self.save_game(save_slot=-1)  # Auto-Save Slot
