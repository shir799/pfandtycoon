"""
Backup-System für Spielstände
Erstellt automatische Backups und kann beschädigte Spielstände wiederherstellen
"""

import os
import shutil
from datetime import datetime
from typing import List, Optional, Dict, Any, Tuple
from pathlib import Path
import json


class BackupInfo:
    """Informationen über ein Backup"""

    def __init__(self, backup_path: str):
        self.backup_path = backup_path
        self.timestamp = None
        self.slot_number = None
        self.file_size = 0
        self.is_valid = False

        self._load_info()

    def _load_info(self):
        """Lädt Backup-Informationen"""
        try:
            # Parse Dateiname: save_slot_X_backup_TIMESTAMP.sav
            filename = os.path.basename(self.backup_path)
            parts = filename.replace('.sav', '').split('_')

            if len(parts) >= 5 and parts[3] == 'backup':
                self.slot_number = int(parts[2])
                timestamp_str = '_'.join(parts[4:])
                self.timestamp = datetime.fromisoformat(timestamp_str)

            # Dateigröße
            if os.path.exists(self.backup_path):
                self.file_size = os.path.getsize(self.backup_path)
                self.is_valid = True

        except Exception:
            self.is_valid = False

    def get_age_minutes(self) -> float:
        """Gibt das Alter des Backups in Minuten zurück"""
        if not self.timestamp:
            return float('inf')
        delta = datetime.now() - self.timestamp
        return delta.total_seconds() / 60

    def get_display_string(self) -> str:
        """Gibt eine formatierte String-Darstellung zurück"""
        if not self.is_valid:
            return "Ungültiges Backup"

        age = self.get_age_minutes()
        if age < 60:
            age_str = f"{int(age)} Minuten"
        elif age < 1440:  # 24 Stunden
            age_str = f"{int(age / 60)} Stunden"
        else:
            age_str = f"{int(age / 1440)} Tage"

        size_kb = self.file_size / 1024
        return f"Slot {self.slot_number} - vor {age_str} - {size_kb:.1f} KB"


