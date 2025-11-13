"""
Story-Events für Pfandtycoon
Emotionale Ereignisse die während des Spiels passieren
"""

import random
from typing import Dict, Optional, List

try:
    from .story_engine import EmotionalState, StoryPhase
except ImportError:
    from story_engine import EmotionalState, StoryPhase


class StoryEvent:
    """Ein Story-Event mit emotionalem Inhalt"""

    def __init__(self, event_id: str, titel: str, text: List[str],
                 emotion: EmotionalState, hoffnung_änderung: int = 0,
                 würde_änderung: int = 0, choices: Optional[List[Dict]] = None):
        self.event_id = event_id
        self.titel = titel
        self.text = text
        self.emotion = emotion
        self.hoffnung_änderung = hoffnung_änderung
        self.würde_änderung = würde_änderung
        self.choices = choices or []

    def to_dict(self) -> Dict:
        return {
            "event_id": self.event_id,
            "titel": self.titel,
            "text": self.text,
            "emotion": self.emotion.value,
            "hoffnung_änderung": self.hoffnung_änderung,
            "würde_änderung": self.würde_änderung,
            "choices": self.choices
        }


# Definierte Story-Events
STORY_EVENTS = {
    "erster_tag": StoryEvent(
        event_id="erster_tag",
        titel="Der erste Tag",
        text=[
            "Die Sonne geht auf über der Stadt. Menschen strömen zur Arbeit.",
            "Sie eilen an dir vorbei, ohne dich zu sehen. Du bist unsichtbar geworden.",
            "",
            "Ein Mann im Anzug telefoniert laut. 'Ja, das Meeting um 10 Uhr...'",
            "Das warst du. Vor sechs Monaten. In einem anderen Leben.",
            "",
            "Dein Magen knurrt. Die letzte richtige Mahlzeit ist zwei Tage her.",
            "Aber zuerst: Überleben. Das bedeutet Geld. Das bedeutet Pfandflaschen.",
            "",
            "Du siehst die erste Flasche neben einem Mülleimer liegen.",
            "Der Moment der Wahrheit. Wenn du sie aufhebst, gibt es kein Zurück mehr.",
            "Dann bist du wirklich... einer von denen."
        ],
        emotion=EmotionalState.VERZWEIFELT,
        hoffnung_änderung=-5,
        würde_änderung=-10
    ),

    "erste_flasche": StoryEvent(
        event_id="erste_flasche",
        titel="Die erste Flasche",
        text=[
            "Du hebst die Flasche auf. Deine Hand zittert.",
            "Ein junges Paar läuft vorbei. Das Mädchen schaut zu dir, dann schnell weg.",
            "Du siehst Mitleid in ihren Augen. Oder ist es Abscheu?",
            "",
            "25 Cent. Diese Flasche ist 25 Cent wert.",
            "Vor einem Jahr hättest du so viel in einer Sekunde verdient.",
            "Jetzt ist es der Unterschied zwischen Hunger und... weniger Hunger.",
            "",
            "Du steckst die Flasche in deine Plastiktüte.",
            "Das Geräusch wird dich von nun an begleiten. Klirrendes Glas. Die Musik der Straße."
        ],
        emotion=EmotionalState.VERZWEIFELT,
        hoffnung_änderung=5,
        würde_änderung=-5
    ),

    "alte_freundin_begegnung": StoryEvent(
        event_id="alte_freundin_begegnung",
        titel="Eine Begegnung",
        text=[
            "Sie kommt aus dem Café. Sarah. Deine ehemalige Kollegin.",
            "Für einen Moment erstarrt die Zeit. Eure Blicke treffen sich.",
            "",
            "Du siehst das Erkennen in ihren Augen. Dann das Entsetzen.",
            "'Max? Mein Gott... Max, bist du das?'",
            "",
            "Du willst etwas sagen, aber die Worte bleiben stecken.",
            "Was sollst du auch sagen? 'Hallo Sarah, wie läuft das Projekt?'",
            "",
            "Sie greift in ihre Tasche. Holt einen 20-Euro-Schein heraus.",
            "'Hier... ich... es tut mir leid. Ich wusste nicht...'",
            "",
            "Die Tränen in ihren Augen sind echt. Aber sie machen es nicht besser.",
            "Sie machen es schlimmer."
        ],
        emotion=EmotionalState.HOFFNUNGSLOS,
        hoffnung_änderung=-10,
        würde_änderung=-15,
        choices=[
            {
                "text": "Nimm das Geld an",
                "moral": -5,
                "hoffnung": 5,
                "würde": -10,
                "response": "Du nimmst das Geld. Sarahs Erleichterung ist spürbar. "
                           "Sie will helfen, aber sie will auch weg. Schnell. "
                           "Das Geld brennt in deiner Hand wie ein Brandmal der Schande."
            },
            {
                "text": "Lehne ab und geh",
                "moral": 5,
                "hoffnung": -5,
                "würde": 10,
                "response": "Du schüttelst den Kopf. 'Ich brauche kein Mitleid.' "
                           "Deine Stimme ist rauer als du dachtest. Sarah steht da, hilflos. "
                           "Du drehst dich um und gehst. Dein Magen knurrt, aber dein Stolz ist intakt. "
                           "Wenigstens das."
            },
            {
                "text": "Erzähle ihr deine Geschichte",
                "moral": 0,
                "hoffnung": 10,
                "würde": 5,
                "response": "Die Worte sprudeln heraus. Der Burnout. Die Kündigung. Anna. Die Kinder. "
                           "Sarah hört zu. Wirklich zu. Sie weint mit dir. "
                           "'Ich hatte keine Ahnung, Max. Niemand hat etwas gesagt.' "
                           "Für einen Moment bist du wieder ein Mensch. Keine Nummer. Kein Obdachloser. "
                           "Einfach Max."
            }
        ]
    ),

    "familie_gesehen": StoryEvent(
        event_id="familie_gesehen",
        titel="Das, was einmal war",
        text=[
            "Du siehst sie von weitem. Anna und die Kinder. Im Park.",
            "Sophie hat ihre Haare länger. Leon trägt eine neue Brille.",
            "Sie lachen. Über etwas, das ein Mann neben ihnen sagt.",
            "",
            "Ein großer Mann mit freundlichem Gesicht. Er legt den Arm um Annas Schulter.",
            "Sie lehnt sich an ihn. So wie sie sich früher an dich gelehnt hat.",
            "",
            "Leon rennt zum Spielplatz. 'Papa, schau!' ruft er.",
            "Der Mann folgt ihm. Papa.",
            "",
            "Das Wort trifft dich wie ein Schlag in die Magengrube.",
            "Du bist nicht mehr Papa. Du bist der Mann, der Pfandflaschen sammelt.",
            "Der Mann, der es nicht geschafft hat.",
            "",
            "Sophie schaut in deine Richtung. Für einen Herzschlag glaubst du, sie hat dich gesehen.",
            "Aber dann dreht sie sich um und läuft zu den anderen.",
            "",
            "Du gehst in die andere Richtung. Schnell. Bevor die Tränen kommen."
        ],
        emotion=EmotionalState.VERZWEIFELT,
        hoffnung_änderung=-20,
        würde_änderung=0
    ),

    "obdachloser_freund": StoryEvent(
        event_id="obdachloser_freund",
        titel="Thomas",
        text=[
            "Der alte Mann sitzt an 'deiner' Ecke. Graue Haare, ein wettergegerbtes Gesicht.",
            "'Entschuldigung, ist hier noch Platz?' fragst du.",
            "Er lacht. 'Auf der Straße ist immer Platz, Junge. Zu viel Platz.'",
            "",
            "Sein Name ist Thomas. Er lebt seit 15 Jahren auf der Straße.",
            "'Früher war ich Lehrer', erzählt er. 'Musik. Hab Kindern beigebracht, Geige zu spielen.'",
            "",
            "'Was ist passiert?' fragst du, obwohl du die Frage hasst, wenn sie dir gestellt wird.",
            "'Alkohol. Scheidung. Depression. Die übliche Geschichte.' Er zuckt mit den Schultern.",
            "'Irgendwann war ich zu tief drin. Konnte nicht mehr raus.'",
            "",
            "Er schaut dich an. 'Du bist neu hier. Das sieht man.'",
            "'Wie lange?'",
            "'Drei Wochen.'",
            "'Dann hast du noch eine Chance. Geh nicht so tief wie ich.'",
            "",
            "Er holt eine halbe Flasche Wodka hervor. 'Willst du?'",
            "Die Versuchung ist real. Das Vergessen. Das Nichts."
        ],
        emotion=EmotionalState.NIEDERGESCHLAGEN,
        hoffnung_änderung=0,
        würde_änderung=0,
        choices=[
            {
                "text": "Trinke mit ihm",
                "moral": -10,
                "hoffnung": -15,
                "würde": -10,
                "gesundheit": -10,
                "response": "Der Wodka brennt. Aber dann kommt die Wärme. Das Vergessen. "
                           "Für ein paar Stunden bist du nicht Max, der Versager. "
                           "Du bist niemand. Und das ist okay. Thomas nickt verständnisvoll. "
                           "'Willkommen im Club, Bruder.'"
            },
            {
                "text": "Lehne ab",
                "moral": 5,
                "hoffnung": 10,
                "würde": 10,
                "response": "Du schüttelst den Kopf. 'Danke, aber nein.' "
                           "Thomas lächelt traurig. 'Gut. Sehr gut. Bleib stark, Junge.' "
                           "Er trinkt alleine. Du bleibst bei ihm, aber nüchtern. "
                           "Manchmal ist Gesellschaft genug."
            },
            {
                "text": "Biete an zu reden statt zu trinken",
                "moral": 15,
                "hoffnung": 15,
                "würde": 5,
                "response": "'Lass uns einfach reden', sagst du. Thomas schaut überrascht. "
                           "Dann lacht er. Ein echtes Lachen. 'Weißt du, wann ich das letzte Mal "
                           "einfach nur geredet habe? Nicht gebettelt, nicht geflucht, einfach geredet?' "
                           "Er steckt die Flasche weg. Ihr redet bis zum Sonnenuntergang. "
                           "Über Musik. Über das Leben. Über Hoffnung. "
                           "Du hast einen Freund gefunden."
            }
        ]
    ),

    "kind_in_not": StoryEvent(
        event_id="kind_in_not",
        titel="Ein verlorenes Kind",
        text=[
            "Das kleine Mädchen steht weinend am Bahnhof. Vielleicht 5 Jahre alt.",
            "'Mama!' schluchzt sie. 'Ich finde Mama nicht!'",
            "",
            "Die Menschen laufen vorbei. Zu beschäftigt. Zu eilig.",
            "Ein Obdachloser, der sich einem Kind nähert. Die Menschen sehen nur das.",
            "",
            "Aber das Kind weint. Und du warst mal Vater.",
            "Du BIST noch Vater. Auch wenn deine Kinder dich nicht mehr sehen wollen."
        ],
        emotion=EmotionalState.NEUTRAL,
        hoffnung_änderung=0,
        würde_änderung=0,
        choices=[
            {
                "text": "Hilf dem Kind, die Mutter zu finden",
                "moral": 20,
                "hoffnung": 20,
                "würde": 15,
                "response": "Du gehst zu ihr. Kniend, nicht bedrohlich. 'Hey, alles wird gut. "
                           "Wo hast du Mama zuletzt gesehen?' "
                           "Sie schnieft. Zeigt Richtung Café. Ihr geht zusammen. "
                           "Die Mutter rennt auf euch zu, Tränen der Erleichterung. "
                           "'Danke! Danke!' Sie drückt dir einen Schein in die Hand. "
                           "Aber das ist nicht wichtig. Das Lächeln des Kindes ist wichtig. "
                           "Du bist wieder jemand, der helfen kann. Du bist wieder ein Mensch."
            },
            {
                "text": "Rufe die Polizei",
                "moral": 10,
                "hoffnung": 5,
                "würde": 10,
                "response": "Du rufst die Polizei. Sie kommen schnell. Das Kind wird versorgt. "
                           "Die Beamten schauen dich misstrauisch an. 'Waren Sie das ganze Zeit hier?' "
                           "Du nickst. Sie notieren deinen Namen. Behandeln dich wie einen Verdächtigen. "
                           "Aber das Kind ist sicher. Das ist alles, was zählt."
            },
            {
                "text": "Geh weiter",
                "moral": -15,
                "hoffnung": -10,
                "würde": -20,
                "response": "Du gehst weiter. Es ist nicht dein Problem. Du hast eigene Probleme. "
                           "Aber die ganze Nacht hörst du ihr Weinen. In deinen Träumen und beim Aufwachen. "
                           "Du hast wieder jemanden im Stich gelassen. Wie Anna. Wie deine Kinder. "
                           "Ein Stück von dir stirbt."
            }
        ]
    ),

    "alte_arbeit": StoryEvent(
        event_id="alte_arbeit",
        titel="Vor den alten Toren",
        text=[
            "Deine Route führt dich heute an deinem alten Bürogebäude vorbei.",
            "Das Schild glänzt in der Sonne. 'TechVision Solutions GmbH'",
            "",
            "Dein altes Leben. Durch diese Türen bist du 8 Jahre lang gegangen.",
            "Meetings. Präsentationen. Deadlines. Stress.",
            "",
            "Du siehst Marcus durch die Glastür. Dein ehemaliger Team-Lead.",
            "Er trinkt Kaffee. Lacht mit jemandem. Das Leben geht weiter.",
            "Als hättest du nie existiert.",
            "",
            "Vor dem Eingang liegt eine leere Mate-Flasche. Die Sorte, die du immer getrunken hast.",
            "'Club Mate. Brause für Programmierer.' Wie oft hast du das gesagt?",
            "",
            "Die Ironie schmerzt."
        ],
        emotion=EmotionalState.NIEDERGESCHLAGEN,
        hoffnung_änderung=-5,
        würde_änderung=-10
    ),

    "geschenk_empfangen": StoryEvent(
        event_id="geschenk_empfangen",
        titel="Ein Akt der Güte",
        text=[
            "Die alte Dame kommt jeden Donnerstag vorbei.",
            "Sie spricht nicht viel. Gibt dir einfach ein Paket.",
            "",
            "Heute ist es eine Thermoskanne mit Suppe. Noch warm.",
            "'Mein Sohn war auch mal auf der Straße', sagt sie leise.",
            "'Er hat es geschafft. Zurück ins Leben.'",
            "",
            "Sie schaut dich an. 'Sie können es auch schaffen. Ich glaube an Sie.'",
            "",
            "Dann geht sie. Ohne zu warten. Ohne etwas zu erwarten.",
            "Die Suppe schmeckt nach Hoffnung. Und Menschlichkeit."
        ],
        emotion=EmotionalState.HOFFNUNGSVOLL,
        hoffnung_änderung=15,
        würde_änderung=10
    ),

    "diebstahl": StoryEvent(
        event_id="diebstahl",
        titel="Verlust",
        text=[
            "Du wachst auf. Etwas ist anders.",
            "Deine Tasche. Deine Tasche ist weg.",
            "",
            "Alles, was du besitzt. Die gesammelten Flaschen. Das bisschen Geld.",
            "Das Foto deiner Kinder. Das Letzte, was du hattest.",
            "",
            "Ein anderer Obdachloser. In der Nacht. Du hast nicht mal sein Gesicht gesehen.",
            "Auf der Straße gibt es keine Ehre. Nur Überleben.",
            "",
            "Du sitzt da. Leer. Innerlich und äußerlich.",
            "Wie viel kann ein Mensch verlieren, bevor nichts mehr übrig ist?"
        ],
        emotion=EmotionalState.VERZWEIFELT,
        hoffnung_änderung=-25,
        würde_änderung=-10
    ),

    "brief_von_sophie": StoryEvent(
        event_id="brief_von_sophie",
        titel="Eine Nachricht aus der Vergangenheit",
        text=[
            "Thomas gibt dir einen Brief. 'Jemand hat nach dir gefragt. Hat das hier gelassen.'",
            "",
            "Der Umschlag ist rosa. Mit Aufklebern. Sophies Handschrift.",
            "Deine Hände zittern, als du ihn öffnest.",
            "",
            "'Lieber Papa,",
            "Mama sagt, ich soll dir nicht schreiben. Aber ich vermisse dich.",
            "Warum kommst du nicht mehr? Leon fragt jeden Tag nach dir.",
            "Ich habe in der Schule ein A in Mathe bekommen. Du hättest stolz auf mich sein können.",
            "Ich weiß, du bist krank. Mama sagt, du brauchst Zeit.",
            "Aber Zeit wofür? Zeit, uns zu vergessen?",
            "Ich liebe dich immer noch, Papa. Auch wenn du weg bist.",
            "Deine Sophie'",
            "",
            "Die Tränen kommen. Endlich. Nach Wochen der Taubheit.",
            "Sie denkt, du bist krank. Nicht obdachlos. Anna hat gelogen, um sie zu schützen.",
            "",
            "Vielleicht ist das besser. Vielleicht ist es schlimmer.",
            "Du weißt es nicht mehr."
        ],
        emotion=EmotionalState.VERZWEIFELT,
        hoffnung_änderung=10,
        würde_änderung=0,
        choices=[
            {
                "text": "Bewahre den Brief auf",
                "moral": 0,
                "hoffnung": 10,
                "würde": 5,
                "response": "Du faltest den Brief sorgfältig zusammen. Er wird dein größter Schatz. "
                           "Dein Grund weiterzumachen. Sophie hat dich nicht vergessen. "
                           "Das bedeutet, es ist noch nicht vorbei."
            },
            {
                "text": "Schreibe zurück",
                "moral": 10,
                "hoffnung": 20,
                "würde": -5,
                "response": "Mit zittriger Hand schreibst du. 'Liebe Sophie, Papa hat dich nie vergessen. "
                           "Nie. Ich bin stolz auf dich. Immer...' "
                           "Du gibst Thomas den Brief. 'Kannst du...?' Er nickt. "
                           "Du weißt nicht, ob sie ihn je bekommt. Aber du hast es versucht."
            },
            {
                "text": "Zerreiße den Brief",
                "moral": -10,
                "hoffnung": -20,
                "würde": -15,
                "response": "Du zerreißt den Brief. Kleine Stücke. Konfetti der Vergangenheit. "
                           "'Sie ist besser dran ohne mich', flüsterst du. "
                           "Thomas schaut dich an, sagt aber nichts. "
                           "Nachts sammelst du die Teile wieder ein. Versuchst sie zusammenzusetzen. "
                           "Aber manche Dinge kann man nicht reparieren."
            }
        ]
    )
}


