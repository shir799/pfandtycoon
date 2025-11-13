"""
Multiple Endings für Pfandtycoon
Verschiedene Enden basierend auf Spieler-Entscheidungen und Status
"""

from typing import Dict, Optional

try:
    from .story_engine import MoralAlignment, EmotionalState
except ImportError:
    from story_engine import MoralAlignment, EmotionalState


class Ending:
    """Ein mögliches Ende der Geschichte"""

    def __init__(self, ending_id: str, titel: str, kategorie: str,
                 bedingungen: Dict, text: list, epilog: list):
        self.ending_id = ending_id
        self.titel = titel
        self.kategorie = kategorie  # Gut, Neutral, Schlecht, Spezial
        self.bedingungen = bedingungen
        self.text = text
        self.epilog = epilog

    def to_dict(self) -> Dict:
        return {
            "ending_id": self.ending_id,
            "titel": self.titel,
            "kategorie": self.kategorie,
            "text": self.text,
            "epilog": self.epilog
        }


# Definierte Endings
ENDINGS = {
    # GUTE ENDINGS
    "redemption_family": Ending(
        ending_id="redemption_family",
        titel="Zurück nach Hause",
        kategorie="gut",
        bedingungen={
            "geld": 1000,
            "hoffnung": 70,
            "moral_alignment": MoralAlignment.ALTRUISTISCH,
            "flags_required": ["sarah_job_path", "truth_to_sophie"]
        },
        text=[
            "--- SECHS MONATE SPÄTER ---",
            "",
            "Die Wohnung ist klein. Aber sie ist dein.",
            "Ein Zimmer. Eine Küche. Ein Bad. Ein Bett.",
            "Nach Monaten auf der Parkbank fühlt es sich an wie ein Palast.",
            "",
            "Der Job bei TechVision ist nicht deine alte Position.",
            "Du bist Junior Developer. Wieder am Anfang.",
            "Aber Sarah hatte recht: Sie brauchen gute Leute.",
            "Und du bist gut. Das hattest du nur vergessen.",
            "",
            "*KLOPF KLOPF*",
            "",
            "Dein Herz klopft. Du weißt, wer es ist.",
            "Du hast drei Wochen darauf gewartet. Drei Wochen voller Angst und Hoffnung.",
            "",
            "Du öffnest die Tür.",
            "",
            "Anna steht da. Und Sophie. Und Leon.",
            "'Papa!' Leon rennt auf dich zu. Umarmt dich so fest, dass es wehtut.",
            "Sophie zögert. Aber dann kommt sie auch.",
            "",
            "'Du hast es geschafft', flüstert sie. 'Du bist zurückgekommen.'",
            "'Ich habe es versprochen', sagst du. Tränen strömen über dein Gesicht.",
            "",
            "Anna lächelt. Vorsichtig. 'Das hier bedeutet nicht...'",
            "'Ich weiß', unterbrichst du. 'Wir sind keine Familie mehr. Nicht so wie früher.'",
            "'Aber vielleicht können wir etwas Neues sein.'",
            "",
            "Sie nickt. 'Vielleicht. Eines Tages.'",
            "",
            "Es ist kein Hollywood-Ende. Es ist nicht perfekt.",
            "Aber es ist real. Und es ist deins.",
            "",
            "Die Narben bleiben. Die Erinnerungen bleiben.",
            "Aber du hast überlebt. Du hast gekämpft. Du hast gewonnen.",
            "",
            "Nicht gegen die Straße. Gegen dich selbst."
        ],
        epilog=[
            "Max Müller arbeitete drei Jahre bei TechVision.",
            "Er wurde Senior Developer. Dann Team Lead.",
            "",
            "Seine Beziehung zu Anna blieb kompliziert. Sie heirateten nicht wieder.",
            "Aber sie wurden Freunde. Gute Freunde.",
            "",
            "Sophie und Leon verbrachten jedes zweite Wochenende bei ihm.",
            "Langsam, vorsichtig, heilten die Wunden.",
            "",
            "Max gründete eine Stiftung: 'Zweite Chancen e.V.'",
            "Für Menschen auf der Straße. Für Menschen wie er.",
            "",
            "Thomas bekam eine Wohnung durch die Stiftung.",
            "Er starb zwei Jahre später. Friedlich. Im eigenen Bett.",
            "Max hielt seine Hand bis zum Ende.",
            "",
            "Das Leben war nicht perfekt.",
            "Aber es war lebenswert.",
            "",
            "Und manchmal ist das genug.",
            "",
            "=== ENDE: Erlösung ==="
        ]
    ),

    "new_beginning": Ending(
        ending_id="new_beginning",
        titel="Ein neuer Anfang",
        kategorie="gut",
        bedingungen={
            "geld": 800,
            "hoffnung": 60,
            "moral_alignment": MoralAlignment.NEUTRAL,
            "flags_required": ["recovery_path"]
        },
        text=[
            "--- VIER MONATE SPÄTER ---",
            "",
            "Die Obdachlosenunterkunft ist nicht schön.",
            "Aber sie ist warm. Und sicher.",
            "",
            "Lena hat dir geholfen mit dem Papierkram. Behörden. Ämter. Formulare.",
            "Die Bürokratie des Wiederaufstiegs ist fast so hart wie das Leben auf der Straße.",
            "Fast.",
            "",
            "Du hast einen Job gefunden. Lagerhelfer. Mindestlohn.",
            "Es ist nicht viel. Aber es ist ehrliche Arbeit.",
            "Deine Hände tun weh am Ende des Tages. Aber dein Herz ist leichter.",
            "",
            "Die Therapie hilft. Langsam. Ein Schritt nach dem anderen.",
            "'Depression ist keine Schwäche', sagt der Therapeut.",
            "'Es ist eine Krankheit. Und Krankheiten kann man behandeln.'",
            "",
            "Du denkst noch oft an Sophie und Leon.",
            "Anna hat auf deinen letzten Brief geantwortet.",
            "'Die Kinder brauchen Zeit. Ich auch. Aber wir geben dich nicht auf.'",
            "",
            "Es ist keine Versöhnung. Noch nicht.",
            "Aber es ist ein Anfang.",
            "",
            "Thomas besucht dich manchmal. Nüchtern, zwei Tage die Woche.",
            "Die anderen Tage kämpft er noch.",
            "'Du hast es raus geschafft', sagt er. 'Das gibt mir Hoffnung.'",
            "",
            "Der Weg ist lang. Und nicht immer gerade.",
            "Aber du gehst ihn. Einen Schritt nach dem anderen.",
            "",
            "Das ist genug."
        ],
        epilog=[
            "Max arbeitete sich hoch. Langsam, aber stetig.",
            "Nach einem Jahr hatte er eine eigene kleine Wohnung.",
            "Nach zwei Jahren sah er seine Kinder wieder. Kontrolliert, aber hoffnungsvoll.",
            "",
            "Er wurde Mentor in Lenas Organisation.",
            "Half anderen Menschen, den Weg zu finden, den er gefunden hatte.",
            "",
            "Sein altes Leben bekam er nie zurück.",
            "Aber er baute ein neues auf.",
            "Ein ehrlicheres. Ein echtes.",
            "",
            "=== ENDE: Neuanfang ==="
        ]
    ),

    "street_helper": Ending(
        ending_id="street_helper",
        titel="Der Engel der Straße",
        kategorie="gut",
        bedingungen={
            "geld": 500,
            "hoffnung": 50,
            "moral_alignment": MoralAlignment.ALTRUISTISCH,
            "flags_required": ["jonas_friendship", "thomas_promise"]
        },
        text=[
            "--- EIN JAHR SPÄTER ---",
            "",
            "Du bist noch auf der Straße.",
            "Aber du bist nicht mehr allein.",
            "",
            "Irgendwann hast du aufgehört, nur für dich zu sammeln.",
            "Jonas brauchte Hilfe. Dann kam Maria, die neue. Dann Pavel.",
            "Eine Familie. Nicht geboren, sondern geschmiedet durch Not.",
            "",
            "Pastor Michael bot dir einen Job an.",
            "'Streetworker. Du kennst die Straße. Du kennst die Menschen.'",
            "Das Gehalt ist minimal. Aber es reicht.",
            "",
            "Du lebst noch in der Unterkunft. Könntest dir was Besseres leisten.",
            "Aber hier werden die Menschen gebracht, die du retten willst.",
            "",
            "Sophie's Briefe kommen jetzt regelmäßig.",
            "'Mama sagt, du hilfst Menschen. Das macht mich stolz, Papa.'",
            "",
            "Anna bleibt distanziert. Leon versteht es nicht ganz.",
            "Aber Sophie... Sophie versteht.",
            "",
            "Thomas ist vor drei Monaten gestorben.",
            "Du warst bei ihm. Er war nicht allein.",
            "'Pass auf die anderen auf', waren seine letzten Worte.",
            "",
            "Du hast es versprochen. Und du hältst dein Versprechen.",
            "",
            "Jeden Tag siehst du Gesichter wie deines damals.",
            "Verzweifelt. Verloren. Gebrochen.",
            "",
            "Und jeden Tag versuchst du, einem von ihnen zu zeigen:",
            "Es gibt Hoffnung. Es gibt einen Weg.",
            "",
            "Du bist der Beweis."
        ],
        epilog=[
            "Max wurde eine Legende auf den Straßen.",
            "'Der Typ, der es nicht raus geschafft hat, aber allen anderen hilft.'",
            "",
            "Er rettete 47 Menschen in fünf Jahren.",
            "Nicht alle. Nicht genug. Aber 47 Leben, die eine zweite Chance bekamen.",
            "",
            "Sophie besuchte ihn jede Woche.",
            "Sie studierte später Sozialarbeit. 'Wegen dir, Papa.'",
            "",
            "Max bekam seine Familie nicht zurück.",
            "Aber er fand eine neue. Eine größere.",
            "",
            "Er starb mit 58. Herzinfarkt. Auf der Straße.",
            "500 Menschen kamen zur Beerdigung.",
            "Obdachlose. Gerettete. Freunde.",
            "",
            "Auf seinem Grabstein steht:",
            "'Er fiel. Er stand wieder auf. Er half anderen aufzustehen.'",
            "",
            "=== ENDE: Der Engel der Straße ==="
        ]
    ),

    # NEUTRALE ENDINGS
    "survivor": Ending(
        ending_id="survivor",
        titel="Überlebender",
        kategorie="neutral",
        bedingungen={
            "geld": 300,
            "hoffnung": 30,
            "tage": 100
        },
        text=[
            "--- ZWEI JAHRE SPÄTER ---",
            "",
            "Du lebst noch. Das ist schon etwas.",
            "",
            "Die Straße ist dein Zuhause geworden. Nicht aus Wahl, aber aus Gewohnheit.",
            "Du kennst jeden Winkel. Jede Mülltonne. Jede Essensausgabe.",
            "",
            "Thomas ist weg. Gestorben letzten Winter. Du hast ihn gefunden.",
            "Jonas ist auch weg. Einfach verschwunden. Zurück zur Familie, hoffst du.",
            "",
            "Neue Gesichter kommen. Bleiben. Gehen.",
            "Die Straße ist ein sich drehendes Rad. Du drehst dich mit.",
            "",
            "Manchmal siehst du Sophie und Leon von weitem.",
            "Sie sind größer jetzt. Älter. Fremde mit vertrauten Gesichtern.",
            "Du gehst in die andere Richtung. Immer.",
            "",
            "Maria kommt nicht mehr. Sie ist zu alt geworden.",
            "Aber manchmal kommt jemand anderer. 'Maria schickt mich', sagen sie.",
            "Die Güte überlebt. Auch wenn Menschen gehen.",
            "",
            "Du hast akzeptiert, was du bist.",
            "Nicht aufgegeben. Nur... akzeptiert.",
            "",
            "Das Leben geht weiter. Irgendwie.",
            "Eines Tages wirst du vielleicht wieder kämpfen.",
            "Aber heute? Heute überlebst du einfach.",
            "",
            "Und manchmal ist Überleben genug."
        ],
        epilog=[
            "Max blieb auf der Straße.",
            "Er wurde ein Gesicht in der Menge. Eine Statistik.",
            "",
            "Aber er lebte. Nach seiner Art.",
            "",
            "Niemand weiß, was aus ihm wurde.",
            "Die Straße gibt ihre Geschichten nicht preis.",
            "",
            "=== ENDE: Überleben ==="
        ]
    ),

    # SCHLECHTE ENDINGS
    "lost": Ending(
        ending_id="lost",
        titel="Verloren",
        kategorie="schlecht",
        bedingungen={
            "hoffnung": 10,
            "moral_alignment": MoralAlignment.EGOISTISCH,
            "flags_required": ["alcoholism_path"]
        },
        text=[
            "--- SECHS MONATE SPÄTER ---",
            "",
            "Die Flasche ist leer. Wieder.",
            "Du erinnerst dich nicht, wann du die erste geöffnet hast.",
            "Nach dem Diebstahl? Nach dem Brief von Sophie? Es verschwimmt alles.",
            "",
            "Thomas nickt verständnisvoll. Er trinkt mit dir.",
            "Zwei verlorene Seelen im Meer aus Glas und Verzweiflung.",
            "",
            "Die Namen verschwimmen. Sophie. Leon. Anna. Sarah.",
            "Gesichter aus einem anderen Leben. Einem Leben, das jemand anderem gehörte.",
            "",
            "Klaus nimmt deine Sammlung wieder. Du wehrst dich nicht mal mehr.",
            "Was bringt es? Morgen gibt es mehr Flaschen. Mehr Vergessen.",
            "",
            "Der Winter kommt. Du spürst die Kälte nicht mehr.",
            "Der Alkohol hält dich warm. Eine tödliche Umarmung.",
            "",
            "Eines Nachts wachst du nicht mehr auf.",
            "Thomas findet dich am Morgen. Friedlich, sagt er.",
            "",
            "Pastor Michael hält eine kleine Zeremonie.",
            "Fünf Menschen kommen. Maria weint.",
            "",
            "Sophie erfährt es drei Wochen später.",
            "Sie weint auch. Aber nicht aus Überraschung.",
            "Sie hat es kommen sehen. Irgendwie.",
            "",
            "'Er hat aufgegeben', sagt Anna.",
            "'Er hat gekämpft', sagt Sophie. 'Nur nicht hart genug.'",
            "",
            "Beide haben recht."
        ],
        epilog=[
            "Max Müller starb mit 43 Jahren.",
            "Tod durch Unterkühlung und Alkoholvergiftung.",
            "",
            "Seine Kinder erinnern sich an ihn.",
            "Sophie besucht sein Grab einmal im Jahr.",
            "",
            "Leon erinnert sich kaum. Nur Fragmente.",
            "Vielleicht ist das besser so.",
            "",
            "Die Straße nahm einen weiteren.",
            "Sie nimmt immer.",
            "",
            "=== ENDE: Verloren im Dunkel ==="
        ]
    ),

    "broken": Ending(
        ending_id="broken",
        titel="Zerbrochen",
        kategorie="schlecht",
        bedingungen={
            "hoffnung": 5,
            "würde": 10,
            "gesundheit": 20
        },
        text=[
            "--- UNBEKANNTE ZEIT SPÄTER ---",
            "",
            "Du weißt nicht mehr, welcher Tag es ist.",
            "Die Tage verschwimmen zu einem grauen Nebel aus Hunger und Müdigkeit.",
            "",
            "Die Stimmen in deinem Kopf sind lauter geworden.",
            "Anna. Sophie. Leon. Dein alter Chef. Sie alle sprechen zu dir.",
            "Vorwürfe. Anklagen. Wahrheiten, die wie Lügen klingen.",
            "",
            "Die anderen Obdachlosen meiden dich jetzt.",
            "'Der Verrückte', hörst du sie flüstern.",
            "Vielleicht haben sie recht.",
            "",
            "Du erinnerst dich nicht an dein altes Leben.",
            "War da überhaupt eins? Oder war alles nur ein Traum?",
            "Ein Traum von Wärme und Liebe und einem Zuhause.",
            "",
            "Die Realität ist kalt. Hart. Grau.",
            "Das ist alles, was es je gab. Alles, was es je geben wird.",
            "",
            "Eines Tages hörst du auf zu sammeln.",
            "Einfach... auf.",
            "",
            "Du sitzt auf deiner Bank und starrst ins Nichts.",
            "Die Menschen gehen vorbei. Gesichtslose Schatten.",
            "",
            "Irgendwann kommst du nicht mehr zurück zur Bank.",
            "Niemand bemerkt es.",
            "",
            "Die Straße verschluckt dich. Komplett.",
            "Als hättest du nie existiert."
        ],
        epilog=[
            "Max Müller wurde als vermisst gemeldet.",
            "Drei Jahre später für tot erklärt.",
            "",
            "Man fand nie einen Körper.",
            "Nur einen Namen in einer Akte.",
            "",
            "Sophie suchte jahrelang.",
            "Sie fand nichts.",
            "",
            "Manche Menschen verschwinden einfach.",
            "Die Straße nimmt sie.",
            "Und gibt sie nie zurück.",
            "",
            "=== ENDE: Verschollen ==="
        ]
    ),

    # SPEZIAL ENDINGS
    "sacrifice": Ending(
        ending_id="sacrifice",
        titel="Das ultimative Opfer",
        kategorie="spezial",
        bedingungen={
            "moral_alignment": MoralAlignment.ALTRUISTISCH,
            "flags_required": ["jonas_friendship", "saved_child"]
        },
        text=[
            "--- DER LETZTE TAG ---",
            "",
            "Das Feuer brach in der Unterkunft aus. Nachts. Schnell.",
            "Alter Elektro. Papierberge. Alles brennt innerhalb von Minuten.",
            "",
            "Die Menschen rennen. Schreien. Panik.",
            "",
            "Dann hörst du es. Ein Kind weint. Drinnen.",
            "Jonas' kleiner Bruder. Der kleine Tim.",
            "",
            "Die Feuerwehr ist unterwegs. Fünf Minuten, sagen sie.",
            "Das Kind hat keine fünf Minuten.",
            "",
            "Du rennst hinein. Ohne nachzudenken.",
            "Der Rauch brennt. Die Hitze ist unerträglich.",
            "",
            "Du findest ihn. Unter einem Tisch. Zusammengekauert.",
            "'Hab keine Angst', sagst du. Nimmst ihn auf den Arm.",
            "",
            "Der Weg zurück ist versperrt. Flammen überall.",
            "Das Fenster. Es muss das Fenster sein.",
            "",
            "Du wirfst deine Jacke über ihn. Schützt ihn mit deinem Körper.",
            "Rennst zum Fenster. Springst.",
            "",
            "Jonas fängt seinen Bruder auf. Tim lebt.",
            "",
            "Du nicht.",
            "",
            "Die Balken fielen. Das Feuer nahm dich.",
            "Aber Tim lebt. Das ist alles, was zählt.",
            "",
            "Sophie erfährt es am nächsten Tag.",
            "'Mein Papa war ein Held', sagt sie.",
            "Anna weint. Zum ersten Mal seit Jahren.",
            "",
            "'Er hat sein Leben gegeben', sagt Pastor Michael bei der Beerdigung.",
            "'Für ein Kind, das er kaum kannte. Das ist Liebe in ihrer reinsten Form.'",
            "",
            "500 Menschen kommen. Obdachlose. Gerettete. Fremde.",
            "Jeder mit einer Geschichte. Jeder berührt von dir.",
            "",
            "Du warst nicht perfekt. Aber am Ende warst du gut.",
            "Und das ist mehr als die meisten sagen können."
        ],
        epilog=[
            "Max Müller starb mit 42 Jahren.",
            "Als Held.",
            "",
            "Die Stadt benannte den Park nach ihm um.",
            "'Max-Müller-Park. Für den Mann, der sein Leben gab.'",
            "",
            "Sophie und Leon kamen jeden Sonntag.",
            "Brachten Blumen. Erzählten Geschichten.",
            "",
            "Tim wuchs auf. Wurde Feuerwehrmann.",
            "'Wegen des Mannes, der mich rettete', sagte er immer.",
            "",
            "Das Leben ist kurz. Das Erbe bleibt.",
            "",
            "Max' Erbe war Liebe.",
            "Bedingungslos. Selbstlos. Ewig.",
            "",
            "=== ENDE: Held ohne Umhang ==="
        ]
    ),

    "circle_complete": Ending(
        ending_id="circle_complete",
        titel="Der Kreis schließt sich",
        kategorie="spezial",
        bedingungen={
            "flags_required": ["became_mentor", "helped_10_people"]
        },
        text=[
            "--- ZEHN JAHRE SPÄTER ---",
            "",
            "Das Center trägt deinen Namen.",
            "'Max Müller Reintegrationszentrum'",
            "",
            "Du leitest es. Gemeinsam mit Lena. Und Sophie.",
            "Sophie. Deine Tochter. Sozialarbeiterin. Stolz erfüllt dich.",
            "",
            "'Wir haben einen neuen', sagt sie. 'Er erinnert mich an dich. Damals.'",
            "",
            "Du gehst zum Aufnahmeraum. Ein Mann, Anfang 40.",
            "Anzug, aber zerschlissen. Tasche mit Pfandflaschen.",
            "Die Augen leer. Hoffnungslos.",
            "",
            "Du kennst diesen Blick. Du hast ihn im Spiegel gesehen.",
            "",
            "'Hallo', sagst du. 'Ich bin Max. Ich war da, wo du jetzt bist.'",
            "",
            "Er schaut hoch. Ungläubig.",
            "'Du? Aber... du leitest das hier.'",
            "",
            "'Vor zehn Jahren saß ich auf einer Parkbank und sammelte Flaschen',",
            "sagst du. 'Ich hatte alles verloren. Familie. Job. Würde.'",
            "",
            "'Aber Menschen halfen mir. Gaben mir eine Chance.'",
            "'Jetzt gebe ich diese Chance weiter.'",
            "",
            "In seinen Augen flackert etwas. Klein. Zerbrechlich.",
            "Hoffnung.",
            "",
            "'Kann ich... kann ich wirklich...?'",
            "",
            "'Ja', sagst du. Und meinst es. 'Der Weg ist hart. Aber möglich.'",
            "'Ich bin der Beweis.'",
            "",
            "Anna kommt zum Abendessen. Mit ihrem Mann. Es ist okay.",
            "Leon bringt seine Verlobte mit. Sophie ist glücklich.",
            "",
            "Dein Leben ist nicht perfekt. Aber es ist gut.",
            "",
            "Du fielst. Tief. Dunkler als du dachtest möglich.",
            "Aber du standest auf. Langsam. Schmerzhaft. Aber du standest auf.",
            "",
            "Und jetzt hilfst du anderen aufzustehen.",
            "",
            "Der Kreis ist komplett."
        ],
        epilog=[
            "Max Müller-Zentrum half über 2000 Menschen in 15 Jahren.",
            "",
            "Max arbeitete bis zu seinem 70. Geburtstag.",
            "Dann übergab er die Leitung an Sophie.",
            "",
            "Er starb mit 81. Friedlich. Umgeben von Familie.",
            "Sophie. Leon. Enkelkinder. Freunde.",
            "",
            "Sein letztes Wort war: 'Hoffnung.'",
            "",
            "Auf seinem Grabstein steht:",
            "'Er fiel. Er stand auf. Er half tausenden aufzustehen.",
            "Ein Leben im Dienst der Hoffnung.'",
            "",
            "Das Center besteht noch heute.",
            "Geleitet von seiner Enkelin.",
            "",
            "Das Vermächtnis lebt weiter.",
            "Hoffnung ist unsterblich.",
            "",
            "=== ENDE: Der Kreis schließt sich ==="
        ]
    )
}


