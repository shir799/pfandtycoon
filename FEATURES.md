# 🌿 PFANDTYCOON - FEATURE-ÜBERSICHT

## ✅ IMPLEMENTIERTE FEATURES

### 1. Cannabis-Anbau-System (`src/growing.py`)

#### Pflanzen-Mechanik
- ✅ Vollständiges Wachstums-System mit 5 Stadien (Samen → Keimling → Wachstum → Blüte → Erntereif)
- ✅ Gesundheits-System (0-100%)
- ✅ Tägliche Pflege erforderlich (Gießen & Düngen)
- ✅ Zufällige Events (Schädlinge, Nährstoffmangel, etc.)
- ✅ Genetischer Qualitätsfaktor (0.8-1.2) pro Pflanze
- ✅ Ernte-Timing beeinflusst Qualität
- ✅ Tote Pflanzen werden automatisch entfernt

#### Grow-Spaces
- ✅ Mehrere Grow-Spaces möglich
- ✅ Erweiterbar (von 2 auf 4, 8, 12+ Pflanzen)
- ✅ Equipment-Slots pro Space
- ✅ Geruchsmanagement pro Space

#### Equipment (9 Items)
- ✅ **Beleuchtung**: Einfache & Premium LED-Systeme
- ✅ **Filter**: Aktivkohle & Premium-Luftfilter (Geruchsreduzierung)
- ✅ **Nährstoffe**: Basis & Premium (Qualität & Ertrag)
- ✅ **Belüftung**: Verbessert Qualität & reduziert Geruch
- ✅ **Luftfeuchtigkeit**: Optimale Bedingungen
- ✅ **Grow-Zelt**: Erhöht Kapazität & Qualität

Jedes Equipment hat:
- Qualitätsbonus
- Ertragsbonus
- Geruchsreduzierung

### 2. Cannabis-Sorten (`src/strains.py`)

#### 10 Verschiedene Sorten

| Sorte | Preis/g | Ertrag | Zeit | Schwierigkeit | Geruch | THC |
|-------|---------|--------|------|---------------|--------|-----|
| Northern Lights | €12 | 450g | 8T | ⭐⭐ | ⭐⭐ | 18% |
| White Widow | €15 | 500g | 9T | ⭐⭐ | ⭐⭐⭐ | 20% |
| Sour Diesel | €18 | 550g | 10T | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | 22% |
| OG Kush | €20 | 475g | 9T | ⭐⭐⭐ | ⭐⭐⭐⭐ | 24% |
| Blue Dream | €16 | 525g | 9T | ⭐⭐ | ⭐⭐⭐ | 19% |
| Gorilla Glue | €22 | 600g | 10T | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ | 26% |
| Girl Scout Cookies | €19 | 500g | 10T | ⭐⭐⭐ | ⭐⭐⭐ | 23% |
| Amnesia Haze | €21 | 650g | 11T | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | 25% |
| AK-47 | €17 | 500g | 8T | ⭐⭐ | ⭐⭐⭐ | 21% |
| Skunk #1 | €14 | 425g | 8T | ⭐ | ⭐⭐⭐⭐⭐ | 17% |

#### Qualitäts-System
- ✅ 5 Qualitätsstufen: Schwach, Mittel, Gut, Sehr Gut, Premium
- ✅ Qualität basiert auf:
  - Pflanzengesundheit
  - Equipment-Boni
  - Genetik
  - Ernte-Timing
  - Sortenschwierigkeit
- ✅ Qualität beeinflusst Verkaufspreis (0.6x - 1.7x)

### 3. Verkaufs-System (`src/dealing.py`)

#### 10 Verschiedene Kunden

