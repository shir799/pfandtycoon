"""
Test-Skript für das Story-System
Demonstriert die Funktionalität aller Komponenten
"""

import sys
import json


def test_story_engine():
    """Testet die Story-Engine"""
    print("=" * 80)
    print("TEST: Story Engine")
    print("=" * 80)

    from story_engine import get_story_engine, EmotionalState

    # Engine initialisieren
    engine = get_story_engine()

    # Prolog starten
    prolog = engine.start_story()
    print(f"\n✓ Prolog geladen: {prolog['phase']}")
    print(f"  Titel: {prolog['titel']}")
    print(f"  Textzeilen: {len(prolog['text'])}")

    # Character-Status
    status = engine.get_character_state()
    print(f"\n✓ Character Status:")
    print(f"  Name: {status['name']}")
    print(f"  Emotion: {status['emotional_state']}")
    print(f"  Hoffnung: {status['hoffnung']}/100")
    print(f"  Story-Phase: {status['story_phase']}")

    # Emotions-Update testen
    engine.player.update_emotion("test", 20)
    print(f"\n✓ Hoffnung erhöht auf: {engine.player.hoffnung}/100")
    print(f"  Neuer Zustand: {engine.player.emotional_state.value}")

    # Tagebuch
    engine.player.add_tagebuch_eintrag("Test-Eintrag für das System")
    tagebuch = engine.get_tagebuch()
    print(f"\n✓ Tagebuch-Eintrag erstellt: {len(tagebuch)} Einträge")

    return True


def test_events():
    """Testet das Event-System"""
    print("\n" + "=" * 80)
    print("TEST: Events")
    print("=" * 80)

    from story_engine import get_story_engine
    from events import get_story_event, STORY_EVENTS

    engine = get_story_engine()

    print(f"\n✓ {len(STORY_EVENTS)} Story-Events verfügbar:")
    for event_id in list(STORY_EVENTS.keys())[:5]:
        print(f"  - {event_id}")

    # Event abrufen
    event = get_story_event("erste_flasche", engine.player)
    if event:
        print(f"\n✓ Event geladen: {event['titel']}")
        print(f"  Emotion: {event['emotion']}")
        print(f"  Hoffnung-Änderung: {event['hoffnung_änderung']}")

    return True


def test_characters():
    """Testet das Character-System"""
    print("\n" + "=" * 80)
    print("TEST: Characters & NPCs")
    print("=" * 80)

    from characters import get_character_manager, NPCS

    char_manager = get_character_manager()

    print(f"\n✓ {len(NPCS)} NPCs definiert:")
    for npc_id, npc in list(NPCS.items())[:5]:
        print(f"  - {npc.name} ({npc.alter}) - {npc.beruf}")

    # NPC-Begegnung
    thomas = char_manager.encounter_npc("thomas")
    print(f"\n✓ Thomas begegnet:")
    print(f"  Greeting: {thomas.get_greeting()}")
    print(f"  Trust: {thomas.trust}/100")
    print(f"  Relationship: {thomas.relationship_level.value}")

    # Beziehung verbessern
    char_manager.update_relationship("thomas", 3)
    print(f"\n✓ Beziehung verbessert:")
    print(f"  Neuer Trust: {thomas.trust}/100")
    print(f"  Neue Beziehung: {thomas.relationship_level.value}")

    return True


def test_dialogues():
    """Testet das Dialog-System"""
    print("\n" + "=" * 80)
    print("TEST: Dialogues")
    print("=" * 80)

    from dialogues import get_dialogue, DIALOGUES

    print(f"\n✓ {len(DIALOGUES)} Dialoge verfügbar:")
    for dialogue_id in list(DIALOGUES.keys())[:3]:
        print(f"  - {dialogue_id}")

    # Dialog abrufen
    dialogue = get_dialogue("thomas_first_meeting")
    if dialogue:
        print(f"\n✓ Dialog geladen: {dialogue.dialogue_id}")
        print(f"  NPC: {dialogue.npc_id}")
        print(f"  Intro-Zeilen: {len(dialogue.intro_text)}")
        print(f"  Optionen: {len(dialogue.options)}")

        for i, option in enumerate(dialogue.options, 1):
            print(f"    {i}. {option['text']}")

    return True


