# Pfandtycoon Story-System

Ein umfassendes, emotionales Story-System für das Pfandtycoon-Spiel, das die harte Realität von Obdachlosigkeit mit Hoffnung, Menschlichkeit und schwierigen Entscheidungen verbindet.

## Übersicht

Das Story-System verwandelt Pfandtycoon von einem einfachen Sammel-Spiel in eine tiefgreifende, emotionale Erfahrung über:

- **Obdachlosigkeit** und das Leben auf der Straße
- **Verlorene Beziehungen** zu Familie und Freunden
- **Hoffnung vs. Verzweiflung** im täglichen Überlebenskampf
- **Moralische Entscheidungen** die den Verlauf der Geschichte beeinflussen
- **Menschlichkeit** in den dunkelsten Momenten

## Features

### 1. Emotionales Character-System

Der Spieler-Charakter **Max Müller** (42) hat:
- **Emotionale Zustände**: Von Verzweifelt bis Entschlossen
- **Hoffnung** (0-100): Beeinflusst durch Events und Entscheidungen
- **Würde** (0-100): Selbstwertgefühl und Selbstachtung
- **Gesundheit** (0-100): Physischer und mentaler Zustand
- **Moral-System**: Egoistisch, Neutral, oder Altruistisch

### 2. Story-Phasen

Die Geschichte entwickelt sich durch 7 Phasen:

1. **PROLOG** - Rückblick auf das Leben vor der Straße
2. **ABSTIEG** - Die ersten Tage als Obdachloser
3. **ÜBERLEBEN** - Der tägliche Kampf
4. **ERKENNTNIS** - Begegnungen ändern die Perspektive
5. **WENDEPUNKT** - Kritische Entscheidungen
6. **AUFSTIEG** - Der Weg zurück
7. **EPILOG** - Das Ende der Geschichte

### 3. NPCs mit Tiefe

Jeder NPC hat eine eigene Geschichte:

#### **Thomas** (67) - Der Mentor
- Ehemaliger Musiklehrer
- 15 Jahre auf der Straße
- Kämpft mit Alkoholismus
- Weise, melancholisch, aber freundlich

#### **Sophie** (13) - Die Tochter
- Vermisst ihren Vater
- Schreibt heimlich Briefe
- Wütend und liebevoll zugleich

#### **Anna** (39) - Die Ex-Frau
- Grundschullehrerin
- Enttäuscht, nicht hasserfüllt
- Hat einen neuen Partner

#### **Maria** (54) - Der Engel
- Bringt jede Woche Essen
- Ihr Sohn war auch obdachlos
- Verkörpert Hoffnung

#### **Sarah** (38) - Die Kollegin
- Deine ehemalige Stellvertreterin
- Möglicher Weg zurück ins Arbeitsleben
- Schockiert, aber hilfsbereit

...und viele mehr (Jonas, Leon, Pastor Michael, Lena, Klaus)

### 4. Emotionale Events

Über 15 vordefinierte Story-Events:
- **Erste Begegnung** mit Ex-Kollegin
- **Brief von Sophie** - Herz zerreißend
- **Familie im Park** gesehen
- **Kind in Not** - Moralische Entscheidung
- **Diebstahl** - Alles verloren
- **Geschenke** von Maria
- Und viele mehr...

Plus zufällige Events basierend auf Story-Phase.

### 5. Dialog-System

Konversationen mit echten Konsequenzen:
- **Multiple Antwortmöglichkeiten**
- **Beziehungen** werden beeinflusst
- **Moral-Punkte** ändern sich
- **Story-Flags** werden gesetzt
- **Stats** werden aktualisiert

Beispiel:
```python
{
  "text": "Setze dich zu ihm",
  "response": ["Thomas nickt..."],
  "relationship_change": 2,
  "hoffnung_change": 5,
  "unlock": "thomas_as_friend"
}
```

### 6. Multiple Endings

**8 verschiedene Enden** in 4 Kategorien:

#### Gute Endings
- **Zurück nach Hause** - Versöhnung mit der Familie
- **Neuanfang** - Neues Leben, Wohnung, Job
- **Engel der Straße** - Hilft anderen Obdachlosen

#### Neutrale Endings
- **Überlebender** - Leben geht weiter auf der Straße

#### Schlechte Endings
- **Verloren** - Alkoholismus und Tod
- **Zerbrochen** - Geistig zerstört

#### Spezial Endings
- **Das ultimative Opfer** - Heldentod
- **Der Kreis schließt sich** - Vollständige Erlösung

