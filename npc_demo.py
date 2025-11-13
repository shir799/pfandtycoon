"""
NPC-System Demo
Demonstriert die Funktionalität des NPC-Systems
"""

import sys
sys.path.insert(0, '/home/user/pfandtycoon')

from src.npcs import NPCSystem, InteractionType, ReputationGroup


def print_separator(title=""):
    """Gibt einen Separator aus"""
    if title:
        print(f"\n{'='*50}")
        print(f"  {title}")
        print(f"{'='*50}\n")
    else:
        print(f"\n{'-'*50}\n")


def demo_npcs():
    """Demonstriert das NPC-System"""
    print("╔═══════════════════════════════════════════════╗")
    print("║      PFANDTYCOON - NPC-SYSTEM DEMO           ║")
    print("╚═══════════════════════════════════════════════╝\n")

    # Erstelle NPC-System
    npc_system = NPCSystem()

    print_separator("VORDEFINIERTE NPCs")
    for name, npc in npc_system.npcs.items():
        print(f"• {name} ({npc.age} Jahre)")
        print(f"  Typ: {npc.npc_type.value}")
        print(f"  Persönlichkeit: {npc.personality.value}")
        print(f"  {npc.description}")
        print()

    print_separator("REPUTATION-SYSTEM")
    print("Anfangs-Reputation mit Gruppen:")
    for group, data in npc_system.get_all_reputations().items():
        print(f"  {group}: {data['reputation']} ({data['description']})")

    print_separator("INTERAKTION MIT THOMAS")
    player_money = 50.0
    player_items = []

    # Hole Thomas
    thomas = npc_system.get_npc("Thomas")
    print(f"Begrüßung: {npc_system.get_npc_greeting('Thomas')}")
    print(f"Stimmung: {npc_system.get_npc_mood_description('Thomas')}")

    # Verfügbare Interaktionen
    print("\nVerfügbare Interaktionen:")
    interactions = npc_system.get_available_interactions("Thomas", player_money, player_items)
    for i, interaction in enumerate(interactions, 1):
        print(f"  {i}. {interaction.text} ({interaction.interaction_type.value})")

    # Führe Interaktion durch
    print("\nFühre 'Talk' Interaktion durch...")
    result = npc_system.interact_with_npc(
        "Thomas",
        InteractionType.TALK,
        player_money,
        player_items
    )

    if result:
        print(f"✓ {result.message}")
        print(f"  Reputation-Änderung: {result.reputation_change:+d}")

    # Zeige neue Reputation
    rep = npc_system.get_reputation_with_npc("Thomas")
    print(f"\nNeue Reputation mit Thomas: {rep}")

    print_separator("GESCHENK AN THOMAS")
    result = npc_system.interact_with_npc(
        "Thomas",
        InteractionType.GIFT,
        player_money,
        player_items,
        {"amount": 5.0}
    )

    if result:
        print(f"✓ {result.message}")
        print(f"  Geld-Änderung: {result.money_change:.2f}€")
        print(f"  Reputation-Änderung: {result.reputation_change:+d}")
        player_money += result.money_change

    rep = npc_system.get_reputation_with_npc("Thomas")
    print(f"\nNeue Reputation mit Thomas: {rep}")

    print_separator("QUESTS")
    print("Verfügbare Quests von Thomas:")
    quests = npc_system.get_available_quests_from_npc("Thomas")

    for quest in quests:
        print(f"\n• {quest.title}")
        print(f"  {quest.description}")
        print(f"  Belohnung: {quest.reward.money:.2f}€")
        if quest.reward.reputation_changes:
            print(f"  Reputation: {quest.reward.reputation_changes}")

    # Starte eine Quest
    if quests:
        quest = quests[0]
        print(f"\nStarte Quest: {quest.title}")
        if npc_system.start_quest(quest.quest_id):
            print("✓ Quest gestartet!")

        # Zeige aktive Quests
        print("\nAktive Quests:")
        for active_quest in npc_system.get_active_quests():
            print(f"  • {active_quest.title}")
            print(f"    Fortschritt: {active_quest.get_progress_text()}")

    print_separator("BEGEGNUNGEN")
    print("Prüfe auf zufällige Begegnungen im Park...")

    for i in range(3):
        encounter = npc_system.check_for_encounter("Park", "afternoon")
        if encounter:
            print(f"\n✓ Begegnung gefunden: {encounter.title}")
            print(f"  {encounter.description}")
            if encounter.choices:
                print("\n  Optionen:")
                for j, choice in enumerate(encounter.choices, 1):
                    print(f"    {j}. {choice['text']}")
            break
        else:
            print(f"  Versuch {i+1}: Keine Begegnung")

    print_separator("NPCs AM BAHNHOF")
    npcs_at_station = npc_system.get_npcs_at_location("Bahnhof", "evening", 3)

    if npcs_at_station:
        print(f"Gefundene NPCs: {len(npcs_at_station)}")
        for npc in npcs_at_station:
            print(f"\n• {npc.name}")
            print(f"  Typ: {npc.npc_type.value}")
            print(f"  Persönlichkeit: {npc.personality.value}")
            print(f"  Ort: {npc.current_location}")
    else:
        print("Keine NPCs am Bahnhof gefunden.")

    print_separator("INTERAKTION MIT SOPHIE")
    sophie = npc_system.get_npc("Sophie")
    if sophie:
        print(f"Begrüßung: {npc_system.get_npc_greeting('Sophie')}")

        # Familien-Reputation ist anfangs negativ
        rep = npc_system.get_reputation_with_npc("Sophie")
        print(f"Reputation mit Sophie: {rep}")

        # Gib Geschenk
        result = npc_system.interact_with_npc(
            "Sophie",
            InteractionType.GIFT,
            player_money,
            player_items,
            {"amount": 10.0}
        )

        if result:
            print(f"\n✓ {result.message}")
            print(f"  Reputation-Änderung: {result.reputation_change:+d}")
            player_money += result.money_change

        # Neue Reputation
        rep = npc_system.get_reputation_with_npc("Sophie")
        print(f"Neue Reputation mit Sophie: {rep}")

    print_separator("SYSTEM-STATISTIKEN")
    stats = npc_system.get_npc_statistics()
    print(f"Gesamt-NPCs: {stats['total_npcs']}")
    print(f"Getroffene NPCs: {stats['npcs_met']}")
    print(f"Lieblings-NPC: {stats['favorite_npc']}")
    print(f"Interaktionen: {stats['total_interactions']}")
    print(f"Abgeschlossene Quests: {stats['total_quests_completed']}")
    print(f"Begegnungen: {stats['total_encounters']}")

    print_separator("REPUTATION-ÜBERSICHT")
    print(npc_system.get_reputation_summary())

    print_separator("SYSTEM-INFO")
    print(npc_system.get_system_info())

    # Serialisierung testen
    print_separator("SPEICHERN & LADEN")
    print("Speichere NPC-System...")
    saved_data = npc_system.to_dict()
    print(f"✓ Daten serialisiert ({len(str(saved_data))} Zeichen)")

    print("\nLade NPC-System...")
    new_system = NPCSystem()
    new_system.from_dict(saved_data)
    print("✓ Daten geladen")

    # Vergleiche
    print("\nVergleich:")
    print(f"  Original NPCs: {len(npc_system.npcs)}")
    print(f"  Geladene NPCs: {len(new_system.npcs)}")
    print(f"  Original Interaktionen: {npc_system.interaction_system.total_interactions}")
    print(f"  Geladene Interaktionen: {new_system.interaction_system.total_interactions}")

    print("\n" + "="*50)
    print("  DEMO ABGESCHLOSSEN")
    print("="*50 + "\n")


if __name__ == "__main__":
    demo_npcs()
