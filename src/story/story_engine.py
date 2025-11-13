"""
Story Engine für Pfandtycoon
Verwaltet die emotionale Geschichte des Spielers und die Charakterentwicklung
"""

import json
import random
from datetime import datetime
from typing import Dict, List, Optional, Tuple
from enum import Enum


class EmotionalState(Enum):
    """Emotionale Zustände des Charakters"""
    VERZWEIFELT = "verzweifelt"
    HOFFNUNGSLOS = "hoffnungslos"
    NIEDERGESCHLAGEN = "niedergeschlagen"
    NEUTRAL = "neutral"
    HOFFNUNGSVOLL = "hoffnungsvoll"
    MOTIVIERT = "motiviert"
    ENTSCHLOSSEN = "entschlossen"


class MoralAlignment(Enum):
    """Moralische Ausrichtung durch Entscheidungen"""
    EGOISTISCH = "egoistisch"
    NEUTRAL = "neutral"
    ALTRUISTISCH = "altruistisch"


class StoryPhase(Enum):
    """Phasen der Story"""
    PROLOG = "prolog"  # Rückblick auf das Leben davor
    ABSTIEG = "abstieg"  # Erste Tage auf der Straße
    ÜBERLEBEN = "überleben"  # Kampf ums Überleben
    ERKENNTNIS = "erkenntnis"  # Begegnung mit anderen, Perspektivwechsel
    WENDEPUNKT = "wendepunkt"  # Kritische Entscheidungen
    AUFSTIEG = "aufstieg"  # Verbesserung der Situation
    EPILOG = "epilog"  # Ende der Geschichte


class PlayerCharacter:
    """Der Spieler-Charakter mit emotionaler Tiefe"""

    def __init__(self):
        self.name = "Max Müller"
        self.age = 42
        self.backstory = {
            "beruf": "IT-Projektmanager",
            "familie": {
                "ex_frau": "Anna",
                "kinder": ["Sophie (12)", "Leon (9)"],
                "eltern": "Verstorben"
            },
            "absturz": {
                "grund": "Burnout, dann Jobverlust, dann Scheidung",
                "schulden": 45000,
                "zeitpunkt": "Vor 6 Monaten"
            }
        }

        # Emotionale Stats
        self.emotional_state = EmotionalState.VERZWEIFELT
        self.hoffnung = 10  # 0-100
        self.würde = 30  # 0-100
        self.gesundheit = 50  # 0-100

        # Moralisches System
        self.moral_alignment = MoralAlignment.NEUTRAL
        self.moral_punkte = 0  # Negativ = egoistisch, Positiv = altruistisch

        # Beziehungen
        self.beziehungen = {}

        # Erinnerungen/Gedanken
        self.gedanken = []
        self.tagebuch = []

        # Story-Fortschritt
        self.story_flags = set()
        self.entscheidungen = []

    def add_gedanke(self, gedanke: str, emotion: EmotionalState = None):
        """Fügt einen inneren Gedanken hinzu"""
        self.gedanken.append({
            "text": gedanke,
            "emotion": emotion or self.emotional_state,
            "zeitpunkt": datetime.now().isoformat()
        })
        # Behalte nur die letzten 20 Gedanken
        if len(self.gedanken) > 20:
            self.gedanken = self.gedanken[-20:]

    def add_tagebuch_eintrag(self, eintrag: str):
        """Fügt einen Tagebucheintrag hinzu"""
        self.tagebuch.append({
            "text": eintrag,
            "tag": len(self.tagebuch) + 1,
            "emotion": self.emotional_state.value,
            "hoffnung": self.hoffnung,
            "zeitpunkt": datetime.now().isoformat()
        })

    def update_emotion(self, ereignis: str, wert_änderung: int):
        """Aktualisiert den emotionalen Zustand"""
        self.hoffnung = max(0, min(100, self.hoffnung + wert_änderung))

        # Bestimme emotionalen Zustand basierend auf Hoffnung
        if self.hoffnung < 10:
            self.emotional_state = EmotionalState.VERZWEIFELT
        elif self.hoffnung < 25:
            self.emotional_state = EmotionalState.HOFFNUNGSLOS
        elif self.hoffnung < 40:
            self.emotional_state = EmotionalState.NIEDERGESCHLAGEN
        elif self.hoffnung < 60:
            self.emotional_state = EmotionalState.NEUTRAL
        elif self.hoffnung < 75:
            self.emotional_state = EmotionalState.HOFFNUNGSVOLL
        elif self.hoffnung < 90:
            self.emotional_state = EmotionalState.MOTIVIERT
        else:
            self.emotional_state = EmotionalState.ENTSCHLOSSEN

    def make_moral_choice(self, wert: int):
        """Registriert eine moralische Entscheidung"""
        self.moral_punkte += wert

        if self.moral_punkte < -20:
            self.moral_alignment = MoralAlignment.EGOISTISCH
        elif self.moral_punkte > 20:
            self.moral_alignment = MoralAlignment.ALTRUISTISCH
        else:
            self.moral_alignment = MoralAlignment.NEUTRAL