Jedes Ending hat:
- Bedingungen (Geld, Hoffnung, Moral, Flags)
- Einzigartige Story
- Epilog (Was danach passiert)
- Finale Statistiken

### 7. Tagebuch-System

Der Charakter reflektiert regelmäßig:
- Automatische Einträge alle 3 Tage
- Abhängig vom emotionalen Zustand
- Zeigt innere Entwicklung
- Bleibt als Erinnerung

### 8. Moral-Entscheidungen

Entscheidungen haben echte Konsequenzen:
- Hilf anderen oder bleib egoistisch?
- Lüge zum Schutz oder sage die Wahrheit?
- Nimm Hilfe an oder bleib stolz?

Jede Entscheidung beeinflusst:
- Moral-Ausrichtung
- Beziehungen zu NPCs
- Verfügbare Story-Pfade
- Mögliche Endings

## Installation & Verwendung

### Integration ins Hauptspiel

```python
from src.story import get_story_engine

# Story-Engine initialisieren
story = get_story_engine()

# Story starten
prolog = story.start_story()
print_story(prolog)

# Im Game-Loop
def game_loop():
    # Sammle Flaschen
    geld = sammle_flaschen()

    # Tages-Ende
    event = story.progress_day(geld, flaschen_count)

    if event:
        handle_event(event)

    # Prüfe Ending
    ending_id = story.check_ending_conditions(geld, stats)
    if ending_id:
        trigger_ending(ending_id)
```

### Beispiel: Event-Handling

```python
def handle_event(event):
    # Zeige Event-Text
    print(f"\n{event['titel']}")
    for line in event['text']:
        print(line)

    # Zeige Optionen
    if event.get('choices'):
        for i, choice in enumerate(event['choices'], 1):
            print(f"{i}. {choice['text']}")

        # Spieler-Wahl
        selection = get_player_choice()
        result = story.make_choice(event['event_id'], selection)

        # Zeige Konsequenzen
        print(result['response'])
```

### Beispiel: NPC-Interaktion

```python
from src.story import get_character_manager

char_manager = get_character_manager()

# Erste Begegnung
npc = char_manager.encounter_npc("thomas")
print(npc.erste_begegnung)

# Dialog starten
from src.story import get_dialogue
dialogue = get_dialogue("thomas_first_meeting")

# Zeige Optionen und verarbeite Wahl
result = story.make_choice("thomas_first_meeting", option=0)
```

## Datei-Struktur

```
src/story/
├── __init__.py              # Modul-Exports
├── story_engine.py          # Haupt-Engine, Character, States
├── events.py                # Story-Events
├── characters.py            # NPCs und Beziehungen
├── dialogues.py             # Dialog-System
├── endings.py               # Multiple Endings
├── story_data.json          # Alle Story-Daten
├── example_integration.py   # Integrations-Beispiel
└── README.md                # Diese Datei
```

## Story-Daten Struktur

Die `story_data.json` enthält:
- Character Gedanken für jeden emotionalen Zustand
- Erweiterte zufällige Events
- Questlines (Weg nach Hause, Straßen-Engel, etc.)
- Achievements
- Location-Beschreibungen
- Wetter-Effekte
- Moralische Entscheidungs-Beispiele
- Weisheiten von NPCs
- Hilfe-Ressourcen

## Charakterentwicklung

### Hoffnungs-System

Hoffnung ist der zentrale Wert:
- Beginnt bei 10 (Verzweifelt)
- Steigt durch positive Events
- Sinkt durch negative Erfahrungen
- Bestimmt emotionalen Zustand
- Beeinflusst verfügbare Endings

```python
# Hoffnung ändern
story.player.update_emotion("event_name", +15)  # Positiv
story.player.update_emotion("tragedy", -20)      # Negativ
```

### Moral-System

Entscheidungen beeinflussen die Moral:
- **Altruistisch** (>20 Punkte): Hilft anderen
- **Neutral** (-20 bis +20): Ausgewogen
- **Egoistisch** (<-20 Punkte): Selbstfokussiert

```python
# Moralische Wahl
story.player.make_moral_choice(+15)  # Gute Tat
story.player.make_moral_choice(-10)  # Egoistische Tat
```

### Beziehungen

Jeder NPC hat ein Beziehungslevel:
- **Unbekannt** → **Bekannt** → **Freundlich** → **Freund** → **Enger Freund**
- **Feindlich** (bei negativen Interaktionen)

Trust-Wert (0-100) bestimmt das Level.

