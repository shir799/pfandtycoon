"""
Version-Migration für Spielstände
Ermöglicht die Konvertierung alter Spielstände zu neuen Versionen
"""

from typing import Dict, Any, Callable, Optional
from packaging import version


class SaveMigration:
    """Verwaltet Migrations zwischen verschiedenen Save-Versionen"""

    # Aktuelle Version
    CURRENT_VERSION = "1.0.0"

    # Migration-Funktionen: von_version -> migration_function
    MIGRATIONS: Dict[str, Callable] = {}

    @staticmethod
    def register_migration(from_version: str, to_version: str):
        """
        Decorator zum Registrieren einer Migration-Funktion

        Args:
            from_version: Quell-Version
            to_version: Ziel-Version
        """
        def decorator(func: Callable):
            key = f"{from_version}->{to_version}"
            SaveMigration.MIGRATIONS[key] = func
            return func
        return decorator

    @staticmethod
    def needs_migration(save_version: str) -> bool:
        """
        Prüft ob ein Spielstand migriert werden muss

        Args:
            save_version: Version des Spielstands

        Returns:
            bool: True wenn Migration nötig
        """
        try:
            current = version.parse(SaveMigration.CURRENT_VERSION)
            save = version.parse(save_version)
            return save < current
        except:
            return True  # Bei Fehler lieber migrieren

    @staticmethod
    def can_migrate(save_version: str) -> bool:
        """
        Prüft ob ein Spielstand migriert werden kann

        Args:
            save_version: Version des Spielstands

        Returns:
            bool: True wenn Migration möglich
        """
        try:
            # Prüfe ob eine Migration-Kette existiert
            path = SaveMigration.get_migration_path(save_version, SaveMigration.CURRENT_VERSION)
            return path is not None
        except:
            return False

    @staticmethod
    def get_migration_path(from_version: str, to_version: str) -> Optional[list]:
        """
        Findet einen Migrations-Pfad zwischen zwei Versionen

        Args:
            from_version: Start-Version
            to_version: Ziel-Version

        Returns:
            Liste von Migrations-Schritten oder None
        """
        if from_version == to_version:
            return []

        # Einfache Implementierung: direkte Migration oder schrittweise
        # Für komplexere Szenarien könnte hier ein Graph-Algorithmus verwendet werden

        # Versuche direkte Migration
        direct_key = f"{from_version}->{to_version}"
        if direct_key in SaveMigration.MIGRATIONS:
            return [direct_key]

        # Versuche schrittweise Migration (für zukünftige Versionen)
        # TODO: Implementiere Pfadfindung für komplexe Migrations-Graphen

        return None

    @staticmethod
    def migrate(save_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Migriert einen Spielstand zur aktuellen Version

        Args:
            save_data: Zu migrierende Daten

        Returns:
            Dict: Migrierte Daten
        """
        save_version = save_data.get('version', '0.0.0')

        if not SaveMigration.needs_migration(save_version):
            return save_data

        # Hole Migrations-Pfad
        path = SaveMigration.get_migration_path(save_version, SaveMigration.CURRENT_VERSION)

        if path is None:
            raise ValueError(f"Keine Migration von {save_version} zu {SaveMigration.CURRENT_VERSION} möglich")

        # Führe Migrationen aus
        migrated_data = save_data.copy()

        for migration_key in path:
            migration_func = SaveMigration.MIGRATIONS[migration_key]
            migrated_data = migration_func(migrated_data)

        # Update Version
        migrated_data['version'] = SaveMigration.CURRENT_VERSION

        return migrated_data

    @staticmethod
    def get_migration_info(save_version: str) -> Dict[str, Any]:
        """
        Gibt Informationen über benötigte Migrationen zurück

        Args:
            save_version: Version des Spielstands

        Returns:
            Dict mit Migrations-Informationen
        """
        needs_migration = SaveMigration.needs_migration(save_version)
        can_migrate = SaveMigration.can_migrate(save_version)

        info = {
            'save_version': save_version,
            'current_version': SaveMigration.CURRENT_VERSION,
            'needs_migration': needs_migration,
            'can_migrate': can_migrate,
        }

        if needs_migration and can_migrate:
            path = SaveMigration.get_migration_path(save_version, SaveMigration.CURRENT_VERSION)
            info['migration_steps'] = len(path) if path else 0
            info['migration_path'] = path

        return info


# ========== BEISPIEL-MIGRATIONEN ==========
# Diese können als Vorlage für zukünftige Migrationen dienen

@SaveMigration.register_migration("0.9.0", "1.0.0")
def migrate_0_9_to_1_0(save_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Beispiel-Migration von 0.9.0 zu 1.0.0

    Änderungen:
    - Neues Achievements-System hinzugefügt
    - Neue Statistiken für Player
    """
    migrated = save_data.copy()

    # Füge Achievements hinzu falls nicht vorhanden
    if 'achievements' not in migrated:
        migrated['achievements'] = {
            'unlocked': [],
            'progress': {},
        }

    # Füge neue Statistiken hinzu
    if 'player' in migrated and 'statistics' in migrated['player']:
        stats = migrated['player']['statistics']
        if 'total_searches' not in stats:
            stats['total_searches'] = 0

    return migrated


@SaveMigration.register_migration("0.8.0", "0.9.0")
def migrate_0_8_to_0_9(save_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Beispiel-Migration von 0.8.0 zu 0.9.0

    Änderungen:
    - Story Engine hinzugefügt
    """
    migrated = save_data.copy()

    # Füge Story Engine hinzu falls nicht vorhanden
    if 'story_engine' not in migrated:
        migrated['story_engine'] = {
            'player_character': {
                'name': 'Max Müller',
                'age': 42,
                'backstory': {},
                'emotional_state': 'verzweifelt',
                'hoffnung': 10,
                'würde': 30,
                'gesundheit': 50,
                'moral_alignment': 'neutral',
                'moral_punkte': 0,
                'beziehungen': {},
                'gedanken': [],
                'tagebuch': [],
                'story_flags': [],
                'entscheidungen': [],
            },
            'current_phase': 'prolog',
            'day_counter': 0,
            'story_events': [],
            'active_quests': [],
            'completed_quests': [],
            'event_triggers': {},
            'npcs': {},
        }

    return migrated


# ========== UTILITY-FUNKTIONEN ==========

def create_default_save_data() -> Dict[str, Any]:
    """
    Erstellt einen Standard-Spielstand (für Debugging/Testing)

    Returns:
        Dict mit Standard-Daten
    """
    from datetime import datetime

    return {
        'version': SaveMigration.CURRENT_VERSION,
        'timestamp': datetime.now().isoformat(),
        'player': {
            'money': 0.0,
            'energy': 100,
            'max_energy': 100,
            'current_location': 'Zuhause',
            'inventory': {
                'bottles': [],
                'max_size': 50,
            },
            'statistics': {
                'total_bottles_collected': 0,
                'total_money_earned': 0.0,
                'days_played': 0,
                'total_searches': 0,
            }
        },
        'game_time': {
            'current_time': datetime(2024, 1, 1, 8, 0).isoformat(),
            'time_speed': 1.0,
        },
        'settings': {
            'music_volume': 0.7,
            'sfx_volume': 0.8,
            'language': 'de',
            'fullscreen': False,
        },
        'achievements': {
            'unlocked': [],
            'progress': {},
        }
    }


def validate_save_structure(save_data: Dict[str, Any]) -> tuple[bool, list[str]]:
    """
    Validiert die Struktur eines Spielstands

    Args:
        save_data: Zu validierende Daten

    Returns:
        Tuple (is_valid, errors)
    """
    errors = []

    # Prüfe erforderliche Top-Level-Felder
    required_fields = ['version', 'timestamp', 'player', 'game_time']
    for field in required_fields:
        if field not in save_data:
            errors.append(f"Fehlendes Feld: {field}")

    # Prüfe Player-Struktur
    if 'player' in save_data:
        player = save_data['player']
        required_player_fields = ['money', 'energy', 'inventory', 'statistics']
        for field in required_player_fields:
            if field not in player:
                errors.append(f"Fehlendes Player-Feld: {field}")

    # Prüfe GameTime-Struktur
    if 'game_time' in save_data:
        game_time = save_data['game_time']
        required_time_fields = ['current_time', 'time_speed']
        for field in required_time_fields:
            if field not in game_time:
                errors.append(f"Fehlendes GameTime-Feld: {field}")

    # Prüfe Version-Format
    if 'version' in save_data:
        try:
            version.parse(save_data['version'])
        except:
            errors.append(f"Ungültiges Versions-Format: {save_data['version']}")

    return len(errors) == 0, errors


def repair_save_data(save_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Versucht, einen beschädigten Spielstand zu reparieren

    Args:
        save_data: Zu reparierende Daten

    Returns:
        Dict: Reparierte Daten
    """
    from datetime import datetime

    repaired = save_data.copy()

    # Repariere fehlende Version
    if 'version' not in repaired:
        repaired['version'] = '0.0.0'  # Wird später migriert

    # Repariere fehlenden Zeitstempel
    if 'timestamp' not in repaired:
        repaired['timestamp'] = datetime.now().isoformat()

    # Repariere Player
    if 'player' not in repaired:
        default_save = create_default_save_data()
        repaired['player'] = default_save['player']
    else:
        # Repariere fehlende Player-Felder
        default_player = create_default_save_data()['player']
        for key, value in default_player.items():
            if key not in repaired['player']:
                repaired['player'][key] = value

    # Repariere GameTime
    if 'game_time' not in repaired:
        default_save = create_default_save_data()
        repaired['game_time'] = default_save['game_time']

    # Repariere Settings
    if 'settings' not in repaired:
        default_save = create_default_save_data()
        repaired['settings'] = default_save['settings']

    return repaired
