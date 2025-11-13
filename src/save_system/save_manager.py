"""
Haupt-Save-Manager für Pfandtycoon
Verwaltet Speichern, Laden, Auto-Save und Multiple Save-Slots
"""

import os
from pathlib import Path
from typing import Optional, Dict, Any, List, Tuple
from datetime import datetime
import threading
import time

from .serializer import GameStateSerializer
from .compressor import SaveCompressor
from .backup import BackupManager, BackupInfo
from .migration import SaveMigration, validate_save_structure, repair_save_data


class SaveSlot:
    """Repräsentiert einen Speicherslot"""

    def __init__(self, slot_number: int, save_directory: str):
        """
        Initialisiert einen Save-Slot

        Args:
            slot_number: Slot-Nummer (1-5)
            save_directory: Verzeichnis für Spielstände
        """
        self.slot_number = slot_number
        self.save_directory = Path(save_directory)
        self.save_file = self.save_directory / f"save_slot_{slot_number}.sav"
        self.info_file = self.save_directory / f"save_slot_{slot_number}_info.json"

    def exists(self) -> bool:
        """Prüft ob der Slot belegt ist"""
        return self.save_file.exists()

    def get_info(self) -> Optional['SaveInfo']:
        """
        Lädt Informationen über den Speicherstand

        Returns:
            SaveInfo oder None
        """
        if not self.exists():
            return None

        try:
            # Lade und dekomprimiere Speicherdaten
            with open(self.save_file, 'rb') as f:
                compressed_data = f.read()

            save_data = SaveCompressor.decompress_data(compressed_data)

            return SaveInfo(
                slot_number=self.slot_number,
                timestamp=save_data.get('timestamp'),
                version=save_data.get('version'),
                player_money=save_data.get('player', {}).get('money', 0),
                player_level=save_data.get('player', {}).get('statistics', {}).get('days_played', 0),
                location=save_data.get('player', {}).get('current_location', 'Unbekannt'),
                game_day=save_data.get('game_time', {}).get('current_time', ''),
                file_size=os.path.getsize(self.save_file)
            )

        except Exception as e:
            # Slot existiert aber ist beschädigt
            return SaveInfo(
                slot_number=self.slot_number,
                timestamp=None,
                version='Unknown',
                player_money=0,
                player_level=0,
                location='BESCHÄDIGT',
                game_day='',
                file_size=os.path.getsize(self.save_file) if self.exists() else 0,
                is_corrupted=True
            )

    def delete(self) -> bool:
        """Löscht den Speicherstand"""
        try:
            if self.save_file.exists():
                os.remove(self.save_file)
            if self.info_file.exists():
                os.remove(self.info_file)
            return True
        except:
            return False


class SaveInfo:
    """Informationen über einen Speicherstand"""

    def __init__(self, slot_number: int, timestamp: Optional[str], version: str,
                 player_money: float, player_level: int, location: str,
                 game_day: str, file_size: int, is_corrupted: bool = False):
        self.slot_number = slot_number
        self.timestamp = timestamp
        self.version = version
        self.player_money = player_money
        self.player_level = player_level
        self.location = location
        self.game_day = game_day
        self.file_size = file_size
        self.is_corrupted = is_corrupted

    def get_display_string(self) -> str:
        """Gibt eine formatierte String-Darstellung zurück"""
        if self.is_corrupted:
            return f"Slot {self.slot_number}: BESCHÄDIGT ({self.file_size / 1024:.1f} KB)"

        # Parse Datum
        try:
            dt = datetime.fromisoformat(self.timestamp)
            date_str = dt.strftime("%d.%m.%Y %H:%M")
        except:
            date_str = "Unbekannt"

        return (f"Slot {self.slot_number}: {self.location} | "
                f"{self.player_money:.2f}€ | Tag {self.player_level} | "
                f"{date_str}")

    def needs_migration(self) -> bool:
        """Prüft ob Migration nötig ist"""
        return SaveMigration.needs_migration(self.version)


