"""
Asset Manager für Pfandtycoon
Verwaltet das Laden, Cachen und Abrufen von prozedural generierten Assets
"""

import pygame
from typing import Dict, Optional, Tuple, Any
from enum import Enum


class AssetType(Enum):
    """Asset-Typen"""
    BOTTLE = "bottle"
    CHARACTER = "character"
    NPC = "npc"
    CANNABIS = "cannabis"
    UI_ICON = "ui_icon"
    BACKGROUND = "background"
    PARTICLE = "particle"
    ITEM = "item"


class AssetManager:
    """Zentrale Asset-Verwaltung mit Caching"""

    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance

    def __init__(self):
        if self._initialized:
            return

        self._initialized = True
        self.cache: Dict[str, pygame.Surface] = {}
        self.generators = {}

        # Statistiken
        self.cache_hits = 0
        self.cache_misses = 0

    def register_generator(self, asset_type: AssetType, generator):
        """Registriert einen Asset-Generator"""
        self.generators[asset_type] = generator

    def get_asset(self, asset_type: AssetType, asset_id: str,
                  size: Optional[Tuple[int, int]] = None,
                  **kwargs) -> pygame.Surface:
        """
        Gibt ein Asset zurück (aus Cache oder generiert neu)

        Args:
            asset_type: Typ des Assets
            asset_id: Eindeutige ID des Assets
            size: Größe des Assets (Breite, Höhe)
            **kwargs: Zusätzliche Parameter für die Generierung
        """
        # Cache-Key erstellen
        cache_key = self._create_cache_key(asset_type, asset_id, size, **kwargs)

        # Prüfe Cache
        if cache_key in self.cache:
            self.cache_hits += 1
            return self.cache[cache_key]

        # Asset generieren
        self.cache_misses += 1
        asset = self._generate_asset(asset_type, asset_id, size, **kwargs)

        # In Cache speichern
        self.cache[cache_key] = asset

        return asset

    def _create_cache_key(self, asset_type: AssetType, asset_id: str,
                         size: Optional[Tuple[int, int]], **kwargs) -> str:
        """Erstellt einen eindeutigen Cache-Key"""
        key_parts = [asset_type.value, asset_id]

        if size:
            key_parts.append(f"{size[0]}x{size[1]}")

        # Füge kwargs sortiert hinzu
        for k, v in sorted(kwargs.items()):
            key_parts.append(f"{k}={v}")

        return ":".join(key_parts)

    def _generate_asset(self, asset_type: AssetType, asset_id: str,
                       size: Optional[Tuple[int, int]], **kwargs) -> pygame.Surface:
        """Generiert ein Asset"""
        generator = self.generators.get(asset_type)

        if generator is None:
            # Fallback: Platzhalter-Surface
            return self._create_placeholder(size or (32, 32), asset_id)

        return generator.generate(asset_id, size, **kwargs)

    def _create_placeholder(self, size: Tuple[int, int], label: str) -> pygame.Surface:
        """Erstellt einen Platzhalter wenn kein Generator verfügbar ist"""
        surface = pygame.Surface(size, pygame.SRCALPHA)
        surface.fill((100, 100, 100))

        # Rahmen
        pygame.draw.rect(surface, (200, 200, 200), surface.get_rect(), 2)

        # Text (falls klein genug)
        if size[0] >= 40 and size[1] >= 20:
            font = pygame.font.Font(None, 16)
            text = font.render(label[:8], True, (255, 255, 255))
            text_rect = text.get_rect(center=(size[0]//2, size[1]//2))
            surface.blit(text, text_rect)

        return surface

    def preload_assets(self, asset_list: list):
        """Lädt eine Liste von Assets vor"""
        for asset_info in asset_list:
            asset_type = asset_info.get('type')
            asset_id = asset_info.get('id')
            size = asset_info.get('size')
            kwargs = {k: v for k, v in asset_info.items()
                     if k not in ['type', 'id', 'size']}

            self.get_asset(asset_type, asset_id, size, **kwargs)

    def clear_cache(self):
        """Leert den Cache"""
        self.cache.clear()
        self.cache_hits = 0
        self.cache_misses = 0

    def get_cache_info(self) -> Dict[str, Any]:
        """Gibt Cache-Statistiken zurück"""
        total = self.cache_hits + self.cache_misses
        hit_rate = (self.cache_hits / total * 100) if total > 0 else 0

        return {
            'size': len(self.cache),
            'hits': self.cache_hits,
            'misses': self.cache_misses,
            'hit_rate': hit_rate
        }

    def scale_asset(self, asset: pygame.Surface,
                   scale_factor: float) -> pygame.Surface:
        """Skaliert ein Asset"""
        new_size = (
            int(asset.get_width() * scale_factor),
            int(asset.get_height() * scale_factor)
        )
        return pygame.transform.scale(asset, new_size)

    def tint_asset(self, asset: pygame.Surface,
                  color: Tuple[int, int, int],
                  intensity: float = 0.5) -> pygame.Surface:
        """Färbt ein Asset ein"""
        tinted = asset.copy()
        overlay = pygame.Surface(asset.get_size(), pygame.SRCALPHA)
        overlay.fill((*color, int(255 * intensity)))
        tinted.blit(overlay, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)
        return tinted

    def flip_asset(self, asset: pygame.Surface,
                  flip_x: bool = False,
                  flip_y: bool = False) -> pygame.Surface:
        """Spiegelt ein Asset"""
        return pygame.transform.flip(asset, flip_x, flip_y)

    def rotate_asset(self, asset: pygame.Surface, angle: float) -> pygame.Surface:
        """Rotiert ein Asset"""
        return pygame.transform.rotate(asset, angle)


# Globale Instanz
_asset_manager = None


def get_asset_manager() -> AssetManager:
    """Gibt die globale AssetManager-Instanz zurück"""
    global _asset_manager
    if _asset_manager is None:
        _asset_manager = AssetManager()
    return _asset_manager
