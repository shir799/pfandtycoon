"""
Pfandtycoon - Achievement-System Demo
Zeigt die Verwendung des Achievement-Systems
"""

import sys
import os

# Füge Parent-Verzeichnis zum Path hinzu
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from achievements import (
    AchievementSystem,
    AchievementCategory,
    AchievementRarity,
    get_achievements_by_category,
    get_achievements_by_rarity
)


def clear_screen():
    """Löscht den Bildschirm"""
    os.system('clear' if os.name == 'posix' else 'cls')


def demo_basic_usage():
    """Demo: Grundlegende Verwendung"""
    print("\n" + "="*60)
    print("DEMO 1: GRUNDLEGENDE VERWENDUNG")
    print("="*60 + "\n")

    # Erstelle System
    achievements = AchievementSystem(player_name="Demo-Spieler")

    print("✓ Achievement-System erstellt")
    print(f"  Total Achievements: {achievements.get_total_count()}")
    print(f"  Freigeschaltet: {achievements.get_unlocked_count()}")

    # Simuliere Gameplay
    print("\n--- Sammle erste Flaschen ---")
    achievements.track_bottle_collected("park", 1)

    # Prüfe Freischaltungen
    achievements.check_all_achievements()

    # Zeige Benachrichtigungen
    if achievements.has_notifications():
        print("\n" + achievements.show_notifications())
        input()

    print("\n--- Sammle mehr Flaschen ---")
    achievements.track_bottle_collected("park", 9)
    achievements.check_all_achievements()

    if achievements.has_notifications():
        print("\n" + achievements.show_notifications())
        input()

    # Verdiene Geld
    print("\n--- Verdiene Geld ---")
    achievements.track_money_earned(25.0, "bottles")
    achievements.check_all_achievements()

    if achievements.has_notifications():
        print("\n" + achievements.show_notifications())
        input()

    # Zeige Übersicht
    print(achievements.format_achievement_overview())

    input("\n[Enter für nächste Demo]")


def demo_cannabis_tracking():
    """Demo: Cannabis-Tracking"""
    clear_screen()
    print("\n" + "="*60)
    print("DEMO 2: CANNABIS-TRACKING")
    print("="*60 + "\n")

    achievements = AchievementSystem(player_name="Cannabis-Tycoon")

    # Starte Cannabis
    print("--- Cannabis-Operation starten ---")
    achievements.track_cannabis_unlocked()
    achievements.check_all_achievements()

    if achievements.has_notifications():
        print("\n" + achievements.show_notifications())
        input()

    # Pflanze und ernte
    print("\n--- Pflanze Cannabis ---")
    achievements.track_plant_planted("northern_lights")
    achievements.track_plant_planted("white_widow")
    achievements.track_plant_planted("og_kush")

    achievements.check_all_achievements()

    # Simuliere mehrere Tage
    for day in range(1, 8):
        achievements.track_day_passed()

    # Ernte
    print("\n--- Ernte Pflanzen ---")
    achievements.track_plant_harvested(50.0, 100.0)  # Perfekte Pflanze
    achievements.check_all_achievements()

    if achievements.has_notifications():
        print("\n" + achievements.show_notifications())
        input()

    # Verkaufe
    print("\n--- Verkaufe Cannabis ---")
    achievements.track_sale(50.0, 500.0, 450.0)  # Gute Verhandlung
    achievements.track_money_earned(500.0, "cannabis")
    achievements.check_all_achievements()

    # Zeige Cannabis-Stats
    print("\n" + achievements.statistics.get_statistics_summary())

    input("\n[Enter für nächste Demo]")


