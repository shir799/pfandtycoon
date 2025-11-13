"""
Pfandtycoon - Zufällige Begegnungen
Verwaltet zufällige NPC-Begegnungen an verschiedenen Orten
"""

import random
from typing import Dict, List, Optional, Tuple
from .npc_types import NPC, NPCType, create_random_citizen


class EncounterEvent:
    """Ein Begegnungs-Event"""

    def __init__(
        self,
        event_id: str,
        title: str,
        description: str,
        npc: Optional[NPC] = None,
        choices: Optional[List[Dict]] = None,
        chance: float = 0.1
    ):
        """
        Initialisiert ein Begegnungs-Event

        Args:
            event_id: Eindeutige ID
            title: Titel
            description: Beschreibung
            npc: Beteiligter NPC (optional)
            choices: Auswahl-Optionen
            chance: Spawn-Chance (0-1)
        """
        self.event_id = event_id
        self.title = title
        self.description = description
        self.npc = npc
        self.choices = choices or []
        self.chance = chance
        self.times_triggered = 0

    def to_dict(self) -> dict:
        """Serialisiert das Event"""
        return {
            "event_id": self.event_id,
            "title": self.title,
            "description": self.description,
            "times_triggered": self.times_triggered
        }


class EncounterChoice:
    """Eine Auswahl in einem Begegnungs-Event"""

    def __init__(
        self,
        text: str,
        consequence: str,
        reputation_change: Dict[str, int] = None,
        money_change: float = 0,
        items_gained: List[str] = None,
        items_lost: List[str] = None
    ):
        self.text = text
        self.consequence = consequence
        self.reputation_change = reputation_change or {}
        self.money_change = money_change
        self.items_gained = items_gained or []
        self.items_lost = items_lost or []


