"""
Pfandtycoon Story System
========================

Ein emotionales Story-System für das Pfandtycoon-Spiel.

Module:
-------
- story_engine: Haupt-Story-Engine, Character-System, emotionale Zustände
- events: Story-Events und zufällige Ereignisse
- characters: NPCs mit eigenen Geschichten
- dialogues: Dialog-System mit Entscheidungen
- endings: Multiple Endings basierend auf Spieler-Entscheidungen
- story_data.json: Alle Story-Daten, Texte und Konfiguration

Verwendung:
-----------
```python
from src.story import get_story_engine

# Story-Engine initialisieren
engine = get_story_engine()

# Story starten
prolog = engine.start_story()

# Tages-Fortschritt
event = engine.progress_day(geld=25.5, flaschen=10)

# Character-Status abrufen
status = engine.get_character_state()

# Entscheidung treffen
result = engine.make_choice("thomas_first_meeting", option=0)

# Ending prüfen
ending_id = engine.check_ending_conditions(geld=1000, stats={})
if ending_id:
    ending = engine.trigger_ending(ending_id)
```

Features:
---------
- Emotionale Charakterentwicklung
- Dynamische Story-Events basierend auf Spieler-Entscheidungen
- NPCs mit eigenen Geschichten und Beziehungssystemen
- Moralisches Entscheidungssystem
- Multiple Endings (Gut, Neutral, Schlecht, Spezial)
- Tagebuch/Gedanken-System
- Rückblenden und Erinnerungen
- Gesellschaftskritische Themen

Story-Phasen:
------------
1. PROLOG - Rückblick auf das Leben davor
2. ABSTIEG - Erste Tage auf der Straße
3. ÜBERLEBEN - Kampf ums tägliche Überleben
4. ERKENNTNIS - Begegnung mit anderen, Perspektivwechsel
5. WENDEPUNKT - Kritische Entscheidungen
6. AUFSTIEG - Verbesserung der Situation
7. EPILOG - Ende der Geschichte

Emotionale Zustände:
-------------------
- VERZWEIFELT (Hoffnung < 10)
- HOFFNUNGSLOS (Hoffnung < 25)
- NIEDERGESCHLAGEN (Hoffnung < 40)
- NEUTRAL (Hoffnung < 60)
- HOFFNUNGSVOLL (Hoffnung < 75)
- MOTIVIERT (Hoffnung < 90)
- ENTSCHLOSSEN (Hoffnung >= 90)

NPCs:
-----
- Thomas - Obdachloser Musiklehrer, Mentor
- Anna - Ex-Frau, komplizierte Beziehung
- Sophie - Tochter (13), vermisst ihren Vater
- Leon - Sohn (10), versteht nicht ganz
- Maria - Gütige alte Dame, bringt Hoffnung
- Sarah - Ex-Kollegin, möglicher Weg zurück
- Jonas - Junger Obdachloser, braucht Hilfe
- Pastor Michael - Leiter der Suppenküche
- Lena - Streetworkerin, professionelle Hilfe
- Klaus - Gefährlicher Obdachloser, Antagonist

Endings:
--------
GUT:
- redemption_family: Zurück zur Familie
- new_beginning: Neues Leben, neue Chance
- street_helper: Helfer auf der Straße

NEUTRAL:
- survivor: Überleben auf der Straße

SCHLECHT:
- lost: Verloren im Alkoholismus
- broken: Geistig zerbrochen

SPEZIAL:
- sacrifice: Heldentod für andere
- circle_complete: Vollständige Erlösung und Weitergabe

Autor-Notiz:
-----------
Diese Geschichte ist allen gewidmet, die auf der Straße leben.
Ihr seid nicht unsichtbar. Eure Geschichten zählen.

TRIGGER-WARNUNG:
Dieses Spiel behandelt schwere Themen: Obdachlosigkeit, Depression,
Substanzmissbrauch, Familienverlust. Spiele verantwortungsbewusst.
"""

from .story_engine import (
    StoryEngine,
    PlayerCharacter,
    EmotionalState,
    MoralAlignment,
    StoryPhase,
    get_story_engine
)

from .events import (
    StoryEvent,
    get_story_event,
    get_random_event_for_phase,
    trigger_event_by_condition
)

from .characters import (
    NPC,
    RelationshipLevel,
    CharacterManager,
    get_character_manager,
    NPCS
)

from .dialogues import (
    Dialogue,
    get_dialogue,
    process_choice,
    get_available_dialogues
)

from .endings import (
    Ending,
    check_endings,
    get_ending,
    get_best_available_ending,
    trigger_ending_event
)

__all__ = [
    # Story Engine
    'StoryEngine',
    'PlayerCharacter',
    'EmotionalState',
    'MoralAlignment',
    'StoryPhase',
    'get_story_engine',

    # Events
    'StoryEvent',
    'get_story_event',
    'get_random_event_for_phase',
    'trigger_event_by_condition',

    # Characters
    'NPC',
    'RelationshipLevel',
    'CharacterManager',
    'get_character_manager',
    'NPCS',

    # Dialogues
    'Dialogue',
    'get_dialogue',
    'process_choice',
    'get_available_dialogues',

    # Endings
    'Ending',
    'check_endings',
    'get_ending',
    'get_best_available_ending',
    'trigger_ending_event'
]

__version__ = '1.0.0'
__author__ = 'Pfandtycoon Team'