def demo_categories_and_rarity():
    """Demo: Kategorien und Seltenheit"""
    clear_screen()
    print("\n" + "="*60)
    print("DEMO 3: KATEGORIEN UND SELTENHEIT")
    print("="*60 + "\n")

    # Zeige alle Kategorien
    print("=== ACHIEVEMENTS NACH KATEGORIE ===\n")

    for category in AchievementCategory:
        achievements = get_achievements_by_category(category)
        print(f"{category.value}:")
        print(f"  {len(achievements)} Achievements")

        # Zeige erste 3
        for ach in achievements[:3]:
            print(f"  - {ach.name}")

        print()

    input("\n[Enter für Seltenheit]")

    # Zeige Seltenheit
    print("\n=== ACHIEVEMENTS NACH SELTENHEIT ===\n")

    for rarity in AchievementRarity:
        achievements = get_achievements_by_rarity(rarity)
        print(f"{rarity.value}: {len(achievements)} Achievements")

    input("\n[Enter für nächste Demo]")


def demo_leaderboards():
    """Demo: Leaderboards"""
    clear_screen()
    print("\n" + "="*60)
    print("DEMO 4: LEADERBOARDS")
    print("="*60 + "\n")

    achievements = AchievementSystem(player_name="Leaderboard-Test")

    # Simuliere mehrere Runs
    print("--- Simuliere 3 Runs ---\n")

    for run in range(1, 4):
        print(f"Run {run}:")
        achievements.statistics.start_new_run(f"run_{run}")

        # Simuliere unterschiedliche Leistungen
        bottles = 50 * run
        money = 1000 * run
        days = 10 * run

        for _ in range(bottles):
            achievements.track_bottle_collected("park", 1)

        achievements.track_money_earned(money, "bottles")

        for _ in range(days):
            achievements.track_day_passed()

        # Beende Run
        achievements.statistics.end_current_run()
        achievements.update_leaderboards()

        print(f"  Flaschen: {bottles}")
        print(f"  Geld: €{money}")
        print(f"  Tage: {days}\n")

    # Zeige Leaderboards
    print("\n" + achievements.leaderboards.get_personal_bests_formatted())

    input("\n[Enter für nächste Demo]")


def demo_rewards_and_progression():
    """Demo: Belohnungen und Progression"""
    clear_screen()
    print("\n" + "="*60)
    print("DEMO 5: BELOHNUNGEN UND PROGRESSION")
    print("="*60 + "\n")

    achievements = AchievementSystem(player_name="Reward-Hunter")

    # Game State
    game_state = {
        "money": 100.0,
        "xp": 0
    }

    print(f"Start-Status:")
    print(f"  Geld: €{game_state['money']:.2f}")
    print(f"  XP: {game_state['xp']}")

    # Schalte mehrere Achievements frei
    print("\n--- Schalte Achievements frei ---\n")

    achievements.track_bottle_collected("park", 10)
    achievements.track_money_earned(100.0, "bottles")
    achievements.track_current_money(100.0)

    achievements.check_all_achievements()

    # Zeige alle Benachrichtigungen
    while achievements.has_notifications():
        print(achievements.show_notifications())
        input()

    # Wende Belohnungen an
    print("\n--- Wende Belohnungen an ---")
    messages = achievements.apply_rewards(game_state)

    for msg in messages:
        print(msg)

    print(f"\nNeuer Status:")
    print(f"  Geld: €{game_state['money']:.2f}")
    print(f"  XP: {game_state['xp']}")

    # Zeige Fortschritt
    print("\n" + achievements.format_achievement_overview())

    input("\n[Enter für nächste Demo]")