def check_endings(player, geld: float, stats: Dict, day: int) -> Optional[str]:
    """Prüft ob ein Ende erreicht wurde"""

    # Prüfe jedes mögliche Ende
    for ending_id, ending in ENDINGS.items():
        if _check_ending_conditions(ending, player, geld, stats, day):
            return ending_id

    return None


def _check_ending_conditions(ending: Ending, player, geld: float,
                             stats: Dict, day: int) -> bool:
    """Prüft ob die Bedingungen für ein Ende erfüllt sind"""

    cond = ending.bedingungen

    # Prüfe Geld
    if "geld" in cond and geld < cond["geld"]:
        return False

    # Prüfe Hoffnung
    if "hoffnung" in cond and player.hoffnung < cond["hoffnung"]:
        return False

    # Prüfe Würde
    if "würde" in cond and player.würde < cond["würde"]:
        return False

    # Prüfe Gesundheit
    if "gesundheit" in cond and player.gesundheit < cond["gesundheit"]:
        return False

    # Prüfe Moralische Ausrichtung
    if "moral_alignment" in cond:
        if player.moral_alignment != cond["moral_alignment"]:
            return False

    # Prüfe Story-Flags
    if "flags_required" in cond:
        for flag in cond["flags_required"]:
            if flag not in player.story_flags:
                return False

    # Prüfe Tage
    if "tage" in cond and day < cond["tage"]:
        return False

    return True