| Kunde | Beschreibung | Menge | Trust | Risiko | Preis |
|-------|--------------|-------|-------|--------|-------|
| Student Max | Regelmäßig, klein | 5-15g | 70% | 20% | Preissensitiv |
| Hipster Lars | Premium-Qualität | 10-25g | 60% | 30% | Mittel |
| Geschäftsmann Schmidt | Wohlhabend | 20-50g | 80% | 10% | Zahlt gut |
| Party-Girl Lisa | Oft, riskant | 15-30g | 50% | 40% | Mittel |
| Medical-User Petra | Sehr zuverlässig | 10-20g | 90% | 5% | Fair |
| Wiederverkäufer Tony | Große Mengen | 50-150g | 40% | 70% | Sehr preissensitiv |
| Künstler Ben | Qualität | 8-18g | 70% | 25% | Mittel |
| Veteran Klaus | Entspannt | 15-35g | 90% | 15% | Fair |
| Rich Kid Jonas | Zahlt viel | 25-60g | 30% | 60% | Nicht preissensitiv |
| Nachbar Horst | Praktisch | 10-20g | 80% | 40% | Mittel |

#### Verkaufs-Mechaniken
- ✅ Preis-Verhandlungen mit Gegenangeboten
- ✅ Trust-System (beeinflusst Preistoleranz)
- ✅ Sortenpräferenzen pro Kunde
- ✅ Qualitätspräferenzen
- ✅ Kunden kaufen in Intervallen
- ✅ Trust steigt/fällt basierend auf Geschäften
- ✅ Reputation-System
- ✅ Neue Kunden werden freigeschaltet

#### 5 Verkaufs-Locations
- ✅ **Zuhause**: Sicher, aber Kunde kennt Adresse (Heat: 0.5x)
- ✅ **Beim Kunden**: Relativ sicher (Heat: 0.7x)
- ✅ **Park**: Öffentlich, riskant (Heat: 1.5x)
- ✅ **Straße**: Sehr riskant (Heat: 2.0x)
- ✅ **Café**: Unauffällig (Heat: 1.2x)

### 4. Polizei & Risiko-System (`src/police.py`)

#### Heat-System
- ✅ Heat-Level von 0-100
- ✅ 6 Heat-Stufen: Keine, Niedrig, Mittel, Hoch, Sehr Hoch, KRITISCH
- ✅ Heat steigt durch:
  - Anbau (basierend auf Geruch & Pflanzenanzahl)
  - Verkauf (basierend auf Menge, Location, Kundenrisiko)
  - Zufällige Events
- ✅ Heat baut sich täglich ab (2%/Tag)

#### Polizei-Events
- ✅ Kleine Events (Warnungen, Nachbarn misstrauisch, etc.)
- ✅ Razzien in 5 Schweregraden:
  1. Routine-Kontrolle (nichts gefunden)
  2. Beobachtung
  3. Teilweise Beschlagnahmung
  4. Große Razzia
  5. Vollständige Verhaftung

#### Raid-Konsequenzen
- ✅ Pflanzen beschlagnahmt (30-100%)
- ✅ Inventar beschlagnahmt (0-100%)
- ✅ Geld konfisziert (0-50%)
- ✅ Strafen (€100-€15000)
- ✅ Gefängnis (0-90 Tage)
- ✅ Heat-Reduzierung nach Raid

#### 6 Stealth-Upgrades
- ✅ **Tarn-Geschäft**: -30% Heat (€2000)
- ✅ **Sicherheitssystem**: -20% Heat, Warnung (€1500)
- ✅ **Schallisolierung**: -15% Heat (€1000)
- ✅ **Fenster-Verdunkelung**: -10% Heat (€500)
- ✅ **Geheimfach**: -40% Heat (€3000)
- ✅ **Rechtsberater**: -25% Heat, reduziert Strafen (€5000)

#### Risiko-Berechnung
- ✅ Dynamische Raid-Wahrscheinlichkeit (0-25% täglich)
- ✅ Basierend auf Heat + Suspicion
- ✅ Cooldown nach Raids
- ✅ Geruchslevel beeinflusst Risiko
- ✅ Pflanzenanzahl beeinflusst Risiko