def demo_statistics():
    """Demo: Statistiken"""
    clear_screen()
    print("\n" + "="*60)
    print("DEMO 6: STATISTIKEN")
    print("="*60 + "\n")

    achievements = AchievementSystem(player_name="Stats-Master")

    # Starte Run
    achievements.statistics.start_new_run()

    # Simuliere umfangreiche Spielzeit
    print("--- Simuliere 30 Tage Spielzeit ---\n")

    for day in range(1, 31):
        # Flaschen sammeln
        achievements.track_bottle_collected("park", 5)
        achievements.track_bottle_collected("festival", 3)

        # Geld verdienen
        achievements.track_money_earned(50.0, "bottles")

        # Cannabis (ab Tag 10)
        if day == 10:
            achievements.track_cannabis_unlocked()

        if day >= 10:
            achievements.track_plant_planted(f"strain_{day}")

        if day >= 15:
            achievements.track_plant_harvested(30.0, 95.0)
            achievements.track_sale(30.0, 300.0, 280.0)
            achievements.track_money_earned(300.0, "cannabis")

        # Polizei (manchmal)
        if day % 7 == 0:
            achievements.track_arrest()

        achievements.track_day_passed()

        if day % 10 == 0:
            print(f"Tag {day} abgeschlossen")

    # Zeige vollständige Statistiken
    print("\n" + achievements.statistics.get_statistics_summary())

    input("\n[Enter für Lifetime-Stats]")

    # Beende Run und zeige Lifetime
    achievements.statistics.end_current_run()

    print("\n" + achievements.statistics.get_lifetime_summary())

    input("\n[Enter zum Beenden]")


def demo_save_and_load():
    """Demo: Speichern und Laden"""
    clear_screen()
    print("\n" + "="*60)
    print("DEMO 7: SPEICHERN UND LADEN")
    print("="*60 + "\n")

    # Erstelle System mit Fortschritt
    print("--- Erstelle Achievement-System mit Fortschritt ---\n")
    achievements = AchievementSystem(player_name="Save-Test")

    achievements.track_bottle_collected("park", 100)
    achievements.track_money_earned(500.0, "bottles")
    achievements.track_day_passed()

    achievements.check_all_achievements()

    print(f"Freigeschaltet: {achievements.get_unlocked_count()} Achievements")

    # Speichere
    save_path = "/tmp/pfandtycoon_achievements_demo.json"
    print(f"\n--- Speichere nach {save_path} ---")
    achievements.save_to_file(save_path)
    print("✓ Gespeichert")

    # Lade
    print(f"\n--- Lade von {save_path} ---")
    loaded = AchievementSystem.load_from_file(save_path)
    print("✓ Geladen")

    print(f"\nGeladene Daten:")
    print(f"  Spieler: {loaded.player_name}")
    print(f"  Freigeschaltet: {loaded.get_unlocked_count()} Achievements")
    print(f"  Flaschen: {loaded.statistics.get_stat_value('bottles_collected')}")
    print(f"  Geld: €{loaded.statistics.get_stat_value('money_earned_total'):.2f}")

    input("\n[Enter zum Beenden]")


def main():
    """Hauptmenü"""
    while True:
        clear_screen()
        print("\n" + "="*60)
        print("PFANDTYCOON - ACHIEVEMENT-SYSTEM DEMO")
        print("="*60 + "\n")

        print("Wähle eine Demo:")
        print()
        print("[1] Grundlegende Verwendung")
        print("[2] Cannabis-Tracking")
        print("[3] Kategorien und Seltenheit")
        print("[4] Leaderboards")
        print("[5] Belohnungen und Progression")
        print("[6] Statistiken")
        print("[7] Speichern und Laden")
        print()
        print("[A] Alle Demos durchlaufen")
        print("[0] Beenden")
        print()

        choice = input("Wähle: ").strip().upper()

        if choice == '1':
            demo_basic_usage()
        elif choice == '2':
            demo_cannabis_tracking()
        elif choice == '3':
            demo_categories_and_rarity()
        elif choice == '4':
            demo_leaderboards()
        elif choice == '5':
            demo_rewards_and_progression()
        elif choice == '6':
            demo_statistics()
        elif choice == '7':
            demo_save_and_load()
        elif choice == 'A':
            demo_basic_usage()
            demo_cannabis_tracking()
            demo_categories_and_rarity()
            demo_leaderboards()
            demo_rewards_and_progression()
            demo_statistics()
            demo_save_and_load()
        elif choice == '0':
            print("\nDanke fürs Anschauen!")
            break
        else:
            print("Ungültige Auswahl!")
            input("[Enter]")


if __name__ == "__main__":
    main()