def get_ending(ending_id: str, player) -> Dict:
    """Holt ein spezifisches Ende"""
    if ending_id not in ENDINGS:
        # Fallback auf Standard-Ende
        ending_id = "survivor"

    ending = ENDINGS[ending_id]

    return {
        "ending_id": ending_id,
        "titel": ending.titel,
        "kategorie": ending.kategorie,
        "text": ending.text,
        "epilog": ending.epilog,
        "player_stats": {
            "name": player.name,
            "tage_überlebt": len(player.tagebuch),
            "hoffnung_final": player.hoffnung,
            "würde_final": player.würde,
            "moral_alignment": player.moral_alignment.value,
            "beziehungen": len(player.beziehungen),
            "entscheidungen": len(player.entscheidungen)
        }
    }


def get_best_available_ending(player, geld: float, stats: Dict, day: int) -> str:
    """Findet das beste verfügbare Ende basierend auf Spieler-Status"""

    # Priorität: Spezial > Gut > Neutral > Schlecht
    priority_order = ["spezial", "gut", "neutral", "schlecht"]

    for kategorie in priority_order:
        for ending_id, ending in ENDINGS.items():
            if ending.kategorie == kategorie:
                if _check_ending_conditions(ending, player, geld, stats, day):
                    return ending_id

    # Fallback
    return "survivor"


