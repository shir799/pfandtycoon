"""
Asset-System für Pfandtycoon
Prozedurale Generierung aller visuellen Assets
"""

from .asset_manager import AssetManager, AssetType, get_asset_manager
from .sprite_generator import SpriteGenerator
from .bottle_sprites import BottleSpriteGenerator
from .character_sprites import CharacterSpriteGenerator
from .cannabis_sprites import CannabisSpriteGenerator
from .ui_icons import UIIconGenerator
from .background_generator import BackgroundGenerator
from .particle_effects import (
    ParticleEffect, Particle,
    RainEffect, SnowEffect, SmokeEffect,
    SparkEffect, MoneyEffect, CollectionEffect,
    LevelUpEffect, ParticleEffectGenerator
)


def initialize_asset_system():
    """
    Initialisiert das Asset-System und registriert alle Generatoren
    """
    manager = get_asset_manager()

    # Registriere alle Generatoren
    manager.register_generator(AssetType.BOTTLE, BottleSpriteGenerator())
    manager.register_generator(AssetType.CHARACTER, CharacterSpriteGenerator())
    manager.register_generator(AssetType.CANNABIS, CannabisSpriteGenerator())
    manager.register_generator(AssetType.UI_ICON, UIIconGenerator())
    manager.register_generator(AssetType.BACKGROUND, BackgroundGenerator())
    manager.register_generator(AssetType.PARTICLE, ParticleEffectGenerator())

    return manager


# Convenience-Funktionen für häufig verwendete Assets
def get_bottle_sprite(bottle_type: str, size=(32, 48), condition=1.0):
    """Gibt ein Flaschen-Sprite zurück"""
    manager = get_asset_manager()
    return manager.get_asset(
        AssetType.BOTTLE,
        f"bottle_{bottle_type}",
        size,
        bottle_type=bottle_type,
        condition=condition
    )


def get_character_sprite(state: str = 'idle', size=(32, 48),
                        skin_tone=0, clothing_style='casual'):
    """Gibt ein Charakter-Sprite zurück"""
    manager = get_asset_manager()
    return manager.get_asset(
        AssetType.CHARACTER,
        f"character_{state}_{skin_tone}_{clothing_style}",
        size,
        state=state,
        skin_tone=skin_tone,
        clothing_style=clothing_style
    )


def get_cannabis_sprite(stage: str, size=(48, 64),
                       health=1.0, strain_color='green'):
    """Gibt ein Cannabis-Pflanzen-Sprite zurück"""
    manager = get_asset_manager()
    return manager.get_asset(
        AssetType.CANNABIS,
        f"cannabis_{stage}_{strain_color}",
        size,
        stage=stage,
        health=health,
        strain_color=strain_color
    )


def get_ui_icon(icon_type: str, size=(24, 24),
               color=(220, 220, 220), background=None):
    """Gibt ein UI-Icon zurück"""
    manager = get_asset_manager()
    return manager.get_asset(
        AssetType.UI_ICON,
        f"icon_{icon_type}",
        size,
        icon_type=icon_type,
        color=color,
        background=background
    )


def get_background(location_type: str, size=(800, 600),
                  time_of_day='day', weather='clear'):
    """Gibt einen Hintergrund zurück"""
    manager = get_asset_manager()
    return manager.get_asset(
        AssetType.BACKGROUND,
        f"bg_{location_type}_{time_of_day}_{weather}",
        size,
        location_type=location_type,
        time_of_day=time_of_day,
        weather=weather
    )


# Export aller wichtigen Klassen und Funktionen
__all__ = [
    # Core
    'AssetManager',
    'AssetType',
    'get_asset_manager',
    'initialize_asset_system',

    # Generators
    'SpriteGenerator',
    'BottleSpriteGenerator',
    'CharacterSpriteGenerator',
    'CannabisSpriteGenerator',
    'UIIconGenerator',
    'BackgroundGenerator',
    'ParticleEffectGenerator',

    # Particle Effects
    'ParticleEffect',
    'Particle',
    'RainEffect',
    'SnowEffect',
    'SmokeEffect',
    'SparkEffect',
    'MoneyEffect',
    'CollectionEffect',
    'LevelUpEffect',

    # Convenience Functions
    'get_bottle_sprite',
    'get_character_sprite',
    'get_cannabis_sprite',
    'get_ui_icon',
    'get_background',
]
