"""
Serialisierung und Deserialisierung von Spielstand-Daten
Konvertiert komplexe Python-Objekte in speicherbare Dictionaries
"""

from typing import Dict, Any, Optional, List
from datetime import datetime
from enum import Enum
import sys
import os

# Import von Spiel-Klassen
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))


class GameStateSerializer:
    """Serialisiert und deserialisiert den kompletten Spielzustand"""

    VERSION = "1.0.0"

    @staticmethod
    def serialize_game_state(player, game_time, cannabis_system=None,
                           story_engine=None, settings=None,
                           achievements=None) -> Dict[str, Any]:
        """
        Serialisiert den kompletten Spielzustand

        Args:
            player: Player-Objekt
            game_time: GameTime-Objekt
            cannabis_system: CannabisSystem-Objekt (optional)
            story_engine: StoryEngine-Objekt (optional)
            settings: Einstellungen-Dict (optional)
            achievements: Achievements-Dict (optional)

        Returns:
            Dict mit komplettem Spielzustand
        """
        save_data = {
            'version': GameStateSerializer.VERSION,
            'timestamp': datetime.now().isoformat(),
            'player': GameStateSerializer.serialize_player(player),
            'game_time': GameStateSerializer.serialize_game_time(game_time),
        }

        # Cannabis System (optional)
        if cannabis_system:
            save_data['cannabis_system'] = GameStateSerializer.serialize_cannabis_system(cannabis_system)

        # Story Engine (optional)
        if story_engine:
            save_data['story_engine'] = GameStateSerializer.serialize_story_engine(story_engine)

        # Einstellungen (optional)
        if settings:
            save_data['settings'] = settings

        # Achievements (optional)
        if achievements:
            save_data['achievements'] = achievements

        return save_data

    @staticmethod
    def serialize_player(player) -> Dict[str, Any]:
        """Serialisiert Player-Objekt"""
        return {
            'money': player.money,
            'energy': player.energy,
            'max_energy': player.max_energy,
            'current_location': player.current_location,
            'inventory': GameStateSerializer.serialize_inventory(player.inventory),
            'statistics': {
                'total_bottles_collected': player.total_bottles_collected,
                'total_money_earned': player.total_money_earned,
                'days_played': player.days_played,
                'total_searches': player.total_searches,
            }
        }

    @staticmethod
    def serialize_inventory(inventory) -> Dict[str, Any]:
        """Serialisiert Inventar"""
        bottles = []
        for bottle in inventory.bottles:
            bottles.append({
                'name': bottle.name,
                'value': bottle.value,
                'rarity': bottle.rarity,
                'description': getattr(bottle, 'description', '')
            })

        return {
            'bottles': bottles,
            'max_size': inventory.max_size,
        }

    @staticmethod
    def serialize_game_time(game_time) -> Dict[str, Any]:
        """Serialisiert GameTime-Objekt"""
        return {
            'current_time': game_time.current_time.isoformat(),
            'time_speed': game_time.time_speed,
        }

    @staticmethod
    def serialize_cannabis_system(cannabis_system) -> Dict[str, Any]:
        """Serialisiert CannabisSystem-Objekt"""
        return {
            'current_day': cannabis_system.current_day,
            'money': cannabis_system.money,
            'started': cannabis_system.started,
            'tutorial_completed': cannabis_system.tutorial_completed,
            'first_harvest': cannabis_system.first_harvest,
            'first_sale': cannabis_system.first_sale,
            'growing_manager': GameStateSerializer.serialize_growing_manager(cannabis_system.growing_manager),
            'dealing_manager': GameStateSerializer.serialize_dealing_manager(cannabis_system.dealing_manager),
            'police_system': GameStateSerializer.serialize_police_system(cannabis_system.police_system),
        }

    @staticmethod
    def serialize_growing_manager(growing_manager) -> Dict[str, Any]:
        """Serialisiert GrowingManager"""
        grow_spaces = []
        for space in growing_manager.grow_spaces:
            plants = []
            for plant in space.plants:
                plants.append({
                    'strain_id': plant.strain.strain_id,
                    'age': plant.age,
                    'stage': plant.stage,
                    'health': plant.health,
                    'watered_today': plant.watered_today,
                    'fed_today': plant.fed_today,
                })

            equipment = []
            for eq in space.equipment:
                # Speichere Equipment-Namen (wird später im Shop gesucht)
                equipment.append(eq.name)

            grow_spaces.append({
                'name': space.name,
                'max_plants': space.max_plants,
                'plants': plants,
                'equipment': equipment,
            })

        inventory = []
        for product in growing_manager.inventory:
            inventory.append({
                'strain_id': product.strain.strain_id,
                'amount': product.amount,
                'quality': product.quality.value if hasattr(product.quality, 'value') else str(product.quality),
                'thc_content': product.thc_content,
            })

        return {
            'grow_spaces': grow_spaces,
            'seeds': growing_manager.seeds,
            'inventory': inventory,
        }

    @staticmethod
    def serialize_dealing_manager(dealing_manager) -> Dict[str, Any]:
        """Serialisiert DealingManager"""
        active_customers = {}
        for customer_id, customer_data in dealing_manager.active_customers.items():
            active_customers[customer_id] = {
                'last_contact': customer_data.get('last_contact', 0),
                'trust': customer_data.get('trust', 0.5),
                'next_contact': customer_data.get('next_contact', 0),
            }

        # Serialisiere completed_deals
        completed_deals = []
        for deal in dealing_manager.completed_deals:
            completed_deals.append({
                'product_strain_id': deal.product.strain.strain_id,
                'product_amount': deal.product.amount,
                'negotiated_price': deal.negotiated_price,
            })

        return {
            'reputation': dealing_manager.reputation,
            'active_customers': active_customers,
            'total_money_earned': dealing_manager.total_money_earned,
            'completed_deals': completed_deals,
        }

    @staticmethod
    def serialize_police_system(police_system) -> Dict[str, Any]:
        """Serialisiert PoliceSystem"""
        stealth_upgrades = []
        for upgrade in police_system.stealth_upgrades:
            stealth_upgrades.append(upgrade.upgrade_id)

        return {
            'heat': police_system.heat,
            'suspicion': police_system.suspicion,
            'warnings_received': police_system.warnings_received,
            'times_arrested': police_system.times_arrested,
            'last_raid_day': police_system.last_raid_day,
            'stealth_upgrades': stealth_upgrades,
        }

    @staticmethod
    def serialize_story_engine(story_engine) -> Dict[str, Any]:
        """Serialisiert StoryEngine"""
        player_character = GameStateSerializer.serialize_player_character(story_engine.player)
        npcs = GameStateSerializer.serialize_npcs(story_engine.npcs)

        return {
            'player_character': player_character,
            'current_phase': story_engine.current_phase.value if hasattr(story_engine.current_phase, 'value') else str(story_engine.current_phase),
            'day_counter': story_engine.day_counter,
            'story_events': story_engine.story_events,
            'active_quests': story_engine.active_quests,
            'completed_quests': story_engine.completed_quests,
            'event_triggers': dict(story_engine.event_triggers),
            'npcs': npcs,
        }

    @staticmethod
    def serialize_player_character(player_character) -> Dict[str, Any]:
        """Serialisiert PlayerCharacter"""
        gedanken = []
        for gedanke in player_character.gedanken:
            gedanken.append({
                'text': gedanke['text'],
                'emotion': gedanke['emotion'].value if hasattr(gedanke['emotion'], 'value') else str(gedanke['emotion']),
                'zeitpunkt': gedanke['zeitpunkt'],
            })

        return {
            'name': player_character.name,
            'age': player_character.age,
            'backstory': player_character.backstory,
            'emotional_state': player_character.emotional_state.value if hasattr(player_character.emotional_state, 'value') else str(player_character.emotional_state),
            'hoffnung': player_character.hoffnung,
            'würde': player_character.würde,
            'gesundheit': player_character.gesundheit,
            'moral_alignment': player_character.moral_alignment.value if hasattr(player_character.moral_alignment, 'value') else str(player_character.moral_alignment),
            'moral_punkte': player_character.moral_punkte,
            'beziehungen': player_character.beziehungen,
            'gedanken': gedanken,
            'tagebuch': player_character.tagebuch,
            'story_flags': list(player_character.story_flags),
            'entscheidungen': player_character.entscheidungen,
        }

    @staticmethod
    def serialize_npcs(npcs) -> Dict[str, Any]:
        """Serialisiert NPCs"""
        npcs_data = {}
        for npc_id, npc in npcs.items():
            npcs_data[npc_id] = {
                'relationship_level': npc.relationship_level.value if hasattr(npc.relationship_level, 'value') else str(npc.relationship_level),
                'gespräche_count': npc.gespräche_count,
                'trust': npc.trust,
                'letzte_begegnung': npc.letzte_begegnung,
            }
        return npcs_data

    # ========== DESERIALISIERUNG ==========

    @staticmethod
    def deserialize_game_state(save_data: Dict[str, Any]):
        """
        Deserialisiert Spielstand-Daten zurück in Objekte

        Args:
            save_data: Gespeicherte Daten

        Returns:
            Tuple mit (player, game_time, cannabis_system, story_engine, settings, achievements)
        """
        # Import von Klassen
        from player import Player
        from game import GameTime
        from items import Inventory, Bottle

        # Player deserialisieren
        player = Player()
        player_data = save_data['player']
        player.money = player_data['money']
        player.energy = player_data['energy']
        player.max_energy = player_data['max_energy']
        player.current_location = player_data['current_location']

        # Statistiken
        stats = player_data['statistics']
        player.total_bottles_collected = stats['total_bottles_collected']
        player.total_money_earned = stats['total_money_earned']
        player.days_played = stats['days_played']
        player.total_searches = stats['total_searches']

        # Inventar deserialisieren
        inv_data = player_data['inventory']
        player.inventory = Inventory(inv_data['max_size'])
        for bottle_data in inv_data['bottles']:
            bottle = Bottle(
                name=bottle_data['name'],
                value=bottle_data['value'],
                rarity=bottle_data['rarity']
            )
            if 'description' in bottle_data:
                bottle.description = bottle_data['description']
            player.inventory.bottles.append(bottle)

        # GameTime deserialisieren
        game_time = GameTime()
        time_data = save_data['game_time']
        game_time.current_time = datetime.fromisoformat(time_data['current_time'])
        game_time.time_speed = time_data['time_speed']

        # Cannabis System (optional)
        cannabis_system = None
        if 'cannabis_system' in save_data:
            cannabis_system = GameStateSerializer.deserialize_cannabis_system(save_data['cannabis_system'])

        # Story Engine (optional)
        story_engine = None
        if 'story_engine' in save_data:
            story_engine = GameStateSerializer.deserialize_story_engine(save_data['story_engine'])

        # Einstellungen
        settings = save_data.get('settings', {})

        # Achievements
        achievements = save_data.get('achievements', {})

        return player, game_time, cannabis_system, story_engine, settings, achievements

    @staticmethod
    def deserialize_cannabis_system(data: Dict[str, Any]):
        """Deserialisiert CannabisSystem"""
        from cannabis_system import CannabisSystem
        from growing import GrowingManager, GrowSpace, Plant
        from dealing import DealingManager
        from police import PoliceSystem
        from strains import StrainDatabase, CannabisProduct, QualityLevel

        cannabis = CannabisSystem()
        cannabis.current_day = data['current_day']
        cannabis.money = data['money']
        cannabis.started = data['started']
        cannabis.tutorial_completed = data['tutorial_completed']
        cannabis.first_harvest = data['first_harvest']
        cannabis.first_sale = data['first_sale']

        # Growing Manager
        growing_data = data['growing_manager']
        cannabis.growing_manager.seeds = growing_data['seeds']

        # Grow Spaces
        cannabis.growing_manager.grow_spaces = []
        for space_data in growing_data['grow_spaces']:
            space = GrowSpace(space_data['name'], space_data['max_plants'])

            # Equipment
            from growing import EquipmentShop
            for eq_name in space_data['equipment']:
                # Finde Equipment nach Namen
                for eq_id, equipment in EquipmentShop.EQUIPMENT.items():
                    if equipment.name == eq_name:
                        space.add_equipment(equipment)
                        break

            # Plants
            for plant_data in space_data['plants']:
                strain = StrainDatabase.get_strain(plant_data['strain_id'])
                if strain:
                    plant = Plant(strain, space)
                    plant.age = plant_data['age']
                    plant.stage = plant_data['stage']
                    plant.health = plant_data['health']
                    plant.watered_today = plant_data['watered_today']
                    plant.fed_today = plant_data['fed_today']
                    space.plants.append(plant)

            cannabis.growing_manager.grow_spaces.append(space)

        # Inventory
        cannabis.growing_manager.inventory = []
        for product_data in growing_data['inventory']:
            strain = StrainDatabase.get_strain(product_data['strain_id'])
            if strain:
                product = CannabisProduct(
                    strain=strain,
                    amount=product_data['amount'],
                    quality=QualityLevel(product_data['quality']),
                    thc_content=product_data['thc_content']
                )
                cannabis.growing_manager.inventory.append(product)

        # Dealing Manager
        dealing_data = data['dealing_manager']
        cannabis.dealing_manager.reputation = dealing_data['reputation']
        cannabis.dealing_manager.total_money_earned = dealing_data['total_money_earned']

        # Active Customers
        from dealing import CustomerDatabase
        cannabis.dealing_manager.active_customers = {}
        for customer_id, customer_data in dealing_data['active_customers'].items():
            customer = CustomerDatabase.get_customer(customer_id)
            if customer:
                cannabis.dealing_manager.active_customers[customer_id] = {
                    'customer': customer,
                    'last_contact': customer_data['last_contact'],
                    'trust': customer_data['trust'],
                    'next_contact': customer_data['next_contact'],
                }

        # Completed Deals (nur für Statistiken, müssen nicht vollständig rekonstruiert werden)
        cannabis.dealing_manager.completed_deals = []

        # Police System
        police_data = data['police_system']
        cannabis.police_system.heat = police_data['heat']
        cannabis.police_system.suspicion = police_data['suspicion']
        cannabis.police_system.warnings_received = police_data['warnings_received']
        cannabis.police_system.times_arrested = police_data['times_arrested']
        cannabis.police_system.last_raid_day = police_data['last_raid_day']

        # Stealth Upgrades
        from police import StealthShop
        cannabis.police_system.stealth_upgrades = []
        for upgrade_id in police_data['stealth_upgrades']:
            upgrade = StealthShop.UPGRADES.get(upgrade_id)
            if upgrade:
                cannabis.police_system.stealth_upgrades.append(upgrade)

        return cannabis

    @staticmethod
    def deserialize_story_engine(data: Dict[str, Any]):
        """Deserialisiert StoryEngine"""
        from story.story_engine import StoryEngine, StoryPhase, EmotionalState, MoralAlignment
        from story.characters import get_character_manager

        story_engine = StoryEngine()
        story_engine.day_counter = data['day_counter']
        story_engine.current_phase = StoryPhase(data['current_phase'])
        story_engine.story_events = data['story_events']
        story_engine.active_quests = data['active_quests']
        story_engine.completed_quests = data['completed_quests']
        story_engine.event_triggers = data['event_triggers']

        # Player Character
        pc_data = data['player_character']
        story_engine.player.name = pc_data['name']
        story_engine.player.age = pc_data['age']
        story_engine.player.backstory = pc_data['backstory']
        story_engine.player.emotional_state = EmotionalState(pc_data['emotional_state'])
        story_engine.player.hoffnung = pc_data['hoffnung']
        story_engine.player.würde = pc_data['würde']
        story_engine.player.gesundheit = pc_data['gesundheit']
        story_engine.player.moral_alignment = MoralAlignment(pc_data['moral_alignment'])
        story_engine.player.moral_punkte = pc_data['moral_punkte']
        story_engine.player.beziehungen = pc_data['beziehungen']
        story_engine.player.tagebuch = pc_data['tagebuch']
        story_engine.player.story_flags = set(pc_data['story_flags'])
        story_engine.player.entscheidungen = pc_data['entscheidungen']

        # Gedanken
        story_engine.player.gedanken = []
        for gedanke_data in pc_data['gedanken']:
            story_engine.player.gedanken.append({
                'text': gedanke_data['text'],
                'emotion': EmotionalState(gedanke_data['emotion']),
                'zeitpunkt': gedanke_data['zeitpunkt'],
            })

        # NPCs
        from story.characters import RelationshipLevel
        npcs_data = data['npcs']
        for npc_id, npc_data in npcs_data.items():
            if npc_id in story_engine.npcs:
                npc = story_engine.npcs[npc_id]
                npc.relationship_level = RelationshipLevel(npc_data['relationship_level'])
                npc.gespräche_count = npc_data['gespräche_count']
                npc.trust = npc_data['trust']
                npc.letzte_begegnung = npc_data['letzte_begegnung']

        return story_engine
