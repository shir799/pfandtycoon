# Pfandtycoon - Complete Edition
## Vollständige Spielanleitung

Willkommen bei Pfandtycoon! Diese Anleitung erklärt alle Features und Mechaniken des Spiels.

---

## Inhaltsverzeichnis

1. [Spielstart](#spielstart)
2. [Grundlegende Steuerung](#grundlegende-steuerung)
3. [Flaschen-System](#flaschen-system)
4. [Cannabis-System](#cannabis-system)
5. [Story-Modus](#story-modus)
6. [Progression-System](#progression-system)
7. [NPC-System](#npc-system)
8. [Event-System](#event-system)
9. [Tipps & Tricks](#tipps--tricks)
10. [FAQ](#faq)

---

## Spielstart

### Installation

1. **Python 3.7+ installieren** (falls nicht vorhanden)
2. **Setup ausführen:**
   ```bash
   python setup.py
   ```
3. **Spiel starten:**
   - Windows: Doppelklick auf `start_launcher.bat`
   - Linux/Mac: `./start_launcher.sh`
   - Oder direkt: `python launcher.py`

### Neues Spiel

1. Im Hauptmenü "SPIEL STARTEN" wählen
2. Schwierigkeitsgrad wählen:
   - **Leicht**: +50% Startgeld, +20% Max-Energie
   - **Normal**: Standard-Einstellungen
   - **Schwer**: -30% Startgeld, -20% Max-Energie
3. Tutorial wird automatisch gestartet (optional deaktivierbar)

---

## Grundlegende Steuerung

### Tastenkombinationen

#### Globale Shortcuts
- **ESC** - Pause-Menü öffnen/schließen
- **F1** - Hilfe/Tutorial anzeigen
- **F5** - Quicksave
- **F9** - Quickload
- **F11** - Fullscreen Toggle
- **F12** - Screenshot machen

#### Ingame-Shortcuts
- **I** - Inventar öffnen
- **M** - Karte öffnen
- **C** - Cannabis-Menü (ab Level 5)
- **N** - NPC-Übersicht
- **S** - Skill-Tree
- **T** - Tutorial ein/aus

### Maussteuerung

- **Linksklick** - Auswählen/Bestätigen
- **Rechtsklick** - Abbrechen/Zurück
- **Mausrad** - Scrollen in Menüs
- **Hover** - Information anzeigen

---

## Flaschen-System

### Grundlagen

Das Kern-Gameplay dreht sich um das Sammeln und Abgeben von Pfandflaschen.

### Flaschen-Typen

| Typ | Wert | Gewicht | Seltenheit |
|-----|------|---------|------------|
| Einweg-Plastik | 0.25€ | 1 | Häufig (40%) |
| Mehrweg-Plastik | 0.15€ | 1 | Mittel (30%) |
| Glasflasche | 0.08€ | 2 | Häufig (20%) |
| Bierflasche | 0.08€ | 2 | Mittel (15%) |
| Dose | 0.25€ | 1 | Häufig (35%) |
| Energy-Drink | 0.25€ | 1 | Selten (10%) |
| Champagner | 0.25€ | 3 | Sehr Selten (5%) |

### Locations

#### Zuhause
- **Beschreibung**: Deine Wohnung
- **Aktionen**: Schlafen
- **Flaschen**: Keine
- **Reisekosten**: 0 Energie

#### Park
- **Beschreibung**: Stadtpark mit Bänken
- **Flaschen**: 1-4 pro Suche
- **Spawn-Rate**: Mittel
- **Reisekosten**: 5 Energie
- **Beste Zeit**: Wochenende

#### Innenstadt
- **Beschreibung**: Stadtzentrum mit Geschäften
- **Flaschen**: 2-6 pro Suche
- **Spawn-Rate**: Hoch
- **Reisekosten**: 10 Energie
- **Beste Zeit**: Immer gut

#### Bahnhof
- **Beschreibung**: Hauptbahnhof
- **Flaschen**: 3-8 pro Suche
- **Spawn-Rate**: Sehr Hoch
- **Reisekosten**: 15 Energie
- **Beste Zeit**: Morgens & Abends

#### Strand
- **Beschreibung**: See-Strand
- **Flaschen**: 2-7 pro Suche
- **Spawn-Rate**: Mittel-Hoch
- **Reisekosten**: 20 Energie
- **Beste Zeit**: Wochenende (Bonus x2)

#### Festival-Gelände
- **Beschreibung**: Event-Location
- **Flaschen**: 1-3 normal, 5-15 am Wochenende!
- **Spawn-Rate**: Sehr variabel
- **Reisekosten**: 25 Energie
- **Beste Zeit**: Wochenende (Bonus x5)

#### Pfandautomat
- **Beschreibung**: Supermarkt
- **Aktionen**: Flaschen abgeben
- **Flaschen**: Keine
- **Reisekosten**: 10 Energie

### Gameplay-Loop

1. **Reisen** zu einer Location (kostet Energie)
2. **Suchen** nach Flaschen (kostet 10 Energie)
3. **Sammeln** bis Inventar voll (50 Flaschen)
4. **Reisen** zum Pfandautomaten
5. **Abgeben** und Geld verdienen
6. **Wiederholen** oder schlafen gehen

### Tipps

- **Wochenende nutzen**: Strand und Festival haben massive Boni
- **Energie-Management**: Nicht zu viel reisen, effizient planen
- **Inventar im Auge behalten**: Nicht suchen wenn voll
- **Skills freischalten**: "Efficient Search" für Bonus-Flaschen

---

## Cannabis-System

### Freischaltung

- **Voraussetzung**: Level 5 erreichen
- **Startkapital**: Nutze dein Flaschen-Geld
- **Tutorial**: Wird automatisch gestartet

### Anbau (Growing)

#### Grow-Spaces

1. **Schrank** (Starter)
   - 2 Pflanzen max
   - Kostenlos (Start-Equipment)

2. **Zelt**
   - 5 Pflanzen max
   - Kosten: 500€

3. **Raum**
   - 10 Pflanzen max
   - Kosten: 2000€

4. **Warehouse**
   - 50 Pflanzen max
   - Kosten: 10000€

#### Sorten (Strains)

**Anfänger-Sorten:**
- **Northern Lights**: Einfach, 50g Ertrag, 8 Wochen
- **Blue Dream**: Mittel, 60g, 9 Wochen
- **AK-47**: Mittel, 55g, 8 Wochen

**Fortgeschrittene:**
- **White Widow**: Schwer, 70g, 10 Wochen
- **Sour Diesel**: Schwer, 65g, 10 Wochen
- **OG Kush**: Sehr Schwer, 80g, 11 Wochen

**Elite:**
- **Girl Scout Cookies**: Experte, 90g, 12 Wochen
- **Gorilla Glue**: Experte, 95g, 12 Wochen

#### Pflege

- **Gießen**: Täglich nötig
- **Düngen**: Alle 3 Tage optimal
- **Licht**: Equipment verbessert Qualität
- **Geruch**: Reduzierung wichtig (Polizei!)

#### Equipment

| Equipment | Preis | Qualität | Ertrag | Geruch-Red. |
|-----------|-------|----------|--------|-------------|
| Basic Light | 100€ | +5 | x1.1 | 0% |
| LED Light | 300€ | +15 | x1.3 | 0% |
| HPS Light | 500€ | +25 | x1.5 | 0% |
| Ventilation | 200€ | +5 | x1.0 | 30% |
| Carbon Filter | 400€ | 0 | x1.0 | 60% |
| Advanced Filter | 800€ | 0 | x1.0 | 90% |

### Verkauf (Dealing)

#### Kunden-Typen

1. **Student** (Starter)
   - Kauft: 5-10g
   - Zahlt: Durchschnitt
   - Risiko: Niedrig

2. **Office Worker**
   - Kauft: 10-20g
   - Zahlt: Gut
   - Risiko: Mittel

3. **Party-Crowd**
   - Kauft: 20-50g
   - Zahlt: Mittel
   - Risiko: Mittel-Hoch

4. **Rich Kid**
   - Kauft: 30-100g
   - Zahlt: Sehr Gut
   - Risiko: Niedrig

5. **Dealer**
   - Kauft: 100-500g
   - Zahlt: Bulk-Preis
   - Risiko: Hoch

#### Deal-Mechanik

1. **Kunden erscheinen** zufällig (basierend auf Reputation)
2. **Produkt auswählen** aus Inventar
3. **Location wählen** (sicherer = weniger Heat)
4. **Preis verhandeln** (Geschick vs. Gier)
5. **Deal abschließen** (Geld + Heat)

#### Locations für Deals

- **Zuhause**: Sehr sicher, -50% Heat
- **Park**: Mittel sicher, Normal Heat
- **Innenstadt**: Riskant, +30% Heat
- **Bahnhof**: Sehr riskant, +50% Heat

### Polizei-System

#### Heat-Level

- **0-20**: Sicher
- **20-40**: Niedrig
- **40-60**: Mittel - Gelegentliche Kontrollen
- **60-80**: Hoch - Observation möglich
- **80-100**: Sehr Hoch - Raid wahrscheinlich!

#### Heat-Quellen

- Anzahl Pflanzen: +2 Heat/Tag/Pflanze
- Geruchslevel: +1-10 Heat/Tag
- Deals: +5-20 Heat/Deal
- Riskante Locations: +Bonus

#### Heat-Reduzierung

- Natürlicher Abbau: -5 Heat/Tag
- Stealth-Upgrades: -10-50% Heat
- Keine Aktivität: Schnellerer Abbau

#### Stealth-Upgrades

| Upgrade | Preis | Heat-Red. | Beschreibung |
|---------|-------|-----------|--------------|
| Security Camera | 500€ | 10% | Überwache Umgebung |
| Fake Wall | 1000€ | 25% | Verstecke Grow-Room |
| Sound Insulation | 800€ | 20% | Reduziere Lärm |
| Heat Scanner | 1500€ | 30% | Warnung vor Kontrollen |
| Police Contact | 3000€ | 50% | Insider-Informationen |

#### Raids

Wenn Heat zu hoch:
- **Warnung**: Bei 80+ Heat möglich
- **Konsequenzen**:
  - Pflanzen beschlagnahmt
  - Geld konfisziert
  - Gefängnisstrafe (Spieltage verloren)
  - Hohe Geldstrafe

**Vermeidung:**
- Heat unter 60 halten!
- Stealth-Upgrades kaufen
- Carbon-Filter nutzen
- Vorsichtig verkaufen

---

## Story-Modus

### Kapitel-Struktur

Das Spiel hat eine fortlaufende Story die sich basierend auf deinen Aktionen entwickelt.

#### Kapitel 1: Der Anfang
- Lerne Flaschen sammeln
- Triff erste NPCs
- Finanzielle Probleme

#### Kapitel 2: Der Aufstieg
- Cannabis-Einführung
- Neue Möglichkeiten
- Erste Deals

#### Kapitel 3: Die Expansion
- Größeres Business
- Mehr Kunden
- Polizei-Aufmerksamkeit

#### Kapitel 4: Die Krise
- Probleme eskalieren
- Schwierige Entscheidungen
- Moralische Dilemmata

#### Kapitel 5: Das Ende
- Verschiedene Endings basierend auf:
  - Geld verdient
  - Reputation
  - Entscheidungen
  - Verhaftungen

### Entscheidungen

Wichtige Story-Entscheidungen beeinflussen:
- Ending
- NPC-Beziehungen
- Verfügbare Optionen
- Spielverlauf

### Endings

**Positiv:**
- **Honest Worker**: Nur Flaschen, nie Cannabis
- **Business Tycoon**: Reich durch Cannabis, nie erwischt
- **Social Hero**: Hohe Reputation, anderen geholfen

**Neutral:**
- **Survivor**: Durchgekommen, aber nicht erfolgreich
- **Jack of All Trades**: Alles ein bisschen

**Negativ:**
- **Caught**: Von Polizei erwischt
- **Bankrupt**: Pleite gegangen
- **Lonely**: Keine Freunde, schlechte Reputation

---

## Progression-System

### Level-System

#### Erfahrung sammeln

- Flaschen gefunden: +10 XP/Flasche
- Flaschen abgegeben: +5 XP/Flasche
- Deal abgeschlossen: +50 XP/Deal
- Quest abgeschlossen: +100-500 XP
- Story-Event: +200 XP

#### Level-Vorteile

Jedes Level:
- +1 Skill-Punkt
- +2 Max-Energie
- Neue Features (alle 5 Level)

### Skill-Tree

#### Search Branch (Suchen)

**Tier 1:**
- **Efficient Search** (2 Punkte)
  - 15% Chance auf Bonus-Flasche

- **Eagle Eye** (2 Punkte)
  - Zeigt wertvollere Flaschen an

**Tier 2:**
- **Master Collector** (3 Punkte)
  - +20% Flaschen pro Suche

- **Lucky Find** (3 Punkte)
  - +50% Chance auf seltene Flaschen

**Tier 3:**
- **Bottle Radar** (5 Punkte)
  - Zeigt beste Locations an

#### Energy Branch (Energie)

**Tier 1:**
- **Endurance** (2 Punkte)
  - +20% Max-Energie

- **Quick Rest** (2 Punkte)
  - +50% Energie-Regeneration

**Tier 2:**
- **Marathon Runner** (3 Punkte)
  - -30% Reise-Kosten

- **Second Wind** (3 Punkte)
  - 1x/Tag volle Energie wiederherstellen

**Tier 3:**
- **Unstoppable** (5 Punkte)
  - Doppelte Max-Energie

#### Business Branch (Geschäft)

**Tier 1:**
- **Haggler** (2 Punkte)
  - +10% Flaschenwert

- **Charisma** (2 Punkte)
  - Bessere Deal-Preise

**Tier 2:**
- **Business Sense** (3 Punkte)
  - +25% Geld aus allen Quellen

- **Reputation** (3 Punkte)
  - Neue Kunden schneller freischalten

**Tier 3:**
- **Tycoon** (5 Punkte)
  - Doppelter Profit aus allem

#### Cannabis Branch (Ab Level 5)

**Tier 1:**
- **Green Thumb** (2 Punkte)
  - +20% Ertrag

- **Stealth** (2 Punkte)
  - -20% Heat

**Tier 2:**
- **Master Grower** (3 Punkte)
  - +50% Qualität

- **Ghost** (3 Punkte)
  - -50% Heat

**Tier 3:**
- **Cannabis King** (5 Punkte)
  - Alle Cannabis-Boni verdoppelt

### Upgrades

#### Inventar-Upgrades

| Upgrade | Kosten | Effekt |
|---------|--------|--------|
| Rucksack | 100€ | +10 Slots |
| Großer Rucksack | 300€ | +20 Slots |
| Trolley | 500€ | +30 Slots |
| Transporter | 2000€ | +100 Slots |

#### Effizienz-Upgrades

| Upgrade | Kosten | Effekt |
|---------|--------|--------|
| Gute Schuhe | 150€ | -10% Reise-Kosten |
| Fahrrad | 300€ | -25% Reise-Kosten |
| E-Bike | 800€ | -40% Reise-Kosten |
| Auto | 5000€ | -60% Reise-Kosten |

#### Wohn-Upgrades

| Upgrade | Kosten | Effekt |
|---------|--------|--------|
| Besseres Bett | 500€ | +50% Schlaf-Regen |
| Klimaanlage | 800€ | Cannabis-Bonus |
| Sicherheitstür | 1200€ | -Police Raid Chance |
| Luxus-Wohnung | 10000€ | Alle Boni |

### Milestones

Spezielle Belohnungen für große Erfolge:

- **Erste 100 Flaschen**: +50€, +1 Skill
- **1000€ verdient**: Fahrrad gratis
- **Level 10**: Special Story-Event
- **Erste 50 Cannabis-Pflanzen**: "Master Grower" Title
- **100 Deals**: "Dealer" Title
- **Nie erwischt nach 100 Tagen**: "Ghost" Achievement

---

## NPC-System

### NPC-Typen

#### Freunde

**Max (Student)**
- Ort: Park, Innenstadt
- Beziehung: Einfach
- Benefits: Kauft Cannabis, gibt Tipps
- Quests: Hilf ihm beim Studium

**Lisa (Künstlerin)**
- Ort: Park, Festival
- Beziehung: Mittel
- Benefits: Gibt Skill-Punkte, Special Items
- Quests: Finde Inspiration

#### Business-Kontakte

**Mehmet (Kiosk-Besitzer)**
- Ort: Innenstadt
- Beziehung: Geschäftlich
- Benefits: Bessere Preise, Informationen
- Quests: Lieferungen

**Olaf (Pfandsammler)**
- Ort: Bahnhof
- Beziehung: Konkurrenz
- Benefits: Tauscht Informationen
- Quests: Wettbewerbe

#### Gefährliche NPCs

**Viktor (Dealer)**
- Ort: Bahnhof, Nachts
- Beziehung: Gefährlich
- Benefits: Große Deals, Equipment
- Quests: Riskante Aufträge

**Officer Schmidt (Polizist)**
- Ort: Überall
- Beziehung: Feindlich
- Benefits: Kann bestochen werden
- Quests: Informationen geben

### Beziehungs-System

**Stufen:**
- **Unbekannt** (0-20): Noch kein Vertrauen
- **Bekannt** (20-40): Grundlegende Interaktionen
- **Freundlich** (40-60): Quests verfügbar
- **Freund** (60-80): Besondere Benefits
- **Bester Freund** (80-100): Maximale Vorteile

**Beziehung verbessern:**
- Quests erledigen: +10-30
- Geschenke geben: +5-15
- Regelmäßig sprechen: +1-5
- Helfen: +5-20

**Beziehung verschlechtern:**
- Quests ablehnen: -5
- Versprechen brechen: -20
- Betrug: -50
- Polizei-Ärger: -10-30

### Quests

**Typen:**
- **Fetch Quest**: Bringe Item
- **Collection Quest**: Sammle X Flaschen
- **Deal Quest**: Verkaufe an spezifischen Kunden
- **Story Quest**: Narrative Aufgaben
- **Daily Quest**: Täglich wiederholt

**Belohnungen:**
- Geld: 50-500€
- XP: 100-500
- Skill-Punkte: 1-3
- Items: Equipment, Upgrades
- Beziehung: +10-30

---

## Event-System

### Event-Typen

#### Tägliche Events

- **Wetter**: Regen, Sonne, Sturm
- **News**: Stadt-Nachrichten
- **Zufällig**: Kleine Ereignisse

#### Wöchentliche Events

- **Festival**: Festival-Gelände belebt
- **Polizei-Kontrolle**: Erhöhte Vorsicht
- **Bonus-Tag**: Doppelte Flaschen

#### Saison-Events

- **Frühling**: Mehr Outdoor-Aktivität
- **Sommer**: Strand-Bonus
- **Herbst**: Festival-Season
- **Winter**: Weniger Outdoor-Flaschen

#### Krisen-Events

- **Polizei-Razzia**: Citywide
- **Dürre**: Pflanzen-Probleme
- **Wirtschaftskrise**: Preise ändern sich
- **Überschwemmung**: Locations gesperrt

### Wetter-Effekte

| Wetter | Flaschen | Cannabis | Reise |
|--------|----------|----------|-------|
| Sonnig | Normal | +Wachstum | Normal |
| Bewölkt | Normal | Normal | Normal |
| Regen | -30% | +Wachstum | +20% Kosten |
| Sturm | -50% | -Qualität | +50% Kosten |
| Schnee | -70% | -Wachstum | +100% Kosten |

### News-System

Nachrichten beeinflussen Gameplay:
- **Cannabis-Legalisierung diskutiert**: -20% Heat
- **Polizei verstärkt Kontrollen**: +30% Heat
- **Festival angekündigt**: Mehr Events
- **Wirtschaftsaufschwung**: Bessere Preise

---

## Tipps & Tricks

### Anfänger-Tipps

1. **Fokus auf Flaschen-Sammeln** in den ersten Levels
2. **Park und Innenstadt** sind beste Start-Locations
3. **Spare Energie** - plane Routen effizient
4. **Wochenende ausnutzen** für Strand/Festival
5. **Skills erst ab Level 5** sinnvoll verteilen

### Fortgeschritten

1. **Cannabis ab Level 5** für massiven Profit
2. **Carbon-Filter sofort kaufen** - Essential!
3. **Heat unter 60** halten, immer!
4. **Mehrere Grow-Spaces** für Rotation
5. **Gute Kunden-Beziehungen** = bessere Preise

### Profi-Strategien

1. **Min-Max Strategie**:
   - Morgens: Bahnhof (beste Flaschen)
   - Mittags: Deals machen
   - Abends: Pflanzen pflegen
   - Nachts: Schlafen

2. **Geld-Optimierung**:
   - Nur wertvollste Flaschen sammeln
   - Skills für Flaschenwert maxen
   - Cannabis mit hohem THC verkaufen

3. **Heat-Management**:
   - Max 5 Pflanzen bis Carbon-Filter
   - Deals nur bei <40 Heat
   - Stealth-Upgrades priorisieren

4. **Skill-Build "Tycoon"**:
   - Business Branch komplett
   - Cannabis-Green Thumb
   - Energy für Effizienz

5. **Skill-Build "Ghost"**:
   - Cannabis-Stealth komplett
   - Business-Reputation
   - Search für Nebeneinkommen

---

## FAQ

### Allgemein

**F: Wie speichere ich?**
A: F5 für Quicksave, oder ESC → Speichern

**F: Kann ich mehrere Spielstände haben?**
A: Ja, 5 Slots + Auto-Save + Quicksave

**F: Gibt es Auto-Save?**
A: Ja, alle 5 Minuten (konfigurierbar)

### Flaschen

**F: Welche Location ist die beste?**
A: Bahnhof für Menge, Festival am Wochenende für Profit

**F: Warum finde ich keine Flaschen?**
A: Manche Locations haben Cooldown, oder RNG-Pech

**F: Kann ich Inventar erweitern?**
A: Ja, kaufe Rucksack-Upgrades

### Cannabis

**F: Wann sollte ich starten?**
A: Ab Level 5, mit mindestens 500€ Kapital

**F: Wie vermeide ich Polizei?**
A: Carbon-Filter + Heat <60 + Stealth-Upgrades

**F: Welche Sorte ist beste?**
A: Für Profit: OG Kush. Für Anfänger: Northern Lights

**F: Lohnt sich Cannabis?**
A: Ja, aber riskant. Mit Vorsicht 10x mehr Profit als Flaschen

### Progression

**F: Wie komme ich schnell auf Level 10?**
A: Viele Flaschen sammeln + Quests + Deals

**F: Welche Skills zuerst?**
A: "Business Sense" und "Efficient Search" für Profit

**F: Kann ich Skills zurücksetzen?**
A: Nein, also sorgfältig wählen!

### Technisch

**F: Spiel läuft langsam**
A: Launcher → Einstellungen → VSync aus

**F: Vollbild geht nicht**
A: F11 oder Launcher → Grafik → Vollbild

**F: Sounds zu laut**
A: Launcher → Audio → Lautstärke anpassen

---

## Credits & Danksagungen

**Entwicklung**: Pfandtycoon Team
**Engine**: Python + Pygame
**Version**: 1.0.0 Complete Edition

**Besonderer Dank an:**
- Alle Beta-Tester
- Die Pygame-Community
- Python Software Foundation

---

## Lizenz & Copyright

© 2024 Pfandtycoon
Nur für private Nutzung.

---

**Viel Erfolg beim Pfand sammeln und Cannabis anbauen!**

Bei Fragen oder Problemen, siehe README.md oder erstelle ein Issue auf GitHub.