def trigger_ending_event(player, ending_id: str, current_geld: float) -> Dict:
    """Triggert ein Ending-Event mit Lead-Up"""

    ending_leadups = {
        "redemption_family": {
            "trigger_text": [
                "Dein Handy klingelt. Ein billiges Prepaid-Ding, aber es funktioniert.",
                "Es ist Anna.",
                "",
                "Dein Herz bleibt stehen.",
                "",
                "'Max', sagt sie. Ihre Stimme zittert.",
                "'Die Kinder... sie wollen dich sehen. Sophie vor allem.'",
                "",
                "'Ich... ich habe ihnen gesagt, was wirklich passiert ist.'",
                "'Dass du krank warst. Bist. Dass du aber kämpfst.'",
                "",
                "'Sie sind stolz auf dich. Und... ich auch.'",
                "",
                "Die Tränen kommen. Endlich. Nach so langer Zeit."
            ]
        },
        "lost": {
            "trigger_text": [
                "Die Kälte kriecht in deine Knochen.",
                "Thomas sitzt neben dir. Auch er trinkt.",
                "",
                "'Weißt du', sagt er, 'manchmal denke ich, es wäre einfacher...'",
                "Er beendet den Satz nicht. Muss er auch nicht.",
                "",
                "Du nimmst noch einen Schluck.",
                "Die Wärme ist eine Lüge. Aber eine angenehme.",
                "",
                "Deine Augen werden schwer.",
                "Vielleicht schläfst du einfach nur ein.",
                "Vielleicht..."
            ]
        }
    }

    leadup = ending_leadups.get(ending_id, {
        "trigger_text": ["Das Ende naht..."]
    })

    return {
        "leadup": leadup["trigger_text"],
        "ending": get_ending(ending_id, player)
    }