## Beispiel-Ablauf

```python
# Tag 1
story.start_story()  # Prolog
# Spieler sieht seine Geschichte

# Tag 3
event = story.progress_day(geld=7.50, flaschen=30)
# "Alte Freundin Begegnung"
# Spieler muss Entscheidung treffen

# Tag 7
event = story.progress_day(geld=25.00, flaschen=100)
# "Familie gesehen"
# Emotionale Szene, Hoffnung -20

# Tag 20
# "Brief von Sophie"
# Spieler kann antworten oder nicht

# Tag 50
# Genug Hoffnung gesammelt
# "Sarah Job-Path" unlocked

# Tag 100+
# Ending-Bedingungen geprüft
# "Redemption Family" oder anderes Ende
```

## Emotionale Tiefe

Das System ist designed um zu berühren:

### Realistische Darstellung
- Keine Glorifizierung von Obdachlosigkeit
- Zeigt die harte Realität
- Aber auch Momente der Menschlichkeit

### Gesellschaftskritik
- Unsichtbarkeit der Obdachlosen
- Schnelligkeit des sozialen Abstiegs
- Bedeutung von Hilfe und Gemeinschaft

### Hoffnungs-Botschaft
- Aufstieg ist möglich
- Menschen können sich ändern
- Hilfe zu geben und anzunehmen ist Stärke

## Trigger-Warnung

Dieses Story-System behandelt schwere Themen:
- **Obdachlosigkeit** und soziale Ausgrenzung
- **Depression** und mentale Gesundheit
- **Substanzmissbrauch** (Alkohol)
- **Familienverlust** und zerbrochene Beziehungen
- **Gewalt** und Ausbeutung
- **Tod** in verschiedenen Szenarien

Spieler sollten sich dieser Themen bewusst sein.

## Hilfe-Ressourcen

In der `story_data.json` sind Hilfe-Ressourcen enthalten:
- **Telefonseelsorge**: 0800 111 0 111
- **Kältebus** (Winter): Lokal unterschiedlich
- **Bahnhofsmission**: An allen größeren Bahnhöfen
- **Caritas, Diakonie**: Bundesweite Hilfsorganisationen

## Anpassung & Erweiterung

### Neue Events hinzufügen

```python
# In events.py
new_event = StoryEvent(
    event_id="my_event",
    titel="Titel",
    text=["Text..."],
    emotion=EmotionalState.HOFFNUNGSVOLL,
    hoffnung_änderung=10,
    choices=[...]
)

STORY_EVENTS["my_event"] = new_event
```

### Neue NPCs erstellen

```python
# In characters.py
new_npc = NPC(
    npc_id="new_character",
    name="Name",
    alter=30,
    beruf="Beruf",
    geschichte="Backstory...",
    persönlichkeit=["trait1", "trait2"],
    erste_begegnung="Text..."
)

NPCS["new_character"] = new_npc
```

### Neue Endings hinzufügen

```python
# In endings.py
new_ending = Ending(
    ending_id="my_ending",
    titel="Titel",
    kategorie="gut",
    bedingungen={
        "geld": 500,
        "hoffnung": 60
    },
    text=["Story..."],
    epilog=["Was danach passiert..."]
)

ENDINGS["my_ending"] = new_ending
```

## Best Practices

1. **Balance**: Hoffnung sollte schwanken, nicht linear steigen
2. **Konsequenzen**: Jede Entscheidung sollte bedeutsam sein
3. **Realismus**: Keine unrealistischen "Happy Ends" ohne Arbeit
4. **Empathie**: Der Spieler soll sich mit Max identifizieren
5. **Respekt**: Obdachlosigkeit ist real - behandle es mit Würde

## Credits

Dieses Story-System wurde erstellt um:
- **Bewusstsein** für Obdachlosigkeit zu schaffen
- **Empathie** zu fördern
- **Hoffnung** zu zeigen
- **Menschen** zu humanisieren, die oft unsichtbar sind

**Gewidmet allen, die auf der Straße leben. Ihr seid nicht vergessen.**

## Lizenz

Teil des Pfandtycoon-Projekts.

## Kontakt & Support

Für Fragen, Bugs oder Vorschläge:
- Prüfe die `example_integration.py` für Implementierungs-Beispiele
- Lies die Docstrings in den Modul-Dateien
- Die `story_data.json` enthält viele Beispiele und Templates

---

*"Hoffnung stirbt zuletzt. Manchmal lebt sie auch zuerst."* - Maria
