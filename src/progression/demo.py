"""
Pfandtycoon - Progression System Demo
Demonstriert alle Features des Progression-Systems
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from progression import ProgressionManager


def print_header(text):
    """Druckt einen formatierten Header"""
    print("\n" + "=" * 70)
    print(f"  {text}")
    print("=" * 70)


def print_section(text):
    """Druckt einen Abschnitt"""
    print(f"\n--- {text} ---")


def demo_level_system(pm):
    """Demonstriert das Level-System"""
    print_header("LEVEL SYSTEM DEMO")

    print(f"Startlevel: {pm.level_system.level}")
    print(f"Start XP: {pm.level_system.xp}")
    print(f"Titel: {pm.level_system.get_title()}")

    print_section("XP sammeln")
    sources = ["bottle_collected", "bottle_returned", "rare_bottle_found", "deal_successful"]
    for source in sources:
        result = pm.add_xp(source)
        print(f"  {source}: +{result['xp_gained']} XP")

    stats = pm.level_system.get_stats()
    print(f"\nAktuelles Level: {stats['level']}")
    print(f"Aktuelle XP: {stats['xp']}")
    print(f"Fortschritt: {stats['xp_percentage']:.1f}%")
    print(f"XP bis nächstes Level: {stats['xp_to_next_level']}")

    print_section("Massive XP-Zufuhr (simuliere viel Spielzeit)")
    for i in range(100):
        pm.add_xp("bottle_collected")
        pm.add_xp("bottle_returned")

    stats = pm.level_system.get_stats()
    print(f"Neues Level: {stats['level']}")
    print(f"Neuer Titel: {pm.level_system.get_title()}")
    print(f"Verfügbare Skill-Punkte: {pm.skill_manager.skill_points}")
    print(f"Verfügbare Perk-Punkte: {pm.perk_manager.perk_points}")


def demo_skill_system(pm):
    """Demonstriert das Skill-System"""
    print_header("SKILL SYSTEM DEMO")

    # Gebe Skill-Punkte zum Testen
    pm.skill_manager.add_skill_points(20)

    print(f"Verfügbare Skill-Punkte: {pm.skill_manager.skill_points}")

    print_section("Alle Skills")
    for skill_id, skill in pm.skill_manager.get_all_skills().items():
        print(f"  {skill.name} (Level {skill.level}/{skill.max_level})")
        print(f"    {skill.description}")
        print(f"    Upgrade-Kosten: {skill.get_upgrade_cost()} Punkte")

    print_section("Skills verbessern")
    skills_to_upgrade = ["collection_speed", "energy_efficiency", "luck", "negotiation", "stealth"]

    for skill_id in skills_to_upgrade:
        for i in range(3):  # Jeder Skill auf Level 3
            if pm.skill_manager.upgrade_skill(skill_id):
                skill = pm.skill_manager.get_skill(skill_id)
                print(f"  {skill.name} auf Level {skill.level} verbessert!")
                print(f"    Bonus: {skill.get_bonus():.2f}")

    print(f"\nVerbleibende Skill-Punkte: {pm.skill_manager.skill_points}")

    print_section("Skill-Effekte")
    for skill_id, skill in pm.skill_manager.get_all_skills().items():
        if skill.level > 0:
            print(f"  {skill.name} (Level {skill.level}):")
            if skill_id == "collection_speed":
                print(f"    Energie-Reduktion: {skill.get_energy_reduction() * 100:.0f}%")
                print(f"    Extra-Flaschen: +{skill.get_bottle_bonus()}")
            elif skill_id == "energy_efficiency":
                print(f"    Max-Energie-Bonus: +{skill.get_max_energy_bonus()}")
                print(f"    Regenerations-Bonus: {skill.get_regen_bonus():.2f}x")
            elif skill_id == "luck":
                print(f"    Seltene-Flaschen-Chance: {skill.get_rare_chance_bonus():.2f}x")
                print(f"    Wert-Bonus: {skill.get_value_bonus():.2f}x")
            elif skill_id == "negotiation":
                print(f"    Verkaufs-Bonus: {skill.get_sell_bonus():.2f}x")
                print(f"    Kauf-Rabatt: {skill.get_buy_discount() * 100:.0f}%")
            elif skill_id == "stealth":
                print(f"    Entdeckungs-Reduktion: {skill.get_detection_reduction() * 100:.0f}%")
                print(f"    Flucht-Bonus: {skill.get_escape_bonus():.2f}x")


def demo_upgrade_system(pm):
    """Demonstriert das Upgrade-System"""
    print_header("UPGRADE SYSTEM DEMO")

    # Simuliere Spieler mit Level 50 und viel Geld
    player_level = 50
    player_money = 50000

    print(f"Spieler-Level: {player_level}")
    print(f"Verfügbares Geld: {player_money:.2f}€")

    print_section("Verfügbare Upgrades nach Kategorie")

    categories = ["bag", "transport", "equipment", "security"]
    for category in categories:
        upgrades = pm.upgrade_manager.get_upgrades_by_category(category)
        print(f"\n  {category.upper()}:")
        for upgrade in upgrades[:3]:  # Zeige nur die ersten 3
            can_buy, reason = pm.upgrade_manager.can_buy_upgrade(upgrade.id, player_level, player_money)
            status = "✓" if can_buy else "✗"
            print(f"    {status} {upgrade.name} - {upgrade.cost:.2f}€")
            print(f"      {upgrade.description}")

    print_section("Upgrades kaufen")
    upgrades_to_buy = [
        "large_backpack", "ebike", "metal_detector", "security_system"
    ]

    total_spent = 0
    for upgrade_id in upgrades_to_buy:
        success, message, cost = pm.upgrade_manager.buy_upgrade(upgrade_id, player_level, player_money)
        if success:
            total_spent += cost
            player_money -= cost
            print(f"  ✓ {message} (-{cost:.2f}€)")

    print(f"\nGesamt ausgegeben: {total_spent:.2f}€")
    print(f"Verbleibendes Geld: {player_money:.2f}€")

    print_section("Aktive Upgrade-Effekte")
    effects = pm.upgrade_manager.get_total_effects()
    for key, value in effects.items():
        if value > 0:
            print(f"  {key}: {value}")


def demo_perk_system(pm):
    """Demonstriert das Perk-System"""
    print_header("PERK SYSTEM DEMO")

    # Gebe Perk-Punkte zum Testen
    pm.perk_manager.add_perk_points(10)

    print(f"Verfügbare Perk-Punkte: {pm.perk_manager.perk_points}")

    print_section("Perks nach Tier")
    for tier in [1, 2, 3]:
        perks = pm.perk_manager.get_perks_by_tier(tier)
        print(f"\n  TIER {tier} ({len(perks)} Perks):")
        for perk in perks[:3]:  # Zeige nur die ersten 3
            print(f"    {perk.name} ({perk.tier} Punkte)")
            print(f"      {perk.description}")

    print_section("Perks freischalten")
    perks_to_unlock = [
        "bottle_magnet",
        "efficient_collector",
        "energetic",
        "lucky_finder",
        "strong_back"
    ]

    player_level = 50  # Hoher Level zum Testen

    for perk_id in perks_to_unlock:
        success, message, cost = pm.perk_manager.unlock_perk(perk_id, player_level)
        if success:
            print(f"  ✓ {message} (-{cost} Punkte)")
        else:
            print(f"  ✗ {perk_id}: {message}")

    print(f"\nVerbleibende Perk-Punkte: {pm.perk_manager.perk_points}")

    print_section("Aktive Perk-Effekte")
    effects = pm.perk_manager.get_total_effects()
    for key, value in effects.items():
        print(f"  {key}: {value}")


def demo_milestone_system(pm):
    """Demonstriert das Milestone-System"""
    print_header("MILESTONE SYSTEM DEMO")

    # Simuliere Spieler-Statistiken
    player_stats = {
        "level": 15,
        "total_bottles_collected": 150,
        "total_money_earned": 500,
        "cannabis_harvested": 5,
        "cannabis_deals": 2,
        "locations_visited": 7,
        "total_travels": 50,
        "police_escapes": 3,
        "days_played": 10,
        "rare_bottles_found": 20,
        "bottles_collected_at_night": 30,
        "bottles_collected_weekend": 50,
    }

    print("Spieler-Statistiken:")
    for key, value in player_stats.items():
        print(f"  {key}: {value}")

    print_section("Milestones prüfen")
    result = pm.check_milestones(player_stats)

    if result["completed"]:
        print(f"\n✓ {len(result['completed'])} Milestones erreicht!")
        for milestone in result["completed"]:
            print(f"\n  {milestone['name']}")
            print(f"    {milestone['description']}")
            print(f"    Belohnungen: {milestone['rewards']}")

        print(f"\nGesamte Belohnungen:")
        for key, value in result["rewards"].items():
            if value > 0:
                print(f"  {key}: {value}")
    else:
        print("Keine neuen Milestones erreicht")

    print_section("Milestone-Fortschritt")
    all_milestones = pm.milestone_manager.milestones
    incomplete = [m for m in all_milestones.values() if not m.completed]

    print(f"\nOffene Milestones: {len(incomplete)}")
    for milestone in incomplete[:5]:  # Zeige die ersten 5
        progress_text = milestone.get_progress_text(player_stats)
        print(f"  {milestone.name}: {progress_text}")
        print(f"    {milestone.description}")

    stats = pm.milestone_manager.get_stats()
    print(f"\nGesamt: {stats['completed_milestones']}/{stats['total_milestones']}")
    print(f"Completion: {stats['completion_percentage']:.1f}%")


def demo_complete_overview(pm):
    """Zeigt eine komplette Übersicht"""
    print_header("KOMPLETTE PROGRESSION ÜBERSICHT")

    summary = pm.get_progression_summary()

    print(f"\nLevel: {summary['level']} ({summary['title']})")
    print(f"XP Fortschritt: {summary['xp_progress']:.1f}%")
    print(f"\nMilestones: {summary['milestones_completed']}/{summary['milestones_total']}")
    print(f"Upgrades: {summary['upgrades_owned']}/{summary['upgrades_total']}")
    print(f"\nVerfügbar:")
    print(f"  Skill-Punkte: {summary['skill_points_available']}")
    print(f"  Perk-Punkte: {summary['perk_points_available']}")

    print_section("Alle aktiven Boni")
    bonuses = pm.get_all_bonuses()

    if bonuses["total"]:
        print("\nKombinierte Effekte:")
        for key, value in bonuses["total"].items():
            if isinstance(value, bool):
                if value:
                    print(f"  {key}: AKTIV")
            else:
                print(f"  {key}: {value}")
    else:
        print("Noch keine aktiven Boni")


def main():
    """Hauptfunktion für die Demo"""
    print_header("PFANDTYCOON PROGRESSION SYSTEM - DEMO")
    print("\nDieses Demo zeigt alle Features des Progression-Systems")

    pm = ProgressionManager()

    # Führe alle Demos aus
    demo_level_system(pm)
    demo_skill_system(pm)
    demo_upgrade_system(pm)
    demo_perk_system(pm)
    demo_milestone_system(pm)
    demo_complete_overview(pm)

    print_header("DEMO ABGESCHLOSSEN")
    print("\nDas Progression-System ist bereit zur Integration ins Hauptspiel!")
    print("\nWichtige Features:")
    print("  ✓ Level-System mit XP und exponentieller Skalierung")
    print("  ✓ 5 verschiedene Skills mit jeweils 10 Levels")
    print("  ✓ 20+ Upgrades in 4 Kategorien")
    print("  ✓ 20+ Perks in 3 Tiers")
    print("  ✓ 40+ Milestones/Achievements")
    print("  ✓ Zentrale Verwaltung durch ProgressionManager")
    print("  ✓ Vollständige Serialisierung für Save/Load")
    print("\nNächste Schritte:")
    print("  1. Integration mit dem Player-System")
    print("  2. UI für Skill/Perk/Upgrade-Verwaltung")
    print("  3. Balancing der Werte")
    print("  4. Milestone-Benachrichtigungen im Spiel")


if __name__ == "__main__":
    main()