# Zufällige kleine Events
RANDOM_EVENTS = {
    StoryPhase.ABSTIEG: [
        {
            "titel": "Blicke",
            "text": ["Eine Gruppe Jugendlicher zeigt auf dich und lacht. "
                     "Du hörst 'Penner' und Gekicher. "
                     "Du warst mal in ihrem Alter. Voller Zukunft."],
            "hoffnung_änderung": -3
        },
        {
            "titel": "Regen",
            "text": ["Es fängt an zu regnen. Du hast keinen Schutz. "
                     "Die Kälte kriecht in deine Knochen. "
                     "Die Menschen eilen mit Schirmen vorbei. Du wirst nass."],
            "hoffnung_änderung": -5
        },
        {
            "titel": "Freundlichkeit",
            "text": ["Ein Mädchen, vielleicht 8 Jahre alt, gibt dir ihr halbes Sandwich. "
                     "'Mama sagt, teilen ist wichtig.' "
                     "Ihre Unschuld bricht dir fast das Herz."],
            "hoffnung_änderung": 10
        }
    ],
    StoryPhase.ÜBERLEBEN: [
        {
            "titel": "Routine",
            "text": ["Du kennst jetzt die besten Stellen für Flaschen. "
                     "Die Zeiten, wann die Mülltonnen geleert werden. "
                     "Du wirst ein Experte im Überleben. Ist das gut?"],
            "hoffnung_änderung": 0
        },
        {
            "titel": "Konkurrenz",
            "text": ["Ein anderer Sammler behauptet, das ist sein Revier. "
                     "Ihr streitet. Fast kommt es zur Gewalt. "
                     "Dann geht ihr beide. Zu müde zum Kämpfen."],
            "hoffnung_änderung": -5
        }
    ],
    StoryPhase.ERKENNTNIS: [
        {
            "titel": "Gemeinschaft",
            "text": ["Die 'Straßenfamilie' teilt Essen heute Abend. "
                     "Jeder gibt, was er hat. Nicht viel, aber genug. "
                     "Vielleicht bist du doch nicht allein."],
            "hoffnung_änderung": 15
        }
    ],
    StoryPhase.WENDEPUNKT: [
        {
            "titel": "Möglichkeit",
            "text": ["Du siehst eine Stellenanzeige. 'Hilfskraft gesucht. Auch Quereinsteiger.' "
                     "Dein Herz klopft. Könntest du? Solltest du? "
                     "Der erste Schritt zurück ist der schwerste."],
            "hoffnung_änderung": 10
        }
    ],
    StoryPhase.AUFSTIEG: [
        {
            "titel": "Fortschritt",
            "text": ["Du hast genug Geld für neue Kleidung. Gebraucht, aber sauber. "
                     "Im Spiegelfenster siehst du jemanden, der fast wie ein Mensch aussieht."],
            "hoffnung_änderung": 15
        }
    ]
}


