"""
Beispiel-Integration des Story-Systems in das Pfandtycoon-Spiel
================================================================

Dieses Skript zeigt, wie man das Story-System in das Hauptspiel integriert.
"""

from story_engine import get_story_engine, EmotionalState
from characters import get_character_manager
import random


class PfandtycoonGame:
    """Beispiel-Integration des Story-Systems"""

    def __init__(self):
        # Spieler-Daten
        self.geld = 0.0
        self.flaschen_gesammelt = 0
        self.tag = 0

        # Story-System
        self.story = get_story_engine()
        self.char_manager = get_character_manager()

        # Spiel-Status
        self.game_running = True
        self.ending_reached = False

    def start_game(self):
        """Startet das Spiel mit der Story"""
        print("=" * 80)
        print("PFANDTYCOON: Ein Leben in Flaschen")
        print("=" * 80)
        print()

        # Zeige Prolog
        prolog = self.story.start_story()
        self._display_story_text(prolog)

        # Hauptspiel-Loop
        self.game_loop()

    def game_loop(self):
        """Haupt-Spiel-Schleife"""
        while self.game_running and not self.ending_reached:
            self.tag += 1
            print(f"\n{'=' * 80}")
            print(f"TAG {self.tag}")
            print(f"{'=' * 80}")

            # Zeige Status
            self._display_status()

            # Spieler-Aktion
            action = self._get_player_action()

            if action == "sammeln":
                self._sammeln_action()
            elif action == "reden":
                self._reden_action()
            elif action == "tagebuch":
                self._tagebuch_action()
            elif action == "status":
                self._full_status()
            elif action == "ende":
                self.game_running = False

            # Tages-Ende
            self._end_of_day()

            # Prüfe auf Ending
            self._check_ending()

    def _sammeln_action(self):
        """Flaschen sammeln"""
        # Zufällige Anzahl Flaschen
        anzahl = random.randint(3, 15)
        pfand = anzahl * 0.25

        self.flaschen_gesammelt += anzahl
        self.geld += pfand

        print(f"\nDu sammelst {anzahl} Flaschen.")
        print(f"Pfand: {pfand:.2f}€")

        # Gedanken basierend auf Emotion
        self._inner_monologue()

        # Zufälliger Event
        if random.random() < 0.2:  # 20% Chance
            self._trigger_random_event()

    def _reden_action(self):
        """Mit NPCs reden"""
        print("\nMit wem möchtest du reden?")

        encountered = self.char_manager.get_all_encountered()
        if not encountered:
            print("Du hast noch niemanden getroffen.")
            # Erste Begegnung
            npc = self.char_manager.encounter_npc("thomas")
            if npc:
                print(f"\n{npc.erste_begegnung}")
                self._start_dialogue("thomas_first_meeting")
        else:
            for i, npc in enumerate(encountered, 1):
                print(f"{i}. {npc.name} ({npc.relationship_level.value})")

            try:
                choice = int(input("Wahl (0 für abbrechen): "))
                if 0 < choice <= len(encountered):
                    npc = encountered[choice - 1]
                    self._interact_with_npc(npc)
            except ValueError:
                print("Ungültige Eingabe.")

    def _interact_with_npc(self, npc):
        """Interaktion mit einem NPC"""
        print(f"\n{npc.get_greeting()}")

        # Verfügbare Dialoge
        from dialogues import get_available_dialogues
        dialogues = get_available_dialogues(self.story.player, npc.npc_id)

        if dialogues:
            dialogue_id = dialogues[0]  # Erster verfügbarer Dialog
            self._start_dialogue(dialogue_id)
        else:
            print(f"{npc.name} hat gerade nichts zu sagen.")
            # Kleine Beziehungs-Verbesserung für's Reden
            self.char_manager.update_relationship(npc.npc_id, 1)

    def _start_dialogue(self, dialogue_id):
        """Startet einen Dialog"""
        from dialogues import get_dialogue

        dialogue = get_dialogue(dialogue_id)
        if not dialogue:
            return

        # Zeige Intro-Text
        print()
        for line in dialogue.intro_text:
            print(line)

        # Zeige Optionen
        print("\nWas tust du?")
        for i, option in enumerate(dialogue.options, 1):
            print(f"{i}. {option['text']}")

        # Spieler-Wahl
        try:
            choice = int(input("\nDeine Wahl: ")) - 1
            if 0 <= choice < len(dialogue.options):
                result = self.story.make_choice(dialogue_id, choice)

                # Zeige Response
                print()
                for line in result['response']:
                    print(line)

                # Zeige Effekte
                print(f"\n[Effekte: {result['effects']}]")

            else:
                print("Ungültige Wahl.")
        except ValueError:
            print("Ungültige Eingabe.")

    def _tagebuch_action(self):
        """Zeigt das Tagebuch"""
        tagebuch = self.story.get_tagebuch()

        if not tagebuch:
            print("\nDein Tagebuch ist noch leer.")
            return

        print("\n" + "=" * 80)
        print("DEIN TAGEBUCH")
        print("=" * 80)

        # Zeige die letzten 5 Einträge
        for eintrag in tagebuch[-5:]:
            print(f"\nTag {eintrag['tag']} - {eintrag['emotion']}")
            print(f"Hoffnung: {eintrag['hoffnung']}/100")
            print(eintrag['text'])
            print("-" * 80)

    def _full_status(self):
        """Zeigt vollständigen Status"""
        status = self.story.get_character_state()

        print("\n" + "=" * 80)
        print("CHARACTER STATUS")
        print("=" * 80)
        print(f"Name: {status['name']}")
        print(f"Tag: {status['day']}")
        print(f"Emotionaler Zustand: {status['emotional_state']}")
        print(f"Hoffnung: {status['hoffnung']}/100")
        print(f"Würde: {status['würde']}/100")
        print(f"Gesundheit: {status['gesundheit']}/100")
        print(f"Moralische Ausrichtung: {status['moral_alignment']}")
        print(f"Story-Phase: {status['story_phase']}")

        if status['letzter_gedanke']:
            print(f"\nLetzter Gedanke:")
            print(f"  {status['letzter_gedanke']['text']}")

    def _end_of_day(self):
        """Tages-Ende Verarbeitung"""
        # Story-Fortschritt
        event = self.story.progress_day(self.geld, self.flaschen_gesammelt)

        if event:
            print("\n" + "=" * 80)
            print(f"EVENT: {event['titel']}")
            print("=" * 80)
            for line in event['text']:
                print(line)

            # Entscheidungen bei Events
            if event.get('choices'):
                self._handle_event_choices(event)

    def _handle_event_choices(self, event):
        """Verarbeitet Entscheidungen bei Events"""
        print("\nWas tust du?")
        for i, choice in enumerate(event['choices'], 1):
            print(f"{i}. {choice['text']}")

        try:
            choice = int(input("\nDeine Wahl: ")) - 1
            if 0 <= choice < len(event['choices']):
                option = event['choices'][choice]

                # Zeige Response
                print(f"\n{option['response']}")

                # Aktualisiere Stats
                self.story.player.update_emotion("event", option.get('hoffnung', 0))
                if 'würde' in option:
                    self.story.player.würde += option['würde']
                if 'geld_bonus' in option:
                    self.geld += option['geld_bonus']

        except ValueError:
            print("Ungültige Eingabe.")

    def _check_ending(self):
        """Prüft ob ein Ending erreicht wurde"""
        ending_id = self.story.check_ending_conditions(
            self.geld,
            {"flaschen": self.flaschen_gesammelt},
            self.tag
        )

        if ending_id:
            self._trigger_ending(ending_id)

    def _trigger_ending(self, ending_id):
        """Triggert ein Ending"""
        ending = self.story.trigger_ending(ending_id)

        print("\n" + "=" * 80)
        print(f"ENDE: {ending['titel']}")
        print(f"Kategorie: {ending['kategorie'].upper()}")
        print("=" * 80)

        # Zeige Ending-Text
        for line in ending['text']:
            print(line)

        print("\n" + "=" * 80)
        print("EPILOG")
        print("=" * 80)

        for line in ending['epilog']:
            print(line)

        # Finale Stats
        print("\n" + "=" * 80)
        print("FINALE STATISTIKEN")
        print("=" * 80)
        stats = ending['player_stats']
        print(f"Tage überlebt: {stats['tage_überlebt']}")
        print(f"Finale Hoffnung: {stats['hoffnung_final']}/100")
        print(f"Finale Würde: {stats['würde_final']}/100")
        print(f"Moralische Ausrichtung: {stats['moral_alignment']}")
        print(f"Beziehungen geknüpft: {stats['beziehungen']}")
        print(f"Entscheidungen getroffen: {stats['entscheidungen']}")
        print(f"Geld gesammelt: {self.geld:.2f}€")
        print(f"Flaschen gesammelt: {self.flaschen_gesammelt}")

        self.ending_reached = True
        self.game_running = False

    def _display_story_text(self, story_data):
        """Zeigt Story-Text"""
        if 'titel' in story_data:
            print(f"\n{story_data['titel']}")
            print("=" * len(story_data['titel']))

        if 'text' in story_data:
            for line in story_data['text']:
                print(line)

        if 'gedanke' in story_data:
            print(f"\n[Gedanke: {story_data['gedanke']}]")

    def _display_status(self):
        """Zeigt kurzen Status"""
        status = self.story.get_character_state()
        print(f"\nGeld: {self.geld:.2f}€ | Flaschen: {self.flaschen_gesammelt} | "
              f"Hoffnung: {status['hoffnung']}/100 | {status['emotional_state']}")

    def _get_player_action(self):
        """Holt Spieler-Aktion"""
        print("\nWas tust du?")
        print("1. Flaschen sammeln")
        print("2. Mit jemandem reden")
        print("3. Tagebuch lesen")
        print("4. Status anzeigen")
        print("5. Spiel beenden")

        choice = input("\nDeine Wahl: ").strip()

        actions = {
            "1": "sammeln",
            "2": "reden",
            "3": "tagebuch",
            "4": "status",
            "5": "ende"
        }

        return actions.get(choice, "sammeln")

    def _inner_monologue(self):
        """Zeigt inneren Monolog"""
        if self.story.player.gedanken:
            letzter = self.story.player.gedanken[-1]
            print(f"\n[Gedanke: {letzter['text']}]")

    def _trigger_random_event(self):
        """Triggert ein zufälliges Event"""
        from events import get_random_event_for_phase

        event = get_random_event_for_phase(
            self.story.current_phase,
            self.story.player
        )

        if event:
            print("\n" + "=" * 80)
            print(f"EREIGNIS: {event['titel']}")
            print("=" * 80)
            for line in event['text']:
                print(line)


def main():
    """Hauptfunktion - Startet das Spiel"""
    print("""
    ╔═══════════════════════════════════════════════════════════════════╗
    ║                                                                   ║
    ║                    PFANDTYCOON                                    ║
    ║                Ein Leben in Flaschen                              ║
    ║                                                                   ║
    ║    Ein emotionales Spiel über Obdachlosigkeit, Hoffnung          ║
    ║    und den Kampf, wieder aufzustehen.                            ║
    ║                                                                   ║
    ║    TRIGGER-WARNUNG:                                               ║
    ║    Dieses Spiel behandelt schwere Themen wie Obdachlosigkeit,    ║
    ║    Depression, Substanzmissbrauch und Familienverlust.           ║
    ║                                                                   ║
    ╚═══════════════════════════════════════════════════════════════════╝
    """)

    input("Drücke ENTER um zu beginnen...")

    game = PfandtycoonGame()
    game.start_game()

    print("\nDanke fürs Spielen.")
    print("\nHilfe für Obdachlose:")
    print("- Telefonseelsorge: 0800 111 0 111")
    print("- Bahnhofsmission: An allen größeren Bahnhöfen")
    print("- Kältebus (Winter): Kontakt über lokale Sozialstellen")


if __name__ == "__main__":
    main()
