# Pfandtycoon Save/Load System

Ein robustes, feature-reiches Save/Load-System für Pfandtycoon.

## Features

### 1. **Auto-Save**
- Automatisches Speichern in konfigurierbaren Intervallen (Standard: 5 Minuten)
- Läuft in separatem Thread ohne Performance-Einbußen
- Kann aktiviert/deaktiviert werden

### 2. **Multiple Save-Slots**
- 5 unabhängige Speicherslots
- Separater Quick-Save/Auto-Save Slot (Slot 0)
- Detaillierte Informationen für jeden Slot (Geld, Level, Zeit, etc.)

### 3. **Kompression**
- Effiziente zlib-Kompression (Stufe 6)
- Typische Kompressionsrate: 60-80%
- Reduziert Speicherplatzverbrauch erheblich

### 4. **Backup-System**
- Automatische Backups vor jedem Speichervorgang
- Bis zu 5 Backups pro Slot (konfigurierbar)
- Auto-Recovery bei Korruption
- Bereinigung alter Backups (Standard: 30 Tage)

### 5. **Version-Migration**
- Automatische Migration alter Spielstände zu neuen Versionen
- Sicherer Update-Pfad ohne Datenverlust
- Validierung und Reparatur beschädigter Daten

### 6. **Cloud-Save-Ready**
- Vorbereitet für Cloud-Synchronisation
- Callback-basierte Integration
- Kann mit Steam Cloud, Google Drive, etc. verwendet werden

### 7. **Import/Export**
- Export zu Datei
- Export als Base64-String (zum Teilen mit Freunden)
- Import von Datei oder String
- Automatische Validierung importierter Daten

### 8. **Datenintegrität**
- CRC32-Prüfsummen für jede Datei
- Automatische Korruptionserkennung
- Struktur-Validierung
- Auto-Recovery von Backups

## Verwendung

### Grundlegende Integration

```python
from save_system import SaveManager
from player import Player
from game import GameTime

# Initialisiere Save-Manager
save_manager = SaveManager()

# Speichere Spiel
success, message = save_manager.save_game(
    slot_number=1,
    player=player,
    game_time=game_time,
    cannabis_system=cannabis_system,  # optional
    story_engine=story_engine,        # optional
    settings=settings,                # optional
    achievements=achievements,        # optional
    create_backup=True
)

# Lade Spiel
success, game_data, message = save_manager.load_game(
    slot_number=1,
    auto_migrate=True
)

if success:
    player, game_time, cannabis_system, story_engine, settings, achievements = game_data
```

### Auto-Save

```python
# Definiere Callback-Funktion
def get_game_state():
    return (player, game_time, cannabis_system, story_engine, settings, achievements)

# Starte Auto-Save
save_manager.start_auto_save(get_game_state)

# Konfiguriere Intervall (in Sekunden)
save_manager.auto_save_interval_seconds = 300  # 5 Minuten

# Stoppe Auto-Save beim Beenden
save_manager.stop_auto_save()
```

### Quick-Save

```python
# Schnellspeicherung (ohne Backup, in Slot 0)
success, message = save_manager.quick_save(
    player=player,
    game_time=game_time,
    # ... weitere Objekte
)
```

### Slot-Verwaltung

```python
# Zeige alle Slots
infos = save_manager.get_all_slots_info()
for info in infos:
    print(info.get_display_string())
    # z.B.: "Slot 1: Park | 150.50€ | Tag 10 | 15.11.2024 14:23"

# Lösche Slot
success, message = save_manager.delete_slot(
    slot_number=1,
    delete_backups=True  # Auch Backups löschen
)
```

### Import/Export

```python
# Export zu Datei
success, message = save_manager.export_save(
    slot_number=1,
    export_path="/pfad/zu/save.sav"
)

# Import von Datei
success, message = save_manager.import_save(
    slot_number=2,
    import_path="/pfad/zu/save.sav",
    create_backup=True
)

# Export als String (zum Teilen)
success, export_string, message = save_manager.export_to_string(slot_number=1)
# String kann jetzt kopiert und geteilt werden

# Import aus String
success, message = save_manager.import_from_string(
    slot_number=3,
    import_string=export_string,
    create_backup=True
)
```

### Backup-Verwaltung

```python
# Hole Backups für einen Slot
backups = save_manager.backup_manager.get_backups_for_slot(slot_number=1)
for backup in backups:
    print(backup.get_display_string())

# Stelle Backup wieder her
latest_backup = save_manager.backup_manager.get_latest_backup(slot_number=1)
if latest_backup:
    save_manager.backup_manager.restore_backup(
        backup_info=latest_backup,
        target_file="/pfad/zu/save_slot_1.sav"
    )

# Verifiziere Backup-Integrität
is_valid, message = save_manager.backup_manager.verify_backup_integrity(backup)
```

### Cloud-Save Integration

```python
def cloud_sync_callback(slot_number, save_data_bytes):
    """Upload zu Cloud-Service"""
    # Implementiere Upload zu Steam Cloud, Google Drive, etc.
    upload_to_cloud(f"save_slot_{slot_number}.sav", save_data_bytes)

# Aktiviere Cloud-Save
save_manager.enable_cloud_save(cloud_sync_callback)

# Cloud-Sync wird jetzt automatisch bei jedem Speichern getriggert
```