def get_story_event(event_id: str, player) -> Dict:
    """Holt ein spezifisches Story-Event"""
    if event_id not in STORY_EVENTS:
        return None

    event = STORY_EVENTS[event_id]

    # Aktualisiere Player-Status
    player.update_emotion(event.titel, event.hoffnung_änderung)
    player.würde = max(0, min(100, player.würde + event.würde_änderung))

    # Füge Gedanken hinzu
    player.add_gedanke(f"Event: {event.titel}", event.emotion)

    return event.to_dict()


def get_random_event_for_phase(phase: StoryPhase, player) -> Optional[Dict]:
    """Holt ein zufälliges Event für die aktuelle Phase"""
    if phase not in RANDOM_EVENTS:
        return None

    events = RANDOM_EVENTS[phase]
    if not events:
        return None

    event_data = random.choice(events)

    # Aktualisiere Player-Status
    player.update_emotion(event_data["titel"], event_data.get("hoffnung_änderung", 0))

    return {
        "event_id": f"random_{phase.value}",
        "titel": event_data["titel"],
        "text": event_data["text"],
        "emotion": player.emotional_state.value,
        "hoffnung_änderung": event_data.get("hoffnung_änderung", 0),
        "choices": []
    }


def trigger_event_by_condition(player, geld: float, flaschen: int,
                               day: int) -> Optional[Dict]:
    """Triggert Events basierend auf Spielzustand"""
    # Spezielle Bedingungen für bestimmte Events
    if day == 10 and geld < 20:
        return get_story_event("diebstahl", player)

    if day == 14 and player.hoffnung > 40:
        return get_story_event("geschenk_empfangen", player)

    if day == 20 and 'brief_gelesen' not in player.story_flags:
        player.story_flags.add('brief_gelesen')
        return get_story_event("brief_von_sophie", player)

    if flaschen > 50 and 'alte_arbeit_besucht' not in player.story_flags:
        player.story_flags.add('alte_arbeit_besucht')
        return get_story_event("alte_arbeit", player)

    return None