class EncounterSystem:
    """
    Verwaltet zufällige Begegnungen mit NPCs
    """

    def __init__(self):
        """Initialisiert das Encounter-System"""
        self.encounter_events: Dict[str, EncounterEvent] = {}
        self.location_encounters: Dict[str, List[str]] = {}
        self.encounter_history: List[Dict] = []

        # Statistiken
        self.total_encounters = 0
        self.encounters_by_location: Dict[str, int] = {}

        # Initialisiere vordefinierte Events
        self._create_predefined_encounters()

    def _create_predefined_encounters(self):
        """Erstellt vordefinierte Begegnungs-Events"""

        # Park-Begegnungen
        self._add_encounter(
            location="Park",
            event=EncounterEvent(
                event_id="park_homeless_sharing",
                title="Teilende Obdachlose",
                description="Du siehst zwei Obdachlose, die ihr Essen teilen. Einer von ihnen winkt dir zu.",
                choices=[
                    {
                        "text": "Zu ihnen setzen",
                        "consequence": "Sie teilen ihr Essen mit dir. Du fühlst dich weniger allein.",
                        "reputation_change": {"homeless": 5},
                        "money_change": 0
                    },
                    {
                        "text": "Freundlich zurückwinken und weitergehen",
                        "consequence": "Du winkst zurück und gehst weiter.",
                        "reputation_change": {"homeless": 1}
                    },
                    {
                        "text": "Ignorieren",
                        "consequence": "Du ignorierst sie.",
                        "reputation_change": {"homeless": -2}
                    }
                ],
                chance=0.15
            )
        )

        self._add_encounter(
            location="Park",
            event=EncounterEvent(
                event_id="park_lost_wallet",
                title="Verlorene Geldbörse",
                description="Du findest eine Geldbörse auf einer Bank. Sie enthält 20€ und einen Ausweis.",
                choices=[
                    {
                        "text": "Zur Polizei bringen",
                        "consequence": "Die Polizei bedankt sich für deine Ehrlichkeit.",
                        "reputation_change": {"police": 15, "citizens": 5},
                        "money_change": 0
                    },
                    {
                        "text": "Das Geld nehmen",
                        "consequence": "Du nimmst das Geld. Niemand hat es gesehen.",
                        "reputation_change": {},
                        "money_change": 20
                    },
                    {
                        "text": "Liegen lassen",
                        "consequence": "Du lässt die Geldbörse liegen.",
                        "reputation_change": {}
                    }
                ],
                chance=0.1
            )
        )

        # Bahnhof-Begegnungen
        self._add_encounter(
            location="Bahnhof",
            event=EncounterEvent(
                event_id="station_drug_offer",
                title="Verdächtiges Angebot",
                description="Ein Mann spricht dich an und bietet dir 'etwas Besonderes' an.",
                choices=[
                    {
                        "text": "Ablehnen und weggehen",
                        "consequence": "Du lehnst höflich ab und gehst weiter.",
                        "reputation_change": {}
                    },
                    {
                        "text": "Polizei rufen",
                        "consequence": "Die Polizei erscheint, aber der Mann ist schon weg. Sie bedanken sich.",
                        "reputation_change": {"police": 10},
                        "money_change": 0
                    },
                    {
                        "text": "Aggressiv reagieren",
                        "consequence": "Der Mann wird wütend. Das zieht Aufmerksamkeit an.",
                        "reputation_change": {"citizens": -5}
                    }
                ],
                chance=0.12
            )
        )

        self._add_encounter(
            location="Bahnhof",
            event=EncounterEvent(
                event_id="station_tourist_help",
                title="Verwirrter Tourist",
                description="Ein Tourist fragt dich nach dem Weg. Er sieht verloren aus.",
                choices=[
                    {
                        "text": "Ihm helfen",
                        "consequence": "Er bedankt sich herzlich und gibt dir 5€ Trinkgeld.",
                        "reputation_change": {"citizens": 5},
                        "money_change": 5
                    },
                    {
                        "text": "Sagen, dass du auch fremd bist",
                        "consequence": "Du erklärst, dass du ihm nicht helfen kannst.",
                        "reputation_change": {}
                    },
                    {
                        "text": "Nach Geld fragen",
                        "consequence": "Der Tourist fühlt sich unwohl und geht schnell weg.",
                        "reputation_change": {"citizens": -3}
                    }
                ],
                chance=0.2
            )
        )

        # Innenstadt-Begegnungen
        self._add_encounter(
            location="Innenstadt",
            event=EncounterEvent(
                event_id="downtown_street_musician",
                title="Straßenmusiker",
                description="Ein Straßenmusiker spielt wunderschöne Musik. Sein Hut liegt vor ihm.",
                choices=[
                    {
                        "text": "2€ geben",
                        "consequence": "Er lächelt dich an und spielt weiter. Du fühlst dich gut.",
                        "reputation_change": {"citizens": 3},
                        "money_change": -2
                    },
                    {
                        "text": "Zuhören und weitergehen",
                        "consequence": "Du genießt die Musik kurz und gehst weiter.",
                        "reputation_change": {}
                    },
                    {
                        "text": "Mit ihm reden",
                        "consequence": "Ihr unterhaltet euch über das Leben auf der Straße.",
                        "reputation_change": {"homeless": 5}
                    }
                ],
                chance=0.18
            )
        )

        self._add_encounter(
            location="Innenstadt",
            event=EncounterEvent(
                event_id="downtown_job_offer",
                title="Arbeitsgelegenheit",
                description="Ein Geschäftsinhaber fragt, ob du ihm beim Aufräumen helfen kannst.",
                choices=[
                    {
                        "text": "Zusagen",
                        "consequence": "Nach einer Stunde Arbeit gibt er dir 15€. Ehrliche Arbeit fühlt sich gut an.",
                        "reputation_change": {"shopkeepers": 10, "citizens": 5},
                        "money_change": 15
                    },
                    {
                        "text": "Ablehnen",
                        "consequence": "Du lehnst höflich ab.",
                        "reputation_change": {}
                    }
                ],
                chance=0.08
            )
        )

        # Strand-Begegnungen
        self._add_encounter(
            location="Strand",
            event=EncounterEvent(
                event_id="beach_family_picnic",
                title="Familien-Picknick",
                description="Eine Familie macht ein Picknick. Ihr kleiner Sohn schaut dich neugierig an.",
                choices=[
                    {
                        "text": "Freundlich winken",
                        "consequence": "Die Familie lächelt zurück. Der Vater kommt zu dir und gibt dir etwas Essen.",
                        "reputation_change": {"citizens": 5},
                        "money_change": 0
                    },
                    {
                        "text": "Weiter Flaschen suchen",
                        "consequence": "Du konzentrierst dich auf deine Arbeit.",
                        "reputation_change": {}
                    },
                    {
                        "text": "Wegschauen",
                        "consequence": "Du schaust weg, um sie nicht zu stören.",
                        "reputation_change": {}
                    }
                ],
                chance=0.15
            )
        )

        # Allgemeine Begegnungen (überall)
        self._add_encounter(
            location="any",
            event=EncounterEvent(
                event_id="random_kindness",
                title="Zufällige Freundlichkeit",
                description="Eine ältere Dame spricht dich an und fragt, ob es dir gut geht.",
                choices=[
                    {
                        "text": "Ehrlich antworten",
                        "consequence": "Sie hört zu und gibt dir 10€. 'Gib die Hoffnung nicht auf', sagt sie.",
                        "reputation_change": {"citizens": 10},
                        "money_change": 10
                    },
                    {
                        "text": "Sagen, dass alles okay ist",
                        "consequence": "Sie lächelt und geht weiter.",
                        "reputation_change": {"citizens": 2}
                    }
                ],
                chance=0.05
            )
        )

        self._add_encounter(
            location="any",
            event=EncounterEvent(
                event_id="random_aggression",
                title="Belästigung",
                description="Eine Gruppe Jugendlicher macht sich über dich lustig.",
                choices=[
                    {
                        "text": "Ignorieren",
                        "consequence": "Du ignorierst sie und gehst weiter. Sie verlieren das Interesse.",
                        "reputation_change": {}
                    },
                    {
                        "text": "Zurück provozieren",
                        "consequence": "Die Situation eskaliert. Du bereust deine Entscheidung.",
                        "reputation_change": {"citizens": -10}
                    },
                    {
                        "text": "Ruhig bleiben und weitergehen",
                        "consequence": "Du bleibst ruhig. Ein Passant kommt dir zu Hilfe.",
                        "reputation_change": {"citizens": 5}
                    }
                ],
                chance=0.08
            )
        )

    def _add_encounter(self, location: str, event: EncounterEvent):
        """Fügt ein Encounter-Event hinzu"""
        self.encounter_events[event.event_id] = event

        if location not in self.location_encounters:
            self.location_encounters[location] = []

        self.location_encounters[location].append(event.event_id)

    def check_for_encounter(self, location: str, time_of_day: str = "day") -> Optional[EncounterEvent]:
        """
        Prüft ob eine zufällige Begegnung stattfindet

        Args:
            location: Aktueller Ort
            time_of_day: Tageszeit

        Returns:
            EncounterEvent oder None
        """
        # Sammle mögliche Events für diesen Ort
        possible_events = []

        # Orts-spezifische Events
        if location in self.location_encounters:
            for event_id in self.location_encounters[location]:
                event = self.encounter_events[event_id]
                if random.random() < event.chance:
                    possible_events.append(event)

        # Allgemeine Events (funktionieren überall)
        if "any" in self.location_encounters:
            for event_id in self.location_encounters["any"]:
                event = self.encounter_events[event_id]
                if random.random() < event.chance:
                    possible_events.append(event)

        # Wähle ein zufälliges Event wenn verfügbar
        if possible_events:
            event = random.choice(possible_events)
            event.times_triggered += 1
            self.total_encounters += 1

            # Statistiken
            if location not in self.encounters_by_location:
                self.encounters_by_location[location] = 0
            self.encounters_by_location[location] += 1

            # In Historie aufnehmen
            self.encounter_history.append({
                "event_id": event.event_id,
                "location": location,
                "time": time_of_day
            })

            return event

        return None

    def get_npc_at_location(
        self,
        location: str,
        available_npcs: List[NPC],
        time_of_day: str = "day"
    ) -> Optional[NPC]:
        """
        Prüft ob ein NPC an diesem Ort erscheint

        Args:
            location: Aktueller Ort
            available_npcs: Liste verfügbarer NPCs
            time_of_day: Tageszeit

        Returns:
            NPC oder None
        """
        # Filtere NPCs die an diesem Ort spawnen können
        possible_npcs = [
            npc for npc in available_npcs
            if npc.should_spawn(location, time_of_day) and npc.is_available
        ]

        if possible_npcs:
            npc = random.choice(possible_npcs)
            npc.current_location = location
            return npc

        # Mit geringer Chance einen zufälligen Bürger spawnen
        if random.random() < 0.2:
            citizen = create_random_citizen()
            citizen.current_location = location
            return citizen

        return None

    def get_multiple_npcs_at_location(
        self,
        location: str,
        available_npcs: List[NPC],
        time_of_day: str = "day",
        max_npcs: int = 3
    ) -> List[NPC]:
        """
        Gibt mehrere NPCs zurück die an diesem Ort sein können

        Args:
            location: Aktueller Ort
            available_npcs: Liste verfügbarer NPCs
            time_of_day: Tageszeit
            max_npcs: Maximale Anzahl NPCs

        Returns:
            Liste von NPCs
        """
        npcs = []

        for npc in available_npcs:
            if len(npcs) >= max_npcs:
                break

            if npc.should_spawn(location, time_of_day) and npc.is_available:
                npc.current_location = location
                npcs.append(npc)

        return npcs

    def create_dynamic_encounter(
        self,
        npc: NPC,
        location: str
    ) -> EncounterEvent:
        """
        Erstellt ein dynamisches Encounter basierend auf NPC

        Args:
            npc: Der NPC
            location: Der Ort

        Returns:
            Dynamisches EncounterEvent
        """
        event_id = f"dynamic_{npc.name}_{location}_{random.randint(1000, 9999)}"

        # Erstelle Event basierend auf NPC-Typ
        if npc.npc_type == NPCType.HOMELESS:
            return EncounterEvent(
                event_id=event_id,
                title=f"Begegnung mit {npc.name}",
                description=f"Du triffst {npc.name} am {location}. {npc.description}",
                npc=npc,
                choices=[
                    {
                        "text": "Hallo sagen",
                        "consequence": f"{npc.name} grüßt zurück.",
                        "reputation_change": {npc.name: 2}
                    },
                    {
                        "text": "Weitergehen",
                        "consequence": "Du gehst weiter.",
                        "reputation_change": {}
                    }
                ],
                chance=1.0
            )
        elif npc.npc_type == NPCType.POLICE:
            return EncounterEvent(
                event_id=event_id,
                title=f"Polizeikontrolle",
                description=f"{npc.name} kontrolliert die Gegend.",
                npc=npc,
                choices=[
                    {
                        "text": "Freundlich grüßen",
                        "consequence": f"{npc.name} nickt dir zu.",
                        "reputation_change": {npc.name: 1, "police": 1}
                    },
                    {
                        "text": "Unauffällig weitergehen",
                        "consequence": "Du gehst unauffällig weiter.",
                        "reputation_change": {}
                    },
                    {
                        "text": "Ausweichen",
                        "consequence": f"{npc.name} bemerkt dein Verhalten und wird misstrauisch.",
                        "reputation_change": {npc.name: -5, "police": -3}
                    }
                ],
                chance=1.0
            )
        else:
            return EncounterEvent(
                event_id=event_id,
                title=f"Begegnung mit {npc.name}",
                description=f"Du triffst {npc.name}.",
                npc=npc,
                choices=[
                    {
                        "text": "Grüßen",
                        "consequence": "Du grüßt freundlich.",
                        "reputation_change": {npc.name: 1}
                    }
                ],
                chance=1.0
            )

    def get_encounter_statistics(self) -> Dict:
        """Gibt Statistiken zu Encounters zurück"""
        return {
            "total_encounters": self.total_encounters,
            "encounters_by_location": self.encounters_by_location.copy(),
            "total_events": len(self.encounter_events),
            "recent_encounters": self.encounter_history[-10:]
        }

    def to_dict(self) -> dict:
        """Serialisiert das System für Speicherung"""
        return {
            "encounter_history": self.encounter_history.copy(),
            "total_encounters": self.total_encounters,
            "encounters_by_location": self.encounters_by_location.copy(),
            "event_triggers": {
                event_id: event.times_triggered
                for event_id, event in self.encounter_events.items()
            }
        }

    def from_dict(self, data: dict):
        """Lädt das System aus gespeicherten Daten"""
        self.encounter_history = data.get("encounter_history", [])
        self.total_encounters = data.get("total_encounters", 0)
        self.encounters_by_location = data.get("encounters_by_location", {})

        # Lade Event-Trigger-Zähler
        event_triggers = data.get("event_triggers", {})
        for event_id, times in event_triggers.items():
            if event_id in self.encounter_events:
                self.encounter_events[event_id].times_triggered = times
