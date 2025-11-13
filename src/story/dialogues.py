"""
Dialog-System für Pfandtycoon
Konversationen mit NPCs mit emotionaler Tiefe
"""

from typing import Dict, List, Optional

try:
    from .story_engine import EmotionalState
    from .characters import get_character_manager
except ImportError:
    from story_engine import EmotionalState
    from characters import get_character_manager


class Dialogue:
    """Ein Dialog mit Auswahlmöglichkeiten"""

    def __init__(self, dialogue_id: str, npc_id: str, trigger_condition: str,
                 intro_text: List[str], options: List[Dict]):
        self.dialogue_id = dialogue_id
        self.npc_id = npc_id
        self.trigger_condition = trigger_condition
        self.intro_text = intro_text
        self.options = options  # Liste von Dialog-Optionen

    def to_dict(self) -> Dict:
        return {
            "dialogue_id": self.dialogue_id,
            "npc_id": self.npc_id,
            "intro_text": self.intro_text,
            "options": self.options
        }


# Dialog-Optionen für verschiedene NPCs
DIALOGUES = {
    # Thomas Dialoge
    "thomas_first_meeting": Dialogue(
        dialogue_id="thomas_first_meeting",
        npc_id="thomas",
        trigger_condition="first_encounter",
        intro_text=[
            "Der alte Mann schaut dich mit müden, aber freundlichen Augen an.",
            "'Du bist neu hier, stimmt's? Das sieht man.'",
            "Er zeigt auf den Platz neben sich. 'Setz dich. Die Straße ist hart genug, "
            "da kann man wenigstens Gesellschaft haben.'"
        ],
        options=[
            {
                "text": "Setze dich zu ihm",
                "response": [
                    "'Kluge Entscheidung', sagt Thomas. 'Ich bin Thomas. War mal Lehrer.'",
                    "Er lacht trocken. 'Jetzt lehre ich die härteste Lektion von allen: Überleben.'",
                    "",
                    "'Erste Regel: Kenne deine Sammelpunkte. Donnerstags nach 18 Uhr, "
                    "Bahnhof Ost-Ausgang. Da schmeißen die Pendler am meisten weg.'",
                    "",
                    "'Zweite Regel: Bleib unsichtbar. Die Leute mögen keine Erinnerungen daran, "
                    "wie schnell es gehen kann. Du bist diese Erinnerung.'",
                    "",
                    "'Und dritte Regel...' Er holt eine Flasche hervor. 'Vergiss manchmal. "
                    "Das Leben ist leichter, wenn man nicht zu viel nachdenkt.'"
                ],
                "relationship_change": 2,
                "hoffnung_change": 5,
                "unlock": "thomas_as_friend"
            },
            {
                "text": "Bleib stehen, höre nur zu",
                "response": [
                    "Thomas nickt verständnisvoll. 'Noch nicht bereit zu akzeptieren, was du bist. "
                    "Das ist okay.'",
                    "",
                    "'Aber lass dir eines sagen, Junge: Stolz ist ein Luxus, den wir uns nicht "
                    "leisten können.'",
                    "",
                    "Er steht auf. 'Wenn du reden willst, ich bin meistens hier. "
                    "Die Parkbank wird nicht so schnell besetzt.' Er lacht bitter."
                ],
                "relationship_change": 0,
                "hoffnung_change": -5
            },
            {
                "text": "Geh weg, du willst nicht wie er enden",
                "response": [
                    "Du gehst weg ohne ein Wort. Hörst noch sein leises: 'Du bist schon wie ich. "
                    "Du weißt es nur noch nicht.'",
                    "",
                    "Die Worte hallen in deinem Kopf nach. Die ganze Nacht."
                ],
                "relationship_change": -1,
                "hoffnung_change": -10,
                "würde_change": 5
            }
        ]
    ),

    "thomas_alcohol_offer": Dialogue(
        dialogue_id="thomas_alcohol_offer",
        npc_id="thomas",
        trigger_condition="friend_level",
        intro_text=[
            "Thomas sitzt an eurer üblichen Stelle. Heute sieht er besonders müde aus.",
            "'Die Dämonen sind heute besonders laut', murmelt er.",
            "Er hält dir die Flasche hin. 'Manchmal ist Vergessen die einzige Gnade, die wir haben.'"
        ],
        options=[
            {
                "text": "Trinke mit ihm",
                "response": [
                    "Der Alkohol brennt, aber dann kommt die Wärme. Das Vergessen.",
                    "Thomas erzählt von seiner Frau. Maria. Von seiner Tochter. Charlotte.",
                    "'Sie haben aufgegeben. Beide. Kann ich ihnen nicht verübeln.'",
                    "",
                    "Ihr trinkt bis die Sterne verschwimmen. Bis die Schmerzen dumpf werden.",
                    "Am nächsten Morgen ist dein Kopf schwer. Dein Herz noch schwerer.",
                    "",
                    "War es das wert? Du weißt es nicht."
                ],
                "relationship_change": 3,
                "hoffnung_change": -15,
                "gesundheit_change": -10,
                "moral_change": -10,
                "unlock": "alcoholism_path"
            },
            {
                "text": "Lehne ab, bleib nüchtern",
                "response": [
                    "'Gut so', sagt Thomas leise. 'Einer von uns sollte klar bleiben.'",
                    "Er trinkt allein. Du sitzt bei ihm. Schweigend.",
                    "",
                    "Manchmal ist Schweigen genug. Manchmal ist Anwesenheit alles."
                ],
                "relationship_change": 2,
                "hoffnung_change": 10,
                "würde_change": 10
            },
            {
                "text": "Versuche ihn zu überzeugen, nicht zu trinken",
                "response": [
                    "'Ich habe es versucht', flüstert Thomas. 'Hundert Mal. Tausend Mal.'",
                    "'Aber die Erinnerungen... sie sind zu laut. Zu schmerzhaft.'",
                    "",
                    "Er weint. Ein alter Mann, gebrochen von Leben.",
                    "'Versprich mir etwas', sagt er. 'Versprich mir, dass du es nicht aufgibst. "
                    "Dass du nicht wirst wie ich.'",
                    "",
                    "Du versprichst es. Und meinst es."
                ],
                "relationship_change": 5,
                "hoffnung_change": 20,
                "würde_change": 5,
                "moral_change": 15,
                "special_flag": "thomas_promise"
            }
        ]
    ),

    # Sarah Dialoge
    "sarah_first_encounter": Dialogue(
        dialogue_id="sarah_first_encounter",
        npc_id="sarah",
        trigger_condition="random_event",
        intro_text=[
            "Sarah steht vor dir, den 20-Euro-Schein in der Hand.",
            "Tränen laufen über ihr Gesicht. 'Max... wie konnte es so weit kommen?'",
            "",
            "'Wir haben uns Sorgen gemacht. Ich habe versucht anzurufen, aber...'",
            "Sie verstummt. Was soll sie auch sagen?"
        ],
        options=[
            {
                "text": "Nimm das Geld, bedanke dich",
                "response": [
                    "Du nimmst den Schein. 'Danke', murmelst du.",
                    "Sarah nickt, erleichtert, etwas tun zu können. 'Brauchst du... mehr? "
                    "Ich könnte...'",
                    "",
                    "'Nein', unterbrichst du. 'Das reicht. Wirklich.'",
                    "",
                    "Sie geht. Schnell. Als könnte dein Schicksal ansteckend sein.",
                    "Das Geld in deiner Hand fühlt sich schwer an. Schwerer als 20 Euro sein sollten."
                ],
                "relationship_change": 1,
                "hoffnung_change": 5,
                "würde_change": -10,
                "geld_bonus": 20
            },
            {
                "text": "Lehne das Geld ab",
                "response": [
                    "'Ich brauche kein Mitleid', sagst du. Härter als beabsichtigt.",
                    "Sarah zuckt zusammen. 'Das ist kein Mitleid, Max. Das ist... das ist Freundschaft.'",
                    "",
                    "'Freundschaft?' Du lachst bitter. 'Wo warst du, als ich gefeuert wurde? "
                    "Als Anna mich rauswarf?'",
                    "",
                    "'Du hast nicht zurückgerufen', flüstert sie. 'Ich habe angerufen. Immer wieder.'",
                    "",
                    "Die Wahrheit trifft dich. Sie hat recht. Du warst es, der sich zurückgezogen hat.",
                    "Aber zuzugeben würde bedeuten, Verantwortung zu übernehmen."
                ],
                "relationship_change": -2,
                "hoffnung_change": -5,
                "würde_change": 10
            },
            {
                "text": "Erzähle ihr alles",
                "response": [
                    "Die Worte brechen aus dir heraus. Alles. Der Burnout. Die Angst. Die Scham.",
                    "Wie Anna's Blick sich verändert hat. Wie die Kinder dich ansahen.",
                    "Wie du eine Flasche nach der anderen gesammelt hast, "
                    "nur um zu beweisen, dass du noch zu etwas gut bist.",
                    "",
                    "Sarah hört zu. Wirklich zu. Wie früher, in den Meetings, "
                    "wenn du Probleme hattest.",
                    "",
                    "'Max', sagt sie schließlich. 'Du bist immer noch der brillante Kopf, "
                    "der du warst. Das hier...' sie zeigt auf die Straße, 'das definiert dich nicht.'",
                    "",
                    "Sie gibt dir ihre Karte. Die neue. 'Wenn du bereit bist, zurückzukommen. "
                    "Wir brauchen gute Leute. Wir brauchen dich.'",
                    "",
                    "Zum ersten Mal seit Monaten fühlst du etwas wie Hoffnung."
                ],
                "relationship_change": 5,
                "hoffnung_change": 25,
                "würde_change": 5,
                "moral_change": 10,
                "unlock": "sarah_job_path",
                "special_item": "sarah_business_card"
            }
        ]
    ),

    # Sophie Dialog (Brief)
    "sophie_letter_response": Dialogue(
        dialogue_id="sophie_letter_response",
        npc_id="sophie",
        trigger_condition="event_triggered",
        intro_text=[
            "Du hältst Sophies Brief in den Händen.",
            "'Warum kommst du nicht mehr?'",
            "Die Frage eines Kindes. So einfach. So kompliziert."
        ],
        options=[
            {
                "text": "Schreibe zurück - sage die Wahrheit",
                "response": [
                    "Mit zitternden Händen schreibst du:",
                    "",
                    "'Liebe Sophie,",
                    "Papa ist nicht krank. Papa ist obdachlos. Papa hat versagt.",
                    "Aber Papa liebt dich. Jeden Tag. Jede Sekunde.",
                    "Papa wird einen Weg zurück finden. Versprochen.'",
                    "",
                    "Du weißt nicht, ob sie den Brief je lesen wird. Anna wird ihn vielleicht abfangen.",
                    "Aber du hast die Wahrheit gesagt. Das ist ein Anfang."
                ],
                "relationship_change": 3,
                "hoffnung_change": 20,
                "moral_change": 15,
                "special_flag": "truth_to_sophie"
            },
            {
                "text": "Schreibe zurück - halte die Lüge aufrecht",
                "response": [
                    "'Liebe Sophie,",
                    "Papa ist noch krank. Aber es wird besser. Bald komme ich dich besuchen.",
                    "Sei lieb zu Mama. Pass auf Leon auf.",
                    "Papa liebt dich.'",
                    "",
                    "Die Lüge schmeckt bitter. Aber vielleicht ist sie freundlicher als die Wahrheit.",
                    "Vielleicht."
                ],
                "relationship_change": 1,
                "hoffnung_change": 5,
                "moral_change": -5,
                "special_flag": "lie_to_sophie"
            },
            {
                "text": "Schreibe nicht zurück",
                "response": [
                    "Du faltest den Brief zusammen. Steckst ihn weg.",
                    "Was sollst du auch schreiben? Jede Antwort wäre eine Lüge oder würde sie verletzen.",
                    "",
                    "Schweigen ist vielleicht die grausamste Antwort. Aber es ist die sicherste.",
                    "Für sie. Nicht für dich."
                ],
                "relationship_change": -2,
                "hoffnung_change": -10,
                "moral_change": -10,
                "special_flag": "silence_to_sophie"
            }
        ]
    ),

    # Maria Dialog
    "maria_weekly_visit": Dialogue(
        dialogue_id="maria_weekly_visit",
        npc_id="maria",
        trigger_condition="weekly",
        intro_text=[
            "Maria kommt wie jeden Donnerstag. Heute hat sie nicht nur Suppe.",
            "'Ich habe etwas für Sie', sagt sie und gibt dir ein Päckchen.",
            "Darin: Ein warmer Pullover, Socken, eine Zahnbürste.",
            "'Würde beginnt mit kleinen Dingen', sagt sie sanft."
        ],
        options=[
            {
                "text": "Nimm dankbar an",
                "response": [
                    "'Danke', sagst du. Und meinst es.",
                    "Maria lächelt. 'Mein Sohn hat es geschafft. Sie können das auch.'",
                    "",
                    "'Wie hat er...?' fragst du.",
                    "'Einen Tag nach dem anderen', antwortet sie. 'Und er hatte Menschen, "
                    "die an ihn glaubten. So wie ich an Sie glaube.'",
                    "",
                    "Die Worte sind einfach. Aber sie berühren etwas tief in dir.",
                    "Etwas, das du schon vergessen glaubtest. Hoffnung."
                ],
                "relationship_change": 3,
                "hoffnung_change": 15,
                "würde_change": 10,
                "gesundheit_change": 5
            },
            {
                "text": "Frage nach ihrem Sohn",
                "response": [
                    "Maria's Augen leuchten auf. 'Sie wollen von Thomas hören?'",
                    "Sie erzählt. Von den dunklen Zeiten. Von der Verzweiflung. Von Rückschlägen.",
                    "'Aber er hat nie ganz aufgegeben. Und ich habe nie aufgehört zu glauben.'",
                    "",
                    "'Heute arbeitet er in einer Werkstatt. Hat eine kleine Wohnung. "
                    "Kommt jeden Sonntag zum Essen.'",
                    "",
                    "'Der Weg zurück ist möglich', sagt sie. 'Schwer, aber möglich.'",
                    "",
                    "Du beginnst zu glauben, dass sie recht haben könnte."
                ],
                "relationship_change": 4,
                "hoffnung_change": 25,
                "moral_change": 10,
                "unlock": "recovery_path"
            },
            {
                "text": "Weise es zurück - du willst keine Almosen",
                "response": [
                    "'Das sind keine Almosen', sagt Maria bestimmt. 'Das ist Menschlichkeit.'",
                    "'Ich war an seinem tiefsten Punkt', fährt sie fort. 'Ich habe gesehen, "
                    "wie Stolz Menschen zerstören kann.'",
                    "",
                    "'Hilfe anzunehmen ist keine Schwäche. Es ist Stärke.'",
                    "",
                    "Sie legt das Päckchen neben dich. 'Ich lasse es hier. Falls Sie es sich anders überlegen.'",
                    "Dann geht sie. Das Päckchen bleibt. Eine stumme Einladung zur Hoffnung."
                ],
                "relationship_change": 1,
                "hoffnung_change": -5,
                "würde_change": -5,
                "special_flag": "maria_gift_rejected"
            }
        ]
    ),

    # Jonas Dialog
    "jonas_first_night": Dialogue(
        dialogue_id="jonas_first_night",
        npc_id="jonas",
        trigger_condition="random_encounter",
        intro_text=[
            "Du findest ihn unter der Brücke. Er zittert, obwohl es nicht kalt ist.",
            "'Sie sind tot', flüstert er. 'Einfach so. Beide.'",
            "Er ist jung. Viel zu jung für das hier.",
            "'Ich weiß nicht, was ich tun soll', sagt er. 'Ich habe niemanden mehr.'"
        ],
        options=[
            {
                "text": "Bleib bei ihm, rede mit ihm",
                "response": [
                    "Du setzt dich neben ihn. 'Ich weiß, wie das ist', sagst du.",
                    "'Wenn alles wegbricht. Wenn du allein bist.'",
                    "",
                    "Jonas schaut dich an. In seinen Augen ist pure Verzweiflung.",
                    "'Wird es besser?' fragt er.",
                    "",
                    "Du willst lügen. Ihm sagen, dass alles gut wird. Aber du respektierst ihn zu sehr dafür.",
                    "'Es wird anders', sagst du. 'Nicht unbedingt besser. Aber anders. "
                    "Und du lernst zu überleben.'",
                    "",
                    "'Ich bin hier', fügst du hinzu. 'Du bist nicht allein.'"
                ],
                "relationship_change": 5,
                "hoffnung_change": 10,
                "moral_change": 20,
                "unlock": "jonas_friendship"
            },
            {
                "text": "Gib ihm praktische Tipps",
                "response": [
                    "'Hör zu', sagst du. 'Emotionen helfen nicht. Du musst praktisch denken.'",
                    "'Erste Regel: Finde einen sicheren Schlafplatz. Hier ist zu offen.'",
                    "'Zweite: Lerne die Essensausgabe-Zeiten. Suppenküche, Tafel, alles.'",
                    "'Dritte: Halte dich von Drogen fern. Und von Typen wie Klaus.'",
                    "",
                    "Jonas nickt mechanisch. Speichert die Informationen.",
                    "'Danke', sagt er. Aber seine Augen sind noch leer."
                ],
                "relationship_change": 2,
                "hoffnung_change": 5,
                "moral_change": 5
            },
            {
                "text": "Geh vorbei - jeder muss seinen eigenen Weg finden",
                "response": [
                    "Du gehst weiter. Jeder kämpft seine eigenen Kämpfe.",
                    "Du hast genug eigene Probleme.",
                    "",
                    "Aber nachts hörst du ihn weinen. Irgendwo in der Dunkelheit.",
                    "Und ein Teil von dir stirbt mit ihm."
                ],
                "relationship_change": 0,
                "hoffnung_change": -15,
                "moral_change": -20,
                "würde_change": -10
            }
        ]
    )
}


