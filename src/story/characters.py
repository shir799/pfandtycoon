"""
NPCs und Charaktere für Pfandtycoon
Jeder Charakter hat seine eigene Geschichte und Persönlichkeit
"""

from typing import Dict, List, Optional
from enum import Enum


class RelationshipLevel(Enum):
    """Beziehungslevel zu NPCs"""
    UNBEKANNT = "unbekannt"
    BEKANNT = "bekannt"
    FREUNDLICH = "freundlich"
    FREUND = "freund"
    ENGER_FREUND = "enger_freund"
    FEINDLICH = "feindlich"


class NPC:
    """Ein Non-Player Character mit Geschichte"""

    def __init__(self, npc_id: str, name: str, alter: int, beruf: str,
                 geschichte: str, persönlichkeit: List[str],
                 erste_begegnung: str):
        self.npc_id = npc_id
        self.name = name
        self.alter = alter
        self.beruf = beruf
        self.geschichte = geschichte
        self.persönlichkeit = persönlichkeit
        self.erste_begegnung = erste_begegnung
        self.relationship_level = RelationshipLevel.UNBEKANNT
        self.gespräche_count = 0
        self.trust = 0  # 0-100
        self.letzte_begegnung = None

    def get_greeting(self) -> str:
        """Gibt eine Begrüßung basierend auf Beziehungslevel zurück"""
        greetings = {
            RelationshipLevel.UNBEKANNT: f"Ein Fremder namens {self.name}",
            RelationshipLevel.BEKANNT: f"{self.name} nickt dir zu",
            RelationshipLevel.FREUNDLICH: f"{self.name} lächelt dich an",
            RelationshipLevel.FREUND: f"{self.name} kommt auf dich zu",
            RelationshipLevel.ENGER_FREUND: f"{self.name}, dein Freund, umarmt dich",
            RelationshipLevel.FEINDLICH: f"{self.name} schaut dich böse an"
        }
        return greetings.get(self.relationship_level, self.name)

    def improve_relationship(self, amount: int = 1):
        """Verbessert die Beziehung"""
        self.trust = min(100, self.trust + amount * 10)
        self.gespräche_count += 1

        # Update Relationship Level basierend auf Trust
        if self.trust >= 80:
            self.relationship_level = RelationshipLevel.ENGER_FREUND
        elif self.trust >= 60:
            self.relationship_level = RelationshipLevel.FREUND
        elif self.trust >= 40:
            self.relationship_level = RelationshipLevel.FREUNDLICH
        elif self.trust >= 20:
            self.relationship_level = RelationshipLevel.BEKANNT

    def worsen_relationship(self, amount: int = 1):
        """Verschlechtert die Beziehung"""
        self.trust = max(-50, self.trust - amount * 15)
        if self.trust < 0:
            self.relationship_level = RelationshipLevel.FEINDLICH

    def to_dict(self) -> Dict:
        return {
            "npc_id": self.npc_id,
            "name": self.name,
            "alter": self.alter,
            "beruf": self.beruf,
            "geschichte": self.geschichte,
            "relationship": self.relationship_level.value,
            "trust": self.trust,
            "gespräche": self.gespräche_count
        }