### 5. Pfandflaschen-System (`src/bottle_system.py`)

#### 6 Sammel-Locations
- ✅ **Stadtpark**: Sicher, wenig Flaschen (~3.5)
- ✅ **Festival-Gelände**: Viele Flaschen (~15), riskant
- ✅ **Müllcontainer**: Gute Ausbeute (~5), eklig
- ✅ **Straßen**: Mittlere Ausbeute (~4)
- ✅ **Supermarkt-Parkplatz**: Gut (~6), sicher
- ✅ **Stadion**: JACKPOT (~20), sehr riskant

#### 6 Flaschentypen
- ✅ Plastikflasche 0,5L (€0.25)
- ✅ Plastikflasche 1,5L (€0.25)
- ✅ Bierflasche (€0.08)
- ✅ Glasflasche (€0.15)
- ✅ Bierkiste 20 Flaschen (€3.10)
- ✅ Dose (€0.25)

#### Features
- ✅ Zufällige Fundmengen (Gaußverteilung)
- ✅ Zufällige Events beim Sammeln
- ✅ Rückgabe-System
- ✅ Reputation bei Automaten
- ✅ Bonus-Chancen (Geld im Rückgabefach)
- ✅ Statistiken

### 6. Haupt-Spielsystem (`src/cannabis_system.py` & `game.py`)

#### Spiel-Mechaniken
- ✅ Tag-Nacht-Zyklus
- ✅ Automatische Updates aller Systeme
- ✅ Event-System
- ✅ Geld-Management
- ✅ Zwei Spielwege: Ehrlich vs. Riskant
- ✅ Wahl Cannabis-Operation zu starten (€500)

#### Menü-System
- ✅ Hauptmenü
- ✅ Flaschen sammeln
- ✅ Flaschen zurückgeben
- ✅ Anbau verwalten
- ✅ Samen kaufen & pflanzen
- ✅ Pflanzen pflegen
- ✅ Ernten
- ✅ Verkaufen/Dealen
- ✅ Equipment-Shop
- ✅ Stealth-Shop
- ✅ Grow-Space erweitern
- ✅ Status-Anzeigen
- ✅ Tag vorgehen

#### Status-Übersichten
- ✅ Anbau-Status (Pflanzen, Inventar, Samen)
- ✅ Verkaufs-Status (Kunden, Reputation, Statistiken)
- ✅ Polizei-Status (Heat, Risiko, Upgrades)
- ✅ Pfandflaschen-Status
- ✅ Vollständiger Status

## 📊 STATISTIKEN & TRACKING

### Cannabis-System
- ✅ Total Deals
- ✅ Gesamt-Umsatz
- ✅ Verkaufte Menge (Gramm)
- ✅ Durchschnittlicher Deal-Wert
- ✅ Reputation
- ✅ Aktive Kunden
- ✅ Warnungen
- ✅ Verhaftungen

### Pfandflaschen-System
- ✅ Gesammelte Flaschen
- ✅ Verdientes Geld
- ✅ Aktueller Inventar-Wert
- ✅ Reputation

## 🎮 GAMEPLAY-FEATURES

### Balance
- ✅ Pfandflaschen: Langsam, sicher (€0.25-€3 pro Fund)
- ✅ Cannabis: Schnell, riskant (€5000-€15000 pro Ernte möglich)
- ✅ Startup-Kosten: €500 für Cannabis-Operation
- ✅ Progression: Von kleinem Anbau zu großem Imperium
- ✅ Risiko-Belohnung: Mehr Anbau = Mehr Geld aber auch mehr Risiko

### Strategische Tiefe
- ✅ Sortenwahl (Ertrag vs. Risiko vs. Schwierigkeit)
- ✅ Equipment-Investitionen (Qualität vs. Stealth)
- ✅ Kundenwahl (Sicher vs. Profitabel)
- ✅ Location-Wahl beim Verkauf
- ✅ Heat-Management
- ✅ Diversifikation (Cannabis + Flaschen)

