# Save-System Quick Start

## Schnellstart (5 Minuten Integration)

### 1. Installation

```bash
pip install packaging>=20.0
```

### 2. Import

```python
from save_system import SaveManager
```

### 3. Initialisierung

```python
# Im Game-Konstruktor
self.save_manager = SaveManager()
```

### 4. Speichern

```python
# Manuelles Speichern
success, message = self.save_manager.save_game(
    slot_number=1,
    player=self.player,
    game_time=self.game_time,
    # Optional:
    cannabis_system=self.cannabis_system,
    story_engine=self.story_engine,
    settings=self.settings,
    achievements=self.achievements
)

if success:
    print(f"✓ {message}")
else:
    print(f"✗ Fehler: {message}")
```

### 5. Laden

```python
success, game_data, message = self.save_manager.load_game(slot_number=1)

if success:
    # Entpacke Daten
    (player, game_time, cannabis_system,
     story_engine, settings, achievements) = game_data

    # Weise zu
    self.player = player
    self.game_time = game_time
    # ...
else:
    print(f"✗ Laden fehlgeschlagen: {message}")
```

### 6. Auto-Save aktivieren

```python
# Definiere Callback
def get_game_state():
    return (self.player, self.game_time, self.cannabis_system,
            self.story_engine, self.settings, self.achievements)

# Starte Auto-Save
self.save_manager.start_auto_save(get_game_state)

# Beim Beenden
self.save_manager.stop_auto_save()
```

## Häufige Anwendungsfälle

### Quick-Save/Quick-Load

```python
# Quick-Save (Slot 0, kein Backup)
self.save_manager.quick_save(
    player=self.player,
    game_time=self.game_time
)

# Quick-Load
success, game_data, msg = self.save_manager.load_game(slot_number=0)
```

### Slot-Auswahl anzeigen

```python
infos = self.save_manager.get_all_slots_info()

for info in infos:
    print(info.get_display_string())
    # z.B.: "Slot 1: Park | 150.50€ | Tag 10 | 15.11.2024 14:23"
```

### Export/Import (zum Teilen)

```python
# Export
success, export_string, msg = self.save_manager.export_to_string(slot_number=1)
# Zeige export_string dem Spieler zum Kopieren

# Import
success, msg = self.save_manager.import_from_string(
    slot_number=2,
    import_string=player_provided_string
)
```

### Backup wiederherstellen

```python
# Hole alle Backups
backups = self.save_manager.backup_manager.get_backups_for_slot(1)

for backup in backups:
    print(backup.get_display_string())
    # z.B.: "Slot 1 - vor 15 Minuten - 45.2 KB"

# Stelle letztes Backup wieder her
if backups:
    latest = backups[0]
    self.save_manager.backup_manager.restore_backup(
        backup_info=latest,
        target_file=f"/path/to/save_slot_1.sav"
    )
```

## Fehlerbehebung

### Problem: "Speicherstand beschädigt"

Das System versucht automatisch, von Backups wiederherzustellen. Falls das fehlschlägt:

```python
# Manuelles Recovery
success, msg = self.save_manager.backup_manager.auto_recover_from_corruption(
    slot_number=1,
    target_file="/path/to/save_slot_1.sav"
)
```

### Problem: "Migration fehlgeschlagen"

```python
# Prüfe Migrations-Info
from save_system.migration import SaveMigration

info = SaveMigration.get_migration_info("0.9.0")
print(info)
# {'needs_migration': True, 'can_migrate': True, 'migration_steps': 2}
```

### Problem: Auto-Save funktioniert nicht

```python
# Prüfe Status
stats = self.save_manager.get_statistics()
print(f"Auto-Save: {stats['auto_save_enabled']}")
print(f"Letztes Auto-Save: {stats['last_auto_save']}")

# Aktiviere falls nötig
self.save_manager.auto_save_enabled = True
```

## Konfiguration

### Auto-Save Intervall ändern

```python
# Standard: 300 Sekunden (5 Minuten)
self.save_manager.auto_save_interval_seconds = 600  # 10 Minuten
```

### Backup-Einstellungen

```python
backup_mgr = self.save_manager.backup_manager

# Mehr Backups behalten
backup_mgr.max_backups_per_slot = 10  # Standard: 5

# Backups länger behalten
backup_mgr.max_backup_age_days = 60  # Standard: 30
```

### Kompressionstufe

```python
from save_system.compressor import SaveCompressor

# Höhere Kompression (langsamer, kleinere Dateien)
SaveCompressor.COMPRESSION_LEVEL = 9  # Standard: 6

# Weniger Kompression (schneller, größere Dateien)
SaveCompressor.COMPRESSION_LEVEL = 3
```

## UI-Integration Beispiel

```python
class SaveMenu:
    def __init__(self, save_manager, game):
        self.save_manager = save_manager
        self.game = game

    def show_save_menu(self):
        """Zeige Save-Menü"""
        print("\n=== SPEICHERN ===")

        # Zeige Slots
        infos = self.save_manager.get_all_slots_info()
        for i in range(1, 6):
            info = next((inf for inf in infos if inf.slot_number == i), None)
            if info:
                print(f"{i}. {info.get_display_string()}")
            else:
                print(f"{i}. [Leer]")

        # Spieler wählt Slot
        choice = input("\nWähle Slot (1-5): ")
        slot = int(choice)

        # Speichere
        success, msg = self.save_manager.save_game(
            slot_number=slot,
            player=self.game.player,
            game_time=self.game.game_time
        )

        print(f"\n{msg}")

    def show_load_menu(self):
        """Zeige Load-Menü"""
        print("\n=== LADEN ===")

        # Zeige nur belegte Slots
        infos = self.save_manager.get_all_slots_info()

        if not infos:
            print("Keine Spielstände vorhanden")
            return

        for info in infos:
            print(f"{info.slot_number}. {info.get_display_string()}")
            if info.needs_migration():
                print("   ⚠ Benötigt Update")

        # Spieler wählt
        choice = input("\nWähle Slot: ")
        slot = int(choice)

        # Lade
        success, game_data, msg = self.save_manager.load_game(slot)

        if success:
            # Entpacke und weise zu
            (self.game.player, self.game.game_time,
             _, _, _, _) = game_data
            print(f"\n✓ {msg}")
        else:
            print(f"\n✗ {msg}")
```

## Cheat-Sheet

| Aktion | Code |
|--------|------|
| Speichern | `save_manager.save_game(1, player, game_time)` |
| Laden | `save_manager.load_game(1)` |
| Quick-Save | `save_manager.quick_save(player, game_time)` |
| Auto-Save starten | `save_manager.start_auto_save(callback)` |
| Slots anzeigen | `save_manager.get_all_slots_info()` |
| Slot löschen | `save_manager.delete_slot(1)` |
| Export | `save_manager.export_to_string(1)` |
| Import | `save_manager.import_from_string(1, string)` |
| Statistiken | `save_manager.get_statistics()` |
| Backups anzeigen | `backup_manager.get_backups_for_slot(1)` |

## Weitere Informationen

- Vollständige Dokumentation: `README.md`
- Beispiel-Code: `example_integration.py`
- Migrationen: `migration.py`
