"""
Beispiel-Integration des Save-Systems in Pfandtycoon
Zeigt wie das Save/Load-System verwendet wird
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from save_system import SaveManager
from player import Player
from game import GameTime


class GameWithSaveSystem:
    """Beispiel-Integration des Save-Systems in die Game-Klasse"""

    def __init__(self):
        # Initialisiere Save-Manager
        self.save_manager = SaveManager()

        # Spielobjekte
        self.player = None
        self.game_time = None
        self.cannabis_system = None
        self.story_engine = None
        self.settings = {
            'music_volume': 0.7,
            'sfx_volume': 0.8,
            'language': 'de',
            'fullscreen': False,
        }
        self.achievements = {
            'unlocked': [],
            'progress': {},
        }

        # Starte Auto-Save
        self.save_manager.start_auto_save(self.get_game_state_for_save)

    def new_game(self):
        """Startet ein neues Spiel"""
        self.player = Player()
        self.game_time = GameTime()

        # Optional: Cannabis System und Story Engine
        try:
            from cannabis_system import CannabisSystem
            self.cannabis_system = CannabisSystem()
        except:
            pass

        try:
            from story.story_engine import StoryEngine
            self.story_engine = StoryEngine()
        except:
            pass

        print("Neues Spiel gestartet!")

    def save_game(self, slot_number: int):
        """
        Speichert das Spiel

        Args:
            slot_number: Slot-Nummer (1-5)
        """
        success, message = self.save_manager.save_game(
            slot_number=slot_number,
            player=self.player,
            game_time=self.game_time,
            cannabis_system=self.cannabis_system,
            story_engine=self.story_engine,
            settings=self.settings,
            achievements=self.achievements,
            create_backup=True
        )

        if success:
            print(f"✓ {message}")
        else:
            print(f"✗ {message}")

        return success

    def load_game(self, slot_number: int):
        """
        Lädt das Spiel

        Args:
            slot_number: Slot-Nummer (1-5)
        """
        success, game_data, message = self.save_manager.load_game(
            slot_number=slot_number,
            auto_migrate=True
        )

        if success:
            # Entpacke Daten
            (self.player, self.game_time, self.cannabis_system,
             self.story_engine, self.settings, self.achievements) = game_data

            print(f"✓ {message}")
            print(f"  Geld: {self.player.money:.2f}€")
            print(f"  Ort: {self.player.current_location}")
            print(f"  Tage gespielt: {self.player.days_played}")
        else:
            print(f"✗ {message}")

        return success

    def quick_save(self):
        """Schnellspeicherung (Auto-Save Slot)"""
        success, message = self.save_manager.quick_save(
            player=self.player,
            game_time=self.game_time,
            cannabis_system=self.cannabis_system,
            story_engine=self.story_engine,
            settings=self.settings,
            achievements=self.achievements
        )

        if success:
            print(f"✓ Quick-Save: {message}")
        else:
            print(f"✗ Quick-Save fehlgeschlagen: {message}")

        return success

    def get_game_state_for_save(self):
        """
        Callback für Auto-Save
        Returns: Tuple mit allen Spiel-Objekten
        """
        if not self.player or not self.game_time:
            return None

        return (
            self.player,
            self.game_time,
            self.cannabis_system,
            self.story_engine,
            self.settings,
            self.achievements
        )

    def show_save_slots(self):
        """Zeigt alle Speicherslots an"""
        print("\n=== SPEICHERSLOTS ===\n")

        infos = self.save_manager.get_all_slots_info()

        if not infos:
            print("Keine Spielstände vorhanden")
        else:
            for info in infos:
                print(info.get_display_string())
                if info.needs_migration():
                    print(f"  ⚠ Benötigt Migration von {info.version}")

        print()

    def export_save_to_string(self, slot_number: int):
        """
        Exportiert einen Spielstand als String zum Teilen

        Args:
            slot_number: Slot-Nummer
        """
        success, export_string, message = self.save_manager.export_to_string(slot_number)

        if success:
            print(f"\n=== EXPORT STRING ===")
            print(f"Länge: {len(export_string)} Zeichen")
            print(f"\nZum Teilen kopieren:")
            print(export_string[:100] + "..." if len(export_string) > 100 else export_string)
            print()
        else:
            print(f"✗ Export fehlgeschlagen: {message}")

        return success, export_string

    def import_save_from_string(self, slot_number: int, import_string: str):
        """
        Importiert einen Spielstand aus String

        Args:
            slot_number: Ziel-Slot
            import_string: Import-String
        """
        success, message = self.save_manager.import_from_string(
            slot_number=slot_number,
            import_string=import_string,
            create_backup=True
        )

        if success:
            print(f"✓ {message}")
        else:
            print(f"✗ {message}")

        return success

    def show_statistics(self):
        """Zeigt Statistiken über Spielstände"""
        stats = self.save_manager.get_statistics()

        print("\n=== STATISTIKEN ===")
        print(f"Belegte Slots: {stats['occupied_slots']}/5")
        print(f"Gesamtgröße: {stats['total_size_mb']:.2f} MB")
        print(f"Auto-Save: {'Aktiviert' if stats['auto_save_enabled'] else 'Deaktiviert'}")
        print(f"Auto-Save Intervall: {stats['auto_save_interval_minutes']:.0f} Minuten")

        if stats['last_auto_save']:
            print(f"Letztes Auto-Save: {stats['last_auto_save']}")

        if 'backup_stats' in stats and not stats['backup_stats'].get('error'):
            backup_stats = stats['backup_stats']
            print(f"\nBackups:")
            print(f"  Total: {backup_stats['total_backups']}")
            print(f"  Größe: {backup_stats['total_size_mb']:.2f} MB")

        print()

    def cleanup(self):
        """Aufräumen beim Beenden"""
        # Stoppe Auto-Save
        self.save_manager.stop_auto_save()


# ========== DEMO ==========

def demo():
    """Demonstriert die Verwendung des Save-Systems"""

    print("=" * 60)
    print("PFANDTYCOON - SAVE SYSTEM DEMO")
    print("=" * 60)

    game = GameWithSaveSystem()

    # Neues Spiel starten
    print("\n1. Neues Spiel starten...")
    game.new_game()

    # Ein bisschen spielen
    print("\n2. Spielen...")
    game.player.add_money(100.50)
    game.player.change_location("Park")
    game.player.days_played = 5

    # Speichern in Slot 1
    print("\n3. Speichern in Slot 1...")
    game.save_game(1)

    # Mehr spielen
    print("\n4. Weiter spielen...")
    game.player.add_money(50)
    game.player.days_played = 10

    # Speichern in Slot 2
    print("\n5. Speichern in Slot 2...")
    game.save_game(2)

    # Zeige Slots
    print("\n6. Speicherslots anzeigen...")
    game.show_save_slots()

    # Lade Slot 1
    print("\n7. Lade Slot 1...")
    game.load_game(1)

    # Export zu String
    print("\n8. Export zu String...")
    success, export_string = game.export_save_to_string(1)

    # Import aus String in Slot 3
    if success:
        print("\n9. Import aus String in Slot 3...")
        game.import_save_from_string(3, export_string)

    # Zeige finale Slots
    print("\n10. Finale Slots...")
    game.show_save_slots()

    # Statistiken
    print("\n11. Statistiken...")
    game.show_statistics()

    # Cleanup
    game.cleanup()

    print("\n" + "=" * 60)
    print("DEMO ABGESCHLOSSEN")
    print("=" * 60)


if __name__ == "__main__":
    demo()