class SaveManager:
    """Haupt-Manager für alle Save/Load-Operationen"""

    def __init__(self, save_directory: str = None):
        """
        Initialisiert den SaveManager

        Args:
            save_directory: Verzeichnis für Spielstände (optional)
        """
        # Standard-Verzeichnis: ~/.pfandtycoon/saves/
        if save_directory is None:
            home = Path.home()
            save_directory = home / ".pfandtycoon" / "saves"

        self.save_directory = Path(save_directory)
        self.save_directory.mkdir(parents=True, exist_ok=True)

        # Backup-Manager
        self.backup_manager = BackupManager(str(self.save_directory))

        # Slots (1-5)
        self.slots = {i: SaveSlot(i, str(self.save_directory)) for i in range(1, 6)}

        # Auto-Save
        self.auto_save_enabled = True
        self.auto_save_interval_seconds = 300  # 5 Minuten
        self.auto_save_slot = 0  # Slot 0 für Auto-Save
        self._auto_save_thread = None
        self._auto_save_running = False
        self._last_auto_save = None

        # Cloud-Save Vorbereitung
        self.cloud_save_enabled = False
        self.cloud_sync_callback = None

    # ========== SPEICHERN ==========

    def save_game(self, slot_number: int, player, game_time,
                  cannabis_system=None, story_engine=None,
                  settings=None, achievements=None,
                  create_backup: bool = True) -> Tuple[bool, str]:
        """
        Speichert das Spiel in einen Slot

        Args:
            slot_number: Slot-Nummer (1-5, 0 für Auto-Save)
            player: Player-Objekt
            game_time: GameTime-Objekt
            cannabis_system: CannabisSystem (optional)
            story_engine: StoryEngine (optional)
            settings: Einstellungen (optional)
            achievements: Achievements (optional)
            create_backup: Backup erstellen?

        Returns:
            Tuple (success, message)
        """
        try:
            # Validiere Slot-Nummer
            if slot_number < 0 or slot_number > 5:
                return False, "Ungültige Slot-Nummer"

            # Erstelle Backup falls gewünscht und Slot existiert
            slot = self.slots.get(slot_number) if slot_number > 0 else SaveSlot(0, str(self.save_directory))
            if create_backup and slot.exists():
                self.backup_manager.create_backup(str(slot.save_file), slot_number)

            # Serialisiere Spielstand
            save_data = GameStateSerializer.serialize_game_state(
                player=player,
                game_time=game_time,
                cannabis_system=cannabis_system,
                story_engine=story_engine,
                settings=settings,
                achievements=achievements
            )

            # Komprimiere Daten
            compressed_data = SaveCompressor.compress_data(save_data)

            # Erstelle Prüfsumme
            checksum = SaveCompressor.create_checksum(compressed_data)

            # Speichere Datei
            with open(slot.save_file, 'wb') as f:
                f.write(compressed_data)

            # Speichere Prüfsumme separat
            checksum_file = self.save_directory / f"save_slot_{slot_number}.checksum"
            with open(checksum_file, 'w') as f:
                f.write(checksum)

            # Hole Kompressionsstatistiken
            stats = SaveCompressor.get_compression_stats(save_data, compressed_data)

            # Update Auto-Save Zeit
            if slot_number == 0:
                self._last_auto_save = datetime.now()

            # Cloud-Sync (wenn aktiviert)
            if self.cloud_save_enabled and self.cloud_sync_callback:
                self._trigger_cloud_sync(slot_number)

            return True, (f"Spiel gespeichert in Slot {slot_number} "
                         f"({stats['compressed_size_bytes'] / 1024:.1f} KB, "
                         f"{stats['compression_ratio_percent']:.1f}% komprimiert)")

        except Exception as e:
            return False, f"Speichern fehlgeschlagen: {e}"

    def quick_save(self, player, game_time, **kwargs) -> Tuple[bool, str]:
        """
        Schnellspeicherung (Auto-Save Slot)

        Args:
            player: Player-Objekt
            game_time: GameTime-Objekt
            **kwargs: Weitere optionale Objekte

        Returns:
            Tuple (success, message)
        """
        return self.save_game(0, player, game_time, create_backup=False, **kwargs)

    # ========== LADEN ==========

    def load_game(self, slot_number: int, auto_migrate: bool = True) -> Tuple[bool, Any, str]:
        """
        Lädt ein Spiel aus einem Slot

        Args:
            slot_number: Slot-Nummer (1-5, 0 für Auto-Save)
            auto_migrate: Automatisch migrieren falls nötig?

        Returns:
            Tuple (success, game_data, message)
            game_data ist ein Tuple: (player, game_time, cannabis_system, story_engine, settings, achievements)
        """
        try:
            # Hole Slot
            slot = self.slots.get(slot_number) if slot_number > 0 else SaveSlot(0, str(self.save_directory))

            if not slot.exists():
                return False, None, "Speicherstand existiert nicht"

            # Lade Datei
            with open(slot.save_file, 'rb') as f:
                compressed_data = f.read()

            # Verifiziere Prüfsumme
            checksum_file = self.save_directory / f"save_slot_{slot_number}.checksum"
            if checksum_file.exists():
                with open(checksum_file, 'r') as f:
                    expected_checksum = f.read().strip()

                if not SaveCompressor.verify_checksum(compressed_data, expected_checksum):
                    # Versuche Auto-Recovery
                    success, msg = self.backup_manager.auto_recover_from_corruption(
                        slot_number, str(slot.save_file)
                    )
                    if success:
                        return self.load_game(slot_number, auto_migrate)
                    return False, None, f"Spielstand beschädigt und keine gültigen Backups: {msg}"

            # Dekomprimiere
            save_data = SaveCompressor.decompress_data(compressed_data)

            # Validiere Struktur
            is_valid, errors = validate_save_structure(save_data)
            if not is_valid:
                # Versuche zu reparieren
                save_data = repair_save_data(save_data)
                is_valid, errors = validate_save_structure(save_data)
                if not is_valid:
                    return False, None, f"Spielstand-Struktur ungültig: {', '.join(errors)}"

            # Migriere falls nötig
            if auto_migrate and SaveMigration.needs_migration(save_data.get('version', '0.0.0')):
                if not SaveMigration.can_migrate(save_data['version']):
                    return False, None, f"Migration von Version {save_data['version']} nicht möglich"

                # Erstelle Backup vor Migration
                self.backup_manager.create_backup(str(slot.save_file), slot_number)

                # Migriere
                save_data = SaveMigration.migrate(save_data)

            # Deserialisiere
            game_data = GameStateSerializer.deserialize_game_state(save_data)

            return True, game_data, "Spielstand geladen"

        except Exception as e:
            # Versuche Auto-Recovery bei jedem Fehler
            success, msg = self.backup_manager.auto_recover_from_corruption(
                slot_number, str(slot.save_file)
            )
            if success:
                return self.load_game(slot_number, auto_migrate)

            return False, None, f"Laden fehlgeschlagen: {e}"

    # ========== AUTO-SAVE ==========

    def start_auto_save(self, get_game_state_callback):
        """
        Startet Auto-Save Thread

        Args:
            get_game_state_callback: Funktion die Spielstand zurückgibt
                Muss zurückgeben: (player, game_time, cannabis_system, story_engine, settings, achievements)
        """
        if self._auto_save_running:
            return

        self._auto_save_running = True
        self._auto_save_thread = threading.Thread(
            target=self._auto_save_loop,
            args=(get_game_state_callback,),
            daemon=True
        )
        self._auto_save_thread.start()

    def stop_auto_save(self):
        """Stoppt Auto-Save Thread"""
        self._auto_save_running = False
        if self._auto_save_thread:
            self._auto_save_thread.join(timeout=2)

    def _auto_save_loop(self, get_game_state_callback):
        """Auto-Save Loop (läuft in eigenem Thread)"""
        while self._auto_save_running:
            time.sleep(1)  # Prüfe jede Sekunde

            # Prüfe ob Auto-Save nötig ist
            if not self.auto_save_enabled:
                continue

            now = datetime.now()
            if self._last_auto_save:
                delta = (now - self._last_auto_save).total_seconds()
                if delta < self.auto_save_interval_seconds:
                    continue

            # Hole Spielstand
            try:
                game_state = get_game_state_callback()
                if game_state:
                    player, game_time, cannabis_system, story_engine, settings, achievements = game_state
                    self.quick_save(
                        player=player,
                        game_time=game_time,
                        cannabis_system=cannabis_system,
                        story_engine=story_engine,
                        settings=settings,
                        achievements=achievements
                    )
            except Exception as e:
                print(f"Auto-Save fehlgeschlagen: {e}")

    # ========== SLOT-VERWALTUNG ==========

    def get_all_slots_info(self) -> List[SaveInfo]:
        """
        Gibt Informationen über alle Slots zurück

        Returns:
            Liste von SaveInfo-Objekten
        """
        infos = []
        for slot_number in range(1, 6):
            slot = self.slots[slot_number]
            info = slot.get_info()
            if info:
                infos.append(info)
        return infos

    def delete_slot(self, slot_number: int, delete_backups: bool = False) -> Tuple[bool, str]:
        """
        Löscht einen Speicherslot

        Args:
            slot_number: Slot-Nummer
            delete_backups: Auch Backups löschen?

        Returns:
            Tuple (success, message)
        """
        try:
            if slot_number < 1 or slot_number > 5:
                return False, "Ungültige Slot-Nummer"

            slot = self.slots[slot_number]
            if not slot.exists():
                return False, "Slot ist leer"

            # Lösche Slot
            slot.delete()

            # Lösche Backups falls gewünscht
            if delete_backups:
                count = self.backup_manager.delete_all_backups_for_slot(slot_number)
                return True, f"Slot {slot_number} und {count} Backups gelöscht"

            return True, f"Slot {slot_number} gelöscht"

        except Exception as e:
            return False, f"Löschen fehlgeschlagen: {e}"

    # ========== IMPORT/EXPORT ==========

    def export_save(self, slot_number: int, export_path: str) -> Tuple[bool, str]:
        """
        Exportiert einen Spielstand

        Args:
            slot_number: Slot-Nummer
            export_path: Ziel-Pfad

        Returns:
            Tuple (success, message)
        """
        try:
            slot = self.slots.get(slot_number) if slot_number > 0 else SaveSlot(0, str(self.save_directory))

            if not slot.exists():
                return False, "Speicherstand existiert nicht"

            # Kopiere Datei
            import shutil
            shutil.copy2(slot.save_file, export_path)

            return True, f"Spielstand nach {export_path} exportiert"

        except Exception as e:
            return False, f"Export fehlgeschlagen: {e}"

    def import_save(self, slot_number: int, import_path: str,
                   create_backup: bool = True) -> Tuple[bool, str]:
        """
        Importiert einen Spielstand

        Args:
            slot_number: Ziel-Slot
            import_path: Quell-Pfad
            create_backup: Backup von bestehendem Slot erstellen?

        Returns:
            Tuple (success, message)
        """
        try:
            if slot_number < 1 or slot_number > 5:
                return False, "Ungültige Slot-Nummer"

            if not os.path.exists(import_path):
                return False, "Import-Datei existiert nicht"

            slot = self.slots[slot_number]

            # Backup erstellen falls Slot belegt
            if create_backup and slot.exists():
                self.backup_manager.create_backup(str(slot.save_file), slot_number)

            # Kopiere Datei
            import shutil
            shutil.copy2(import_path, slot.save_file)

            # Verifiziere Import
            info = slot.get_info()
            if info and info.is_corrupted:
                return False, "Importierte Datei ist beschädigt"

            return True, f"Spielstand in Slot {slot_number} importiert"

        except Exception as e:
            return False, f"Import fehlgeschlagen: {e}"

    def export_to_string(self, slot_number: int) -> Tuple[bool, str, str]:
        """
        Exportiert einen Spielstand als Base64-String (für Teilen)

        Args:
            slot_number: Slot-Nummer

        Returns:
            Tuple (success, export_string, message)
        """
        try:
            slot = self.slots.get(slot_number) if slot_number > 0 else SaveSlot(0, str(self.save_directory))

            if not slot.exists():
                return False, "", "Speicherstand existiert nicht"

            # Lade und dekomprimiere
            with open(slot.save_file, 'rb') as f:
                compressed_data = f.read()

            save_data = SaveCompressor.decompress_data(compressed_data)

            # Komprimiere zu Base64
            export_string = SaveCompressor.compress_to_base64(save_data)

            return True, export_string, "Export erfolgreich"

        except Exception as e:
            return False, "", f"Export fehlgeschlagen: {e}"

    def import_from_string(self, slot_number: int, import_string: str,
                          create_backup: bool = True) -> Tuple[bool, str]:
        """
        Importiert einen Spielstand aus Base64-String

        Args:
            slot_number: Ziel-Slot
            import_string: Base64-String
            create_backup: Backup erstellen?

        Returns:
            Tuple (success, message)
        """
        try:
            if slot_number < 1 or slot_number > 5:
                return False, "Ungültige Slot-Nummer"

            # Dekomprimiere Base64
            save_data = SaveCompressor.decompress_from_base64(import_string)

            # Validiere
            is_valid, errors = validate_save_structure(save_data)
            if not is_valid:
                return False, f"Ungültige Daten: {', '.join(errors)}"

            # Backup erstellen falls Slot belegt
            slot = self.slots[slot_number]
            if create_backup and slot.exists():
                self.backup_manager.create_backup(str(slot.save_file), slot_number)

            # Komprimiere und speichere
            compressed_data = SaveCompressor.compress_data(save_data)

            with open(slot.save_file, 'wb') as f:
                f.write(compressed_data)

            return True, f"Spielstand in Slot {slot_number} importiert"

        except Exception as e:
            return False, f"Import fehlgeschlagen: {e}"

    # ========== CLOUD-SAVE ==========

    def enable_cloud_save(self, sync_callback):
        """
        Aktiviert Cloud-Save

        Args:
            sync_callback: Funktion für Cloud-Synchronisation
                Muss akzeptieren: (slot_number, save_data_bytes)
        """
        self.cloud_save_enabled = True
        self.cloud_sync_callback = sync_callback

    def disable_cloud_save(self):
        """Deaktiviert Cloud-Save"""
        self.cloud_save_enabled = False
        self.cloud_sync_callback = None

    def _trigger_cloud_sync(self, slot_number: int):
        """Triggert Cloud-Synchronisation"""
        try:
            slot = self.slots.get(slot_number) if slot_number > 0 else SaveSlot(0, str(self.save_directory))

            if slot.exists() and self.cloud_sync_callback:
                with open(slot.save_file, 'rb') as f:
                    save_data_bytes = f.read()

                self.cloud_sync_callback(slot_number, save_data_bytes)

        except Exception as e:
            print(f"Cloud-Sync fehlgeschlagen: {e}")

    # ========== STATISTIKEN ==========

    def get_statistics(self) -> Dict[str, Any]:
        """
        Gibt Statistiken über Spielstände zurück

        Returns:
            Dict mit Statistiken
        """
        occupied_slots = sum(1 for slot in self.slots.values() if slot.exists())
        total_size = sum(
            os.path.getsize(slot.save_file) for slot in self.slots.values() if slot.exists()
        )

        backup_stats = self.backup_manager.get_backup_statistics()

        return {
            'occupied_slots': occupied_slots,
            'total_size_mb': total_size / (1024 * 1024),
            'auto_save_enabled': self.auto_save_enabled,
            'auto_save_interval_minutes': self.auto_save_interval_seconds / 60,
            'last_auto_save': self._last_auto_save.isoformat() if self._last_auto_save else None,
            'backup_stats': backup_stats,
            'cloud_save_enabled': self.cloud_save_enabled,
        }