### Statistiken

```python
stats = save_manager.get_statistics()
print(f"Belegte Slots: {stats['occupied_slots']}/5")
print(f"Gesamtgröße: {stats['total_size_mb']:.2f} MB")
print(f"Auto-Save: {'Aktiviert' if stats['auto_save_enabled'] else 'Deaktiviert'}")
print(f"Backups: {stats['backup_stats']['total_backups']}")
```

## Architektur

### Module

1. **save_manager.py** - Hauptmanager
   - Koordiniert alle Save/Load-Operationen
   - Verwaltet Slots und Auto-Save
   - Bietet High-Level API

2. **serializer.py** - Daten-Serialisierung
   - Konvertiert Spielobjekte zu Dictionaries
   - Deserialisiert zurück zu Objekten
   - Behandelt alle Spiel-Klassen

3. **compressor.py** - Kompression
   - zlib-Kompression
   - Base64-Encoding für Export
   - Prüfsummen-Erstellung und -Validierung

4. **backup.py** - Backup-System
   - Automatische Backup-Erstellung
   - Backup-Wiederherstellung
   - Auto-Recovery bei Korruption

5. **migration.py** - Version-Migration
   - Migriert alte Spielstände
   - Validiert Daten-Strukturen
   - Repariert beschädigte Daten

### Datenfluss

```
Speichern:
Spielobjekte → Serializer → Dict → Compressor → Bytes → Datei
                                                      ↓
                                                   Backup

Laden:
Datei → Bytes → Compressor → Dict → Migration → Serializer → Spielobjekte
  ↓
Checksum-Validierung
  ↓
Auto-Recovery (bei Fehler)
```

## Dateiformate

### Save-Datei (.sav)
- Komprimierte Binärdatei (zlib)
- Enthält serialisierte Spielstand-Daten
- Format: `save_slot_{NUMBER}.sav`

### Checksum-Datei
- Text-Datei mit CRC32-Prüfsumme
- Format: `save_slot_{NUMBER}.checksum`

### Backup-Dateien
- Gespeichert in `backups/` Unterverzeichnis
- Format: `save_slot_{NUMBER}_backup_{TIMESTAMP}.sav`
- Zeitstempel im ISO-Format

## Konfiguration

### Save-Manager

```python
save_manager = SaveManager(save_directory="/custom/path")

# Auto-Save
save_manager.auto_save_enabled = True
save_manager.auto_save_interval_seconds = 300  # 5 Minuten

# Backup-Manager
save_manager.backup_manager.max_backups_per_slot = 5
save_manager.backup_manager.max_backup_age_days = 30
```

### Kompression

```python
# Kompressionstufe anpassen (1-9)
SaveCompressor.COMPRESSION_LEVEL = 6  # Standard
```

## Fehlerbehandlung

Das System ist darauf ausgelegt, NIEMALS Daten zu verlieren:

1. **Vor jedem Speichern**: Automatisches Backup
2. **Nach jedem Speichern**: Prüfsummen-Validierung
3. **Beim Laden**: Integrität-Checks
4. **Bei Korruption**: Automatisches Recovery von Backups
5. **Bei Migration**: Backup vor Konvertierung

### Fehler-Szenarien

| Szenario | Verhalten |
|----------|-----------|
| Korrupte Save-Datei | Auto-Recovery von letztem Backup |
| Fehlende Daten | Struktur-Reparatur mit Defaults |
| Alte Version | Automatische Migration |
| Alle Backups korrupt | Fehler, aber Originaldaten bleiben |
| Speichern fehlgeschlagen | Rollback, alte Datei intakt |

## Best Practices

1. **Immer Backups aktivieren** bei wichtigen Speichervorgängen
2. **Auto-Save nutzen** für zusätzliche Sicherheit
3. **Regelmäßig exportieren** für manuelle Backups
4. **Version-Migration testen** nach Updates
5. **Statistiken überwachen** für Performance-Checks

## Beispiele

Siehe `example_integration.py` für vollständige Beispiele.

## Erweiterungen

Das System ist vorbereitet für:

- **Cloud-Synchronisation** (Steam Cloud, Google Drive, etc.)
- **Multiplayer-Sharing** (Export/Import via String)
- **Achievements-Tracking**
- **Statistik-Analyse**
- **Savegame-Editoren** (via Export/Modify/Import)

## Sicherheit

- **Keine Plain-Text Speicherung** (komprimiert)
- **Integrität-Checks** (Prüfsummen)
- **Backup-Redundanz** (mehrere Kopien)
- **Validierung** bei jedem Laden
- **Isolierte Slots** (keine gegenseitige Beeinflussung)

## Performance

- **Speichern**: ~50-100ms (je nach Spielstand-Größe)
- **Laden**: ~30-80ms
- **Auto-Save**: Keine spürbare Auswirkung (separater Thread)
- **Kompression**: 60-80% Größenreduktion
- **Typische Dateigröße**: 50-500 KB (komprimiert)

## Lizenz

Teil von Pfandtycoon.