# Definierte NPCs
NPCS = {
    "thomas": NPC(
        npc_id="thomas",
        name="Thomas",
        alter=67,
        beruf="Ehemaliger Musiklehrer",
        geschichte="""
        Thomas war 30 Jahre lang Musiklehrer an einem Gymnasium.
        Er liebte seinen Beruf, brachte Hunderten von Kindern bei, Geige und Klavier zu spielen.

        Seine Frau starb vor 20 Jahren an Krebs. Er begann zu trinken, um den Schmerz zu betäuben.
        Langsam, schleichend wurde aus dem gelegentlichen Glas eine Flasche. Dann zwei.

        Er verlor seinen Job. Sein Haus. Seinen Kontakt zur Tochter.
        Seit 15 Jahren lebt er auf der Straße. Der Alkohol ist sein einziger Freund geblieben.

        Aber manchmal, in klaren Momenten, summt er noch Beethoven.
        Und in seinen Augen sieht man den Mann, der er einmal war.
        """,
        persönlichkeit=["weise", "melancholisch", "freundlich", "alkoholabhängig", "musikalisch"],
        erste_begegnung="Du triffst ihn an deiner Sammelstelle. Er teilt sein Wissen über die Straße."
    ),

    "anna": NPC(
        npc_id="anna",
        name="Anna Müller",
        alter=39,
        beruf="Grundschullehrerin",
        geschichte="""
        Deine Ex-Frau. Ihr wart 14 Jahre verheiratet.
        Sie ist eine gute Mutter. Eine starke Frau. Sie hat versucht, dich zu retten.

        Aber irgendwann war die Last zu schwer. Die Arbeitssucht. Die Distanz. Der Burnout.
        'Ich erkenne dich nicht mehr', waren ihre letzten Worte vor der Scheidung.

        Sie hat einen neuen Partner. Jemanden, der da ist. Der stabil ist.
        Sie hasst dich nicht. Sie ist enttäuscht. Das ist schlimmer.

        Manchmal siehst du sie in der Stadt. Sie schaut weg.
        Nicht aus Kälte, sondern aus Schmerz.
        """,
        persönlichkeit=["liebevoll", "stark", "enttäuscht", "beschützend", "traurig"],
        erste_begegnung="Du siehst sie von weitem mit den Kindern. Sie haben dich nicht bemerkt."
    ),

    "sophie": NPC(
        npc_id="sophie",
        name="Sophie Müller",
        alter=13,
        beruf="Schülerin",
        geschichte="""
        Deine älteste Tochter. Dreizehn Jahre alt, klug wie ihre Mutter.
        Sie erinnert sich an alles. An die guten Zeiten und an die schlechten.

        Wie du bei ihren Hausaufgaben geholfen hast. Wie du zu müde warst für ihr Ballettvorführung.
        Wie du immer 'gleich' gesagt hast, aber nie kamst.

        Sie ist wütend auf dich. Aber sie vermisst dich auch.
        Nachts weint sie manchmal. Anna hört es, sagt aber nichts.

        Sie schreibt dir heimlich Briefe. Die meisten wirft sie weg.
        Einen hat sie abgeschickt.
        """,
        persönlichkeit=["klug", "sensibel", "wütend", "liebevoll", "verletzt"],
        erste_begegnung="Du siehst sie im Park, von weitem. Sie sieht glücklich aus."
    ),

    "leon": NPC(
        npc_id="leon",
        name="Leon Müller",
        alter=10,
        beruf="Schüler",
        geschichte="""
        Dein Sohn. Zehn Jahre alt. Er war immer ein Papakind.
        Fußball spielen am Wochenende. Lego bauen. Videospiele.

        Er versteht nicht ganz, was passiert ist. 'Ist Papa krank?' fragt er.
        'Ja', sagt Anna. 'Papa ist krank.' Eine Lüge zum Schutz.

        Er fragt jeden Tag: 'Wann kommt Papa wieder?'
        Die Frage wird seltener. Eines Tages wird er aufhören zu fragen.
        Das ist deine größte Angst.
        """,
        persönlichkeit=["fröhlich", "naiv", "liebevoll", "verwirrend", "hoffnungsvoll"],
        erste_begegnung="Du siehst ihn im Park. Er hat eine neue Brille. Du warst nicht dabei."
    ),

    "maria": NPC(
        npc_id="maria",
        name="Maria",
        alter=54,
        beruf="Rentnerin",
        geschichte="""
        Die freundliche alte Dame, die jeden Donnerstag kommt.
        Sie bringt Suppe, Brötchen, manchmal warme Kleidung.

        Ihr Sohn war auch obdachlos. Zwei Jahre auf der Straße.
        Drogen. Schulden. Die übliche Abwärtsspirale.

        Er hat es geschafft. Ist jetzt clean, hat einen Job, eine kleine Wohnung.
        Maria tut das hier für ihn. Für den Sohn, den sie nicht aufgegeben hat.
        Und für all die anderen Söhne da draußen.

        'Jeder verdient eine zweite Chance', sagt sie immer.
        Du beginnst, ihr zu glauben.
        """,
        persönlichkeit=["gütig", "hoffnungsvoll", "hartnäckig", "weise", "mitfühlend"],
        erste_begegnung="Sie gibt dir Suppe. Ohne Fragen. Ohne Urteile. Nur Güte."
    ),

    "sarah": NPC(
        npc_id="sarah",
        name="Sarah Weber",
        alter=38,
        beruf="Senior Projektmanagerin",
        geschichte="""
        Deine ehemalige Kollegin. Ihr habt zusammen gearbeitet, vier Jahre lang.
        Sie war deine Stellvertreterin. Jetzt hat sie deinen Job.

        Sie wusste vom Burnout. Sie hat versucht zu helfen.
        'Nimm dir Urlaub, Max. Bitte.' Du hast nicht gehört.

        Nach deiner Kündigung hat sie einmal angerufen. Du hast nicht abgenommen.
        Sie hat eine Nachricht hinterlassen: 'Ich bin für dich da.'
        Du hast nicht zurückgerufen. Aus Scham.

        Jetzt sieht sie dich auf der Straße. Der Schock in ihren Augen ist echt.
        Genau wie die Tränen.
        """,
        persönlichkeit=["professionell", "mitfühlend", "schockiert", "hilflos", "schuldig"],
        erste_begegnung="Sie kommt aus dem Café. Eure Blicke treffen sich. Alles verändert sich."
    ),

    "klaus": NPC(
        npc_id="klaus",
        name="Klaus 'Der Fuchs'",
        alter=45,
        beruf="Straße",
        geschichte="""
        Klaus ist ein Raubtier. Auf der Straße seit 10 Jahren, aber nicht durch Pech.
        Durch Wahl. Er nennt es 'Freiheit'.

        Er stiehlt von anderen Obdachlosen. 'Schwäche wird bestraft', ist sein Motto.
        Er dealt ein bisschen. Erpresst ein bisschen. Überlebt.

        Die anderen meiden ihn. Thomas sagt: 'Klaus hat seine Menschlichkeit verkauft.'
        Er ist eine Warnung. Ein Beispiel dafür, was man werden kann,
        wenn man alle Grenzen überschreitet.

        Manchmal siehst du in seinen Augen einen Funken von etwas.
        Bedauern? Angst? Aber dann ist es wieder weg.
        """,
        persönlichkeit=["gefährlich", "manipulativ", "clever", "gnadenlos", "verloren"],
        erste_begegnung="Er bedroht dich, nimmt deine erste richtig gute Sammlung. Du lernst: Die Straße ist hart."
    ),

    "jonas": NPC(
        npc_id="jonas",
        name="Jonas",
        alter=26,
        beruf="Ehemaliger Student",
        geschichte="""
        Jung. Zu jung für die Straße.
        Jonas studierte Architektur. Viertes Semester. Gute Noten.

        Dann starben seine Eltern. Autounfall. Keine Geschwister.
        Depression. Abgebrochenes Studium. Verlorene Wohnung.

        Er ist erst seit zwei Monaten auf der Straße. Noch weicher. Noch nicht abgestumpft.
        Die Hoffnung ist noch nicht ganz erloschen.

        Thomas versucht, ihn zu beschützen. 'Der Junge hat noch eine Chance', sagt er.
        Du siehst dich selbst in Jonas. Vor sechs Monaten.
        """,
        persönlichkeit=["jung", "verängstigt", "intelligent", "verletzlich", "hoffnungsvoll"],
        erste_begegnung="Du findest ihn weinend unter einer Brücke. Sein erster Winter steht bevor."
    ),

    "pastor_michael": NPC(
        npc_id="pastor_michael",
        name="Pastor Michael",
        alter=52,
        beruf="Gemeindepfarrer",
        geschichte="""
        Pastor Michael leitet die Suppenküche der Gemeinde.
        Jeden Abend öffnet er die Türen. Keine Fragen. Keine Predigten.
        Nur Essen, Wärme, Menschlichkeit.

        Er war nicht immer Pfarrer. Vor 20 Jahren war er Investmentbanker.
        Geld. Macht. Erfolg. Und absolute Leere.

        Eine Begegnung mit einem obdachlosen Mann veränderte alles.
        'Er teilte sein letztes Brot mit mir, einem Fremden im Anzug.'
        Michael gab alles auf. Fand seine Berufung.

        'Gott findet uns in den dunkelsten Momenten', sagt er.
        Du bist nicht religiös. Aber sein Lächeln ist echt.
        """,
        persönlichkeit=["mitfühlend", "weise", "bescheiden", "hoffnungsvoll", "verständnisvoll"],
        erste_begegnung="Du kommst zur Suppenküche. Er begrüßt dich wie einen alten Freund."
    ),

    "lena": NPC(
        npc_id="lena",
        name="Lena",
        alter=34,
        beruf="Streetworkerin",
        geschichte="""
        Lena arbeitet für eine Hilfsorganisation. Sie geht zu den Menschen,
        die nicht mehr kommen können oder wollen.

        Sie kennt jeden Namen. Jede Geschichte. Sie vergisst niemanden.
        'Du bist Max, richtig? 42, zwei Kinder, IT-Hintergrund.'
        Sie hat ihre Hausaufgaben gemacht.

        Lena bietet Hilfe an. Echte Hilfe. Papierkrieg. Behörden. Wohnungssuche.
        Aber nur, wenn du bereit bist. Sie drängt nicht.
        'Der erste Schritt muss von dir kommen.'

        Sie hat schon viele scheitern sehen. Aber sie gibt nie auf.
        'Jedes Leben zählt', ist ihr Mantra.
        """,
        persönlichkeit=["professionell", "hartnäckig", "empathisch", "realistisch", "hoffnungsvoll"],
        erste_begegnung="Sie kommt zu dir. Stellt sich vor. Gibt dir ihre Karte. 'Wenn du bereit bist.'"
    )
}


