"""
Pfandtycoon Save/Load System
Robustes Speichersystem mit Auto-Save, Multiple Slots, Kompression und Backup
"""

from .save_manager import SaveManager, SaveSlot, SaveInfo
from .serializer import GameStateSerializer
from .compressor import SaveCompressor
from .backup import BackupManager
from .migration import SaveMigration

__all__ = [
    'SaveManager',
    'SaveSlot',
    'SaveInfo',
    'GameStateSerializer',
    'SaveCompressor',
    'BackupManager',
    'SaveMigration',
]

__version__ = '1.0.0'