def test_endings():
    """Testet das Ending-System"""
    print("\n" + "=" * 80)
    print("TEST: Endings")
    print("=" * 80)

    from endings import ENDINGS, get_ending
    from story_engine import get_story_engine

    engine = get_story_engine()

    print(f"\n✓ {len(ENDINGS)} Endings verfügbar:")

    kategorien = {}
    for ending_id, ending in ENDINGS.items():
        kategorie = ending.kategorie
        if kategorie not in kategorien:
            kategorien[kategorie] = []
        kategorien[kategorie].append(ending.titel)

    for kategorie, endings in kategorien.items():
        print(f"\n  {kategorie.upper()}:")
        for titel in endings:
            print(f"    - {titel}")

    # Ein Ending abrufen
    ending = get_ending("redemption_family", engine.player)
    print(f"\n✓ Ending geladen: {ending['titel']}")
    print(f"  Kategorie: {ending['kategorie']}")
    print(f"  Text-Zeilen: {len(ending['text'])}")
    print(f"  Epilog-Zeilen: {len(ending['epilog'])}")

    return True


def test_story_data():
    """Testet story_data.json"""
    print("\n" + "=" * 80)
    print("TEST: Story Data JSON")
    print("=" * 80)

    try:
        with open('/home/user/pfandtycoon/src/story/story_data.json', 'r', encoding='utf-8') as f:
            data = json.load(f)

        print("\n✓ story_data.json erfolgreich geladen")
        print(f"\n  Hauptbereiche:")
        for key in data.keys():
            print(f"    - {key}")

        # Character Thoughts
        thoughts = data['character_thoughts']
        print(f"\n  Character Thoughts: {len(thoughts)} Zustände")
        for state, texts in thoughts.items():
            print(f"    {state}: {len(texts)} Gedanken")

        # Random Events
        random_events = data['random_events_extended']
        total_random = sum(len(v) for v in random_events.values())
        print(f"\n  Zufällige Events: {total_random} Events")

        # Questlines
        questlines = data['questlines']
        print(f"\n  Questlines: {len(questlines)} verfügbar")

        # Achievements
        achievements = data['achievements']
        print(f"\n  Achievements: {len(achievements)} definiert")

        return True

    except Exception as e:
        print(f"\n✗ Fehler beim Laden: {e}")
        return False


def test_integration():
    """Testet die Integration aller Komponenten"""
    print("\n" + "=" * 80)
    print("TEST: Integration")
    print("=" * 80)

    from story_engine import get_story_engine
    from characters import get_character_manager
    from dialogues import process_choice

    engine = get_story_engine()
    char_manager = get_character_manager()

    # Simuliere ein paar Tage
    print("\n✓ Simuliere 5 Tage Spielzeit...")

    for day in range(1, 6):
        geld = day * 7.5
        flaschen = day * 30

        event = engine.progress_day(geld, flaschen)

        status = engine.get_character_state()
        print(f"\n  Tag {day}:")
        print(f"    Hoffnung: {status['hoffnung']}/100")
        print(f"    Phase: {status['story_phase']}")

        if event:
            print(f"    Event: {event.get('titel', 'Unbekannt')}")

    # Tagebuch prüfen
    tagebuch = engine.get_tagebuch()
    print(f"\n✓ Tagebuch-Einträge: {len(tagebuch)}")

    # Character-Entwicklung
    print(f"\n✓ Character-Entwicklung:")
    print(f"  Start-Hoffnung: 10")
    print(f"  Aktuelle Hoffnung: {engine.player.hoffnung}")
    print(f"  Änderung: +{engine.player.hoffnung - 10}")

    return True


def run_all_tests():
    """Führt alle Tests aus"""
    print("\n" + "╔" + "=" * 78 + "╗")
    print("║" + " " * 20 + "PFANDTYCOON STORY-SYSTEM TESTS" + " " * 28 + "║")
    print("╚" + "=" * 78 + "╝")

    tests = [
        ("Story Engine", test_story_engine),
        ("Events", test_events),
        ("Characters", test_characters),
        ("Dialogues", test_dialogues),
        ("Endings", test_endings),
        ("Story Data", test_story_data),
        ("Integration", test_integration)
    ]

    results = {}

    for name, test_func in tests:
        try:
            result = test_func()
            results[name] = result
        except Exception as e:
            print(f"\n✗ FEHLER in {name}: {e}")
            import traceback
            traceback.print_exc()
            results[name] = False

    # Zusammenfassung
    print("\n" + "=" * 80)
    print("TEST-ZUSAMMENFASSUNG")
    print("=" * 80)

    passed = sum(1 for r in results.values() if r)
    total = len(results)

    for name, result in results.items():
        status = "✓ BESTANDEN" if result else "✗ FEHLER"
        print(f"  {status}: {name}")

    print(f"\n  Gesamt: {passed}/{total} Tests bestanden")

    if passed == total:
        print("\n  🎉 ALLE TESTS ERFOLGREICH! 🎉")
        print("\n  Das Story-System ist bereit für die Integration!")
    else:
        print("\n  ⚠ Einige Tests fehlgeschlagen. Bitte Fehler beheben.")

    return passed == total


if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)