class CharacterManager:
    """Verwaltet NPCs und Beziehungen"""

    def __init__(self):
        self.npcs = {npc_id: npc for npc_id, npc in NPCS.items()}
        self.encountered_npcs = set()

    def encounter_npc(self, npc_id: str) -> Optional[NPC]:
        """Erste Begegnung mit einem NPC"""
        if npc_id not in self.npcs:
            return None

        npc = self.npcs[npc_id]
        if npc_id not in self.encountered_npcs:
            self.encountered_npcs.add(npc_id)
            npc.relationship_level = RelationshipLevel.BEKANNT

        return npc

    def get_npc(self, npc_id: str) -> Optional[NPC]:
        """Holt einen NPC"""
        return self.npcs.get(npc_id)

    def get_all_encountered(self) -> List[NPC]:
        """Gibt alle begegneten NPCs zurück"""
        return [self.npcs[npc_id] for npc_id in self.encountered_npcs]

    def update_relationship(self, npc_id: str, change: int):
        """Aktualisiert eine Beziehung"""
        npc = self.get_npc(npc_id)
        if npc:
            if change > 0:
                npc.improve_relationship(change)
            else:
                npc.worsen_relationship(abs(change))

    def get_relationship_summary(self) -> Dict:
        """Gibt eine Zusammenfassung aller Beziehungen zurück"""
        return {
            npc_id: npc.to_dict()
            for npc_id in self.encountered_npcs
        }


# Singleton
_character_manager = None

def get_character_manager() -> CharacterManager:
    """Gibt den CharacterManager zurück"""
    global _character_manager
    if _character_manager is None:
        _character_manager = CharacterManager()
    return _character_manager