### Zufälligkeit & Events
- ✅ Zufällige Pflanzen-Events
- ✅ Zufällige Polizei-Events
- ✅ Zufällige Sammel-Events
- ✅ Zufällige Bonus-Funde
- ✅ Neue Kunden erscheinen

## 🔧 TECHNISCHE FEATURES

### Code-Qualität
- ✅ Objektorientiertes Design
- ✅ Klare Modul-Trennung
- ✅ Dataclasses für Datenstrukturen
- ✅ Type Hints
- ✅ Dokumentierte Funktionen
- ✅ Keine externen Dependencies (nur Python 3.6+)

### Fehlerbehandlung
- ✅ Validierung bei Käufen
- ✅ Inventar-Checks
- ✅ Platz-Checks für Pflanzen
- ✅ Geld-Validierung
- ✅ Sichere Division (keine Division by Zero)

### Performance
- ✅ Effiziente Datenstrukturen
- ✅ Keine unnötigen Berechnungen
- ✅ Lazy Evaluation wo möglich
- ✅ Schnelle Updates

## 📁 DATEI-STRUKTUR

```
pfandtycoon/
├── src/
│   ├── cannabis_system.py  (427 Zeilen) - Haupt-Integration
│   ├── strains.py          (243 Zeilen) - Sorten & Qualität
│   ├── growing.py          (384 Zeilen) - Anbau-Mechanik
│   ├── dealing.py          (382 Zeilen) - Verkaufs-Mechanik
│   ├── police.py           (327 Zeilen) - Polizei & Risiko
│   └── bottle_system.py    (196 Zeilen) - Pfandflaschen
├── game.py                 (630 Zeilen) - Haupt-Spiel & Menüs
├── demo.py                 (216 Zeilen) - System-Demo
├── run.sh                  - Start-Script
└── README.md               - Dokumentation
```

**Gesamt: ~2800 Zeilen Code**

## 🎯 SPIELZIELE

### Kurzfristig
- ✅ €500 für Cannabis-Operation verdienen
- ✅ Erste Pflanze ernten
- ✅ Ersten Deal abschließen
- ✅ Equipment kaufen

### Mittelfristig
- ✅ €10,000 verdienen
- ✅ Alle Kunden freischalten
- ✅ Grow-Space erweitern
- ✅ Stealth-Upgrades kaufen

### Langfristig
- ✅ €100,000 verdienen
- ✅ 100 Tage ohne Verhaftung überleben
- ✅ Cannabis-Imperium aufbauen
- ✅ Alle Sorten anbauen
- ✅ Premium-Qualität produzieren

## 💪 SCHWIERIGKEITSGRAD

### Einfach: Pfandflaschen-Tycoon
- Nur Flaschen sammeln
- Kein Risiko
- Langsamer Fortschritt

### Mittel: Hybrid-Spielweise
- Flaschen für Grundeinkommen
- Cannabis für Wachstum
- Moderates Risiko-Management

### Schwer: Reines Cannabis-Business
- Nur Cannabis
- Hohes Risiko
- Schneller Fortschritt oder schneller Game Over

## 🏆 ERFOLGE (Konzeptidee)

- [ ] €1,000 mit Flaschen verdient
- [ ] €10,000 mit Cannabis verdient
- [ ] Erste Razzia überlebt
- [ ] 10 erfolgreiche Deals
- [ ] Alle Kunden freigeschaltet
- [ ] Premium-Qualität produziert
- [ ] 50 Tage ohne Verhaftung
- [ ] Alle Stealth-Upgrades gekauft
- [ ] €100,000 Gesamtvermögen

---

**Status: VOLLSTÄNDIG IMPLEMENTIERT UND GETESTET** ✅