class StoryEngine:
    """Hauptklasse für die Story-Verwaltung"""

    def __init__(self):
        self.player = PlayerCharacter()
        self.current_phase = StoryPhase.PROLOG
        self.day_counter = 0
        self.story_events = []
        self.active_quests = []
        self.completed_quests = []

        # Lade Story-Daten
        self.story_data = self._load_story_data()

        # NPCs werden von characters.py verwaltet
        self.npcs = {}

        # Event-Trigger
        self.event_triggers = {
            'day_1': False,
            'erste_flasche': False,
            'erstes_gespräch': False,
            'familie_getroffen': False,
            'freund_verloren': False
        }

    def _load_story_data(self) -> Dict:
        """Lädt Story-Daten aus JSON"""
        try:
            with open('/home/user/pfandtycoon/src/story/story_data.json', 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            return {}

    def start_story(self) -> Dict:
        """Startet die Geschichte mit dem Prolog"""
        prolog = {
            "phase": "prolog",
            "titel": "Ein Leben in Trümmern",
            "text": [
                "Es ist 6 Uhr morgens. Die Parkbank ist hart und kalt.",
                "Vor sechs Monaten hattest du noch alles: Ein Haus, eine Familie, eine Karriere.",
                "IT-Projektmanager bei einem erfolgreichen Unternehmen. 80-Stunden-Wochen. Immer erreichbar.",
                "",
                "Der Burnout kam schleichend. Die Fehler häuften sich. Die Kündigung war 'einvernehmlich'.",
                "Anna nahm die Kinder und ging. 'Du bist nicht mehr der Mann, den ich geheiratet habe.'",
                "Die Schulden kamen. Die Wohnung ging. Die Freunde schwiegen.",
                "",
                "Jetzt bist du hier. Obdachlos. Mit nichts als einer Plastiktüte und deinen Erinnerungen.",
                "",
                "Aber du bist noch am Leben. Und solange du atmest, gibt es Hoffnung.",
                "Selbst wenn sie sich anfühlt wie eine Lüge, die du dir selbst erzählst.",
                "",
                "[Du öffnest die Augen. Ein neuer Tag. Ein weiterer Überlebenskampf.]"
            ],
            "gedanke": "Wie konnte es nur so weit kommen? Vor einem Jahr war ich noch jemand...",
            "emotion": "verzweifelt"
        }

        self.player.add_gedanke(
            "Die Bank riecht nach Regen und zerbrochenen Träumen. "
            "Ich kann mich nicht mal mehr daran erinnern, wann ich das letzte Mal richtig geschlafen habe.",
            EmotionalState.VERZWEIFELT
        )

        self.current_phase = StoryPhase.ABSTIEG
        return prolog

    def progress_day(self, geld: float, flaschen: int) -> Optional[Dict]:
        """Tagesfortschritt und mögliche Story-Events"""
        self.day_counter += 1

        # Automatischer Tagebucheintrag
        if self.day_counter % 3 == 0:
            self._auto_tagebuch_eintrag(geld, flaschen)

        # Prüfe auf Story-Events basierend auf Fortschritt
        event = self._check_for_events(geld, flaschen)

        # Update Story-Phase
        self._update_story_phase(geld, flaschen)

        return event

    def _auto_tagebuch_eintrag(self, geld: float, flaschen: int):
        """Automatischer reflektierender Tagebucheintrag"""
        einträge = {
            EmotionalState.VERZWEIFELT: [
                f"Tag {self.day_counter}. Ich habe {geld:.2f}€ und {flaschen} Flaschen gesammelt. "
                f"Es fühlt sich so sinnlos an. Wie bin ich hier gelandet?",
                f"Jede Flasche erinnert mich daran, wie tief ich gefallen bin. "
                f"Die Menschen sehen durch mich hindurch, als wäre ich ein Geist.",
            ],
            EmotionalState.HOFFNUNGSLOS: [
                f"Tag {self.day_counter}. Wieder ein Tag überlebt. Mehr kann ich nicht sagen.",
                f"Ich habe heute {flaschen} Flaschen gefunden. Sophie hatte Geburtstag. Sie wird 13. "
                f"Ich war nicht da.",
            ],
            EmotionalState.NIEDERGESCHLAGEN: [
                f"Tag {self.day_counter}. Es wird langsam Routine. Das Pfandsammeln, meine ich. "
                f"Ist das nun mein Leben?",
                f"{geld:.2f}€. Nicht viel, aber es reicht für heute. Vielleicht für morgen auch.",
            ],
            EmotionalState.NEUTRAL: [
                f"Tag {self.day_counter}. Ich gewöhne mich daran. An das Leben auf der Straße. "
                f"Ob das gut oder schlecht ist?",
                f"Die Menschen hier haben auch Geschichten. Vielleicht bin ich nicht so allein, "
                f"wie ich dachte.",
            ],
            EmotionalState.HOFFNUNGSVOLL: [
                f"Tag {self.day_counter}. Heute war ein guter Tag. {flaschen} Flaschen, {geld:.2f}€. "
                f"Langsam geht es aufwärts.",
                f"Vielleicht ist noch nicht alles verloren. Vielleicht kann ich es zurück schaffen.",
            ],
            EmotionalState.MOTIVIERT: [
                f"Tag {self.day_counter}. Ich spüre wieder einen Sinn. {geld:.2f}€ gespart. "
                f"Jeden Tag ein bisschen mehr.",
                f"Heute habe ich jemandem geholfen. Das Lächeln war unbezahlbar. "
                f"Ich bin noch ein Mensch.",
            ],
            EmotionalState.ENTSCHLOSSEN: [
                f"Tag {self.day_counter}. Ich werde hier rauskommen. Ich habe {geld:.2f}€. "
                f"Es ist ein Anfang.",
                f"Die Straße hat mich nicht besiegt. Sie hat mich stärker gemacht. "
                f"Ich bin bereit für den nächsten Schritt.",
            ]
        }

        eintrag = random.choice(einträge.get(self.player.emotional_state, [
            f"Tag {self.day_counter}. Ein weiterer Tag."
        ]))

        self.player.add_tagebuch_eintrag(eintrag)

    def _check_for_events(self, geld: float, flaschen: int) -> Optional[Dict]:
        """Prüft auf Story-Events basierend auf Bedingungen"""
        # Tag 1 Event
        if self.day_counter == 1 and not self.event_triggers['day_1']:
            self.event_triggers['day_1'] = True
            return self._get_event("erster_tag")

        # Erste Flasche
        if flaschen >= 1 and not self.event_triggers['erste_flasche']:
            self.event_triggers['erste_flasche'] = True
            return self._get_event("erste_flasche")

        # Events basierend auf Phase
        if self.current_phase == StoryPhase.ABSTIEG and self.day_counter == 3:
            return self._get_event("alte_freundin_begegnung")

        if self.current_phase == StoryPhase.ÜBERLEBEN and self.day_counter == 7:
            return self._get_event("familie_gesehen")

        if self.current_phase == StoryPhase.ERKENNTNIS and geld > 50:
            return self._get_event("obdachloser_freund")

        # Zufällige Events
        if random.random() < 0.15:  # 15% Chance pro Tag
            return self._get_random_event()

        return None

    def _get_event(self, event_id: str) -> Dict:
        """Holt ein spezifisches Event"""
        # Diese Funktion wird mit events.py integriert
        try:
            from .events import get_story_event
        except ImportError:
            from events import get_story_event
        return get_story_event(event_id, self.player)

    def _get_random_event(self) -> Optional[Dict]:
        """Holt ein zufälliges Event basierend auf Phase"""
        try:
            from .events import get_random_event_for_phase
        except ImportError:
            from events import get_random_event_for_phase
        return get_random_event_for_phase(self.current_phase, self.player)

    def _update_story_phase(self, geld: float, flaschen: int):
        """Aktualisiert die Story-Phase basierend auf Fortschritt"""
        if self.current_phase == StoryPhase.PROLOG and self.day_counter > 0:
            self.current_phase = StoryPhase.ABSTIEG

        elif self.current_phase == StoryPhase.ABSTIEG and self.day_counter >= 5:
            self.current_phase = StoryPhase.ÜBERLEBEN
            self.player.add_gedanke(
                "Ich lerne, wie man überlebt. Die Straße hat ihre eigenen Regeln.",
                EmotionalState.NIEDERGESCHLAGEN
            )

        elif self.current_phase == StoryPhase.ÜBERLEBEN and self.day_counter >= 15:
            self.current_phase = StoryPhase.ERKENNTNIS
            self.player.add_gedanke(
                "Die Menschen hier... sie sind nicht so anders als ich. "
                "Jeder hat eine Geschichte. Jeder kämpft.",
                EmotionalState.NEUTRAL
            )

        elif self.current_phase == StoryPhase.ERKENNTNIS and geld >= 100:
            self.current_phase = StoryPhase.WENDEPUNKT
            self.player.add_gedanke(
                "Vielleicht ist es Zeit für eine Entscheidung. Was will ich wirklich?",
                EmotionalState.HOFFNUNGSVOLL
            )

        elif self.current_phase == StoryPhase.WENDEPUNKT and geld >= 300:
            self.current_phase = StoryPhase.AUFSTIEG
            self.player.add_gedanke(
                "Ich kann es schaffen. Ich WERDE es schaffen.",
                EmotionalState.MOTIVIERT
            )

        elif self.current_phase == StoryPhase.AUFSTIEG and geld >= 1000:
            self.current_phase = StoryPhase.EPILOG

    def make_choice(self, choice_id: str, option: int) -> Dict:
        """Verarbeitet eine Spieler-Entscheidung"""
        try:
            from .dialogues import process_choice
        except ImportError:
            from dialogues import process_choice
        result = process_choice(choice_id, option, self.player)

        # Speichere Entscheidung
        self.player.entscheidungen.append({
            "choice_id": choice_id,
            "option": option,
            "tag": self.day_counter
        })

        return result

    def get_character_state(self) -> Dict:
        """Gibt den aktuellen Charakterzustand zurück"""
        return {
            "name": self.player.name,
            "emotional_state": self.player.emotional_state.value,
            "hoffnung": self.player.hoffnung,
            "würde": self.player.würde,
            "gesundheit": self.player.gesundheit,
            "moral_alignment": self.player.moral_alignment.value,
            "story_phase": self.current_phase.value,
            "day": self.day_counter,
            "letzter_gedanke": self.player.gedanken[-1] if self.player.gedanken else None
        }

    def get_tagebuch(self) -> List[Dict]:
        """Gibt das Tagebuch zurück"""
        return self.player.tagebuch

    def check_ending_conditions(self, geld: float, stats: Dict) -> Optional[str]:
        """Prüft ob ein Ende erreicht wurde"""
        try:
            from .endings import check_endings
        except ImportError:
            from endings import check_endings
        return check_endings(self.player, geld, stats, self.day_counter)

    def trigger_ending(self, ending_id: str) -> Dict:
        """Triggert ein spezifisches Ende"""
        try:
            from .endings import get_ending
        except ImportError:
            from endings import get_ending
        return get_ending(ending_id, self.player)


# Singleton Instance
_story_engine = None

def get_story_engine() -> StoryEngine:
    """Gibt die Story-Engine Instanz zurück"""
    global _story_engine
    if _story_engine is None:
        _story_engine = StoryEngine()
    return _story_engine