def get_dialogue(dialogue_id: str) -> Optional[Dialogue]:
    """Holt einen Dialog"""
    return DIALOGUES.get(dialogue_id)


def process_choice(choice_id: str, option_index: int, player) -> Dict:
    """Verarbeitet eine Dialog-Wahl"""
    dialogue = get_dialogue(choice_id)
    if not dialogue or option_index >= len(dialogue.options):
        return {"error": "Invalid choice"}

    option = dialogue.options[option_index]

    # Aktualisiere Player-Status
    if "hoffnung_change" in option:
        player.update_emotion("choice", option["hoffnung_change"])

    if "würde_change" in option:
        player.würde = max(0, min(100, player.würde + option["würde_change"]))

    if "gesundheit_change" in option:
        player.gesundheit = max(0, min(100, player.gesundheit + option["gesundheit_change"]))

    if "moral_change" in option:
        player.make_moral_choice(option["moral_change"])

    # Aktualisiere NPC-Beziehung
    if "relationship_change" in option:
        char_manager = get_character_manager()
        char_manager.update_relationship(dialogue.npc_id, option["relationship_change"])

    # Setze spezielle Flags
    if "special_flag" in option:
        player.story_flags.add(option["special_flag"])

    if "unlock" in option:
        player.story_flags.add(option["unlock"])

    return {
        "dialogue_id": choice_id,
        "option_chosen": option_index,
        "response": option["response"],
        "npc_id": dialogue.npc_id,
        "effects": {
            "hoffnung": option.get("hoffnung_change", 0),
            "würde": option.get("würde_change", 0),
            "gesundheit": option.get("gesundheit_change", 0),
            "moral": option.get("moral_change", 0),
            "relationship": option.get("relationship_change", 0)
        },
        "unlocked": option.get("unlock"),
        "special_flag": option.get("special_flag")
    }


def get_available_dialogues(player, npc_id: str) -> List[str]:
    """Gibt verfügbare Dialoge für einen NPC zurück"""
    available = []

    for dialogue_id, dialogue in DIALOGUES.items():
        if dialogue.npc_id != npc_id:
            continue

        # Prüfe ob Dialog verfügbar ist basierend auf Bedingungen
        if dialogue.trigger_condition == "first_encounter":
            if npc_id not in player.story_flags:
                available.append(dialogue_id)

        elif dialogue.trigger_condition == "friend_level":
            char_manager = get_character_manager()
            npc = char_manager.get_npc(npc_id)
            if npc and npc.trust >= 40:
                available.append(dialogue_id)

        else:
            available.append(dialogue_id)

    return available