class BackupManager:
    """Verwaltet Backups von Spielständen"""

    def __init__(self, save_directory: str):
        """
        Initialisiert den BackupManager

        Args:
            save_directory: Verzeichnis für Spielstände
        """
        self.save_directory = Path(save_directory)
        self.backup_directory = self.save_directory / "backups"

        # Erstelle Backup-Verzeichnis falls nötig
        self.backup_directory.mkdir(parents=True, exist_ok=True)

        # Konfiguration
        self.max_backups_per_slot = 5
        self.max_backup_age_days = 30

    def create_backup(self, save_file: str, slot_number: int) -> bool:
        """
        Erstellt ein Backup eines Spielstands

        Args:
            save_file: Pfad zur Speicherdatei
            slot_number: Slot-Nummer

        Returns:
            bool: True bei Erfolg
        """
        try:
            if not os.path.exists(save_file):
                return False

            # Erstelle Backup-Dateinamen mit Zeitstempel
            timestamp = datetime.now().isoformat().replace(':', '-')
            backup_name = f"save_slot_{slot_number}_backup_{timestamp}.sav"
            backup_path = self.backup_directory / backup_name

            # Kopiere Datei
            shutil.copy2(save_file, backup_path)

            # Bereinige alte Backups
            self._cleanup_old_backups(slot_number)

            return True

        except Exception as e:
            print(f"Backup-Erstellung fehlgeschlagen: {e}")
            return False

    def restore_backup(self, backup_info: BackupInfo, target_file: str) -> bool:
        """
        Stellt ein Backup wieder her

        Args:
            backup_info: Backup-Informationen
            target_file: Ziel-Datei

        Returns:
            bool: True bei Erfolg
        """
        try:
            if not backup_info.is_valid:
                return False

            if not os.path.exists(backup_info.backup_path):
                return False

            # Erstelle Backup der aktuellen Datei (falls vorhanden)
            if os.path.exists(target_file):
                emergency_backup = f"{target_file}.emergency_backup"
                shutil.copy2(target_file, emergency_backup)

            # Stelle Backup wieder her
            shutil.copy2(backup_info.backup_path, target_file)

            return True

        except Exception as e:
            print(f"Backup-Wiederherstellung fehlgeschlagen: {e}")
            return False

    def get_backups_for_slot(self, slot_number: int) -> List[BackupInfo]:
        """
        Gibt alle Backups für einen Slot zurück

        Args:
            slot_number: Slot-Nummer

        Returns:
            Liste von BackupInfo-Objekten, sortiert nach Zeitstempel (neueste zuerst)
        """
        backups = []

        try:
            # Finde alle Backup-Dateien für diesen Slot
            pattern = f"save_slot_{slot_number}_backup_*.sav"

            for backup_file in self.backup_directory.glob(pattern):
                backup_info = BackupInfo(str(backup_file))
                if backup_info.is_valid:
                    backups.append(backup_info)

            # Sortiere nach Zeitstempel (neueste zuerst)
            backups.sort(key=lambda b: b.timestamp, reverse=True)

        except Exception as e:
            print(f"Fehler beim Laden von Backups: {e}")

        return backups

    def get_latest_backup(self, slot_number: int) -> Optional[BackupInfo]:
        """
        Gibt das neueste Backup für einen Slot zurück

        Args:
            slot_number: Slot-Nummer

        Returns:
            BackupInfo oder None
        """
        backups = self.get_backups_for_slot(slot_number)
        return backups[0] if backups else None

    def _cleanup_old_backups(self, slot_number: int):
        """
        Löscht alte Backups basierend auf Konfiguration

        Args:
            slot_number: Slot-Nummer
        """
        try:
            backups = self.get_backups_for_slot(slot_number)

            # Lösche Backups die zu alt sind
            for backup in backups:
                age_days = backup.get_age_minutes() / 1440
                if age_days > self.max_backup_age_days:
                    os.remove(backup.backup_path)

            # Behalte nur die neuesten N Backups
            backups = self.get_backups_for_slot(slot_number)
            if len(backups) > self.max_backups_per_slot:
                for backup in backups[self.max_backups_per_slot:]:
                    os.remove(backup.backup_path)

        except Exception as e:
            print(f"Backup-Bereinigung fehlgeschlagen: {e}")

    def verify_backup_integrity(self, backup_info: BackupInfo) -> Tuple[bool, str]:
        """
        Verifiziert die Integrität eines Backups

        Args:
            backup_info: Zu verifizierendes Backup

        Returns:
            Tuple (is_valid, message)
        """
        try:
            if not backup_info.is_valid:
                return False, "Backup-Informationen ungültig"

            if not os.path.exists(backup_info.backup_path):
                return False, "Backup-Datei existiert nicht"

            # Versuche zu laden
            from .compressor import SaveCompressor

            with open(backup_info.backup_path, 'rb') as f:
                compressed_data = f.read()

            # Verifiziere Integrität
            if not SaveCompressor.verify_integrity(compressed_data):
                return False, "Backup-Daten beschädigt"

            return True, "Backup ist gültig"

        except Exception as e:
            return False, f"Verifizierung fehlgeschlagen: {e}"

    def auto_recover_from_corruption(self, slot_number: int, target_file: str) -> Tuple[bool, str]:
        """
        Versucht automatisch, von einem beschädigten Spielstand zu erholen

        Args:
            slot_number: Slot-Nummer
            target_file: Ziel-Datei

        Returns:
            Tuple (success, message)
        """
        try:
            # Hole alle Backups für diesen Slot
            backups = self.get_backups_for_slot(slot_number)

            if not backups:
                return False, "Keine Backups gefunden"

            # Versuche Backups in Reihenfolge (neueste zuerst)
            for backup in backups:
                is_valid, msg = self.verify_backup_integrity(backup)

                if is_valid:
                    # Stelle dieses Backup wieder her
                    if self.restore_backup(backup, target_file):
                        age = backup.get_age_minutes()
                        return True, f"Wiederhergestellt von Backup (vor {int(age)} Minuten)"

            return False, "Alle Backups sind beschädigt"

        except Exception as e:
            return False, f"Auto-Recovery fehlgeschlagen: {e}"

    def get_backup_statistics(self) -> Dict[str, Any]:
        """
        Gibt Statistiken über Backups zurück

        Returns:
            Dict mit Statistiken
        """
        try:
            all_backups = []
            for backup_file in self.backup_directory.glob("save_slot_*_backup_*.sav"):
                backup_info = BackupInfo(str(backup_file))
                if backup_info.is_valid:
                    all_backups.append(backup_info)

            total_size = sum(b.file_size for b in all_backups)

            # Gruppiere nach Slot
            slots = {}
            for backup in all_backups:
                slot = backup.slot_number
                if slot not in slots:
                    slots[slot] = []
                slots[slot].append(backup)

            return {
                'total_backups': len(all_backups),
                'total_size_mb': total_size / (1024 * 1024),
                'slots_with_backups': len(slots),
                'backups_per_slot': {slot: len(backups) for slot, backups in slots.items()},
                'oldest_backup': min(all_backups, key=lambda b: b.timestamp).timestamp if all_backups else None,
                'newest_backup': max(all_backups, key=lambda b: b.timestamp).timestamp if all_backups else None,
            }

        except Exception as e:
            return {'error': str(e)}

    def delete_all_backups_for_slot(self, slot_number: int) -> int:
        """
        Löscht alle Backups für einen Slot

        Args:
            slot_number: Slot-Nummer

        Returns:
            int: Anzahl gelöschter Backups
        """
        try:
            backups = self.get_backups_for_slot(slot_number)
            count = 0

            for backup in backups:
                try:
                    os.remove(backup.backup_path)
                    count += 1
                except:
                    pass

            return count

        except Exception:
            return 0

    def export_backup(self, backup_info: BackupInfo, export_path: str) -> bool:
        """
        Exportiert ein Backup zu einem anderen Ort

        Args:
            backup_info: Zu exportierendes Backup
            export_path: Ziel-Pfad

        Returns:
            bool: True bei Erfolg
        """
        try:
            if not backup_info.is_valid:
                return False

            shutil.copy2(backup_info.backup_path, export_path)
            return True

        except Exception as e:
            print(f"Backup-Export fehlgeschlagen: {e}")
            return False
