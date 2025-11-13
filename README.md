# 🍺 PFANDTYCOON 🌿

Ein Tycoon-Spiel mit zwei verschiedenen Geschäftsmodellen: Ehrliches Pfandflaschen-Sammeln oder riskantes Cannabis-Business!

## 📖 Spielbeschreibung

Du startest mit nur €100 in der Tasche. Dein Ziel: Reich werden!

### 💚 DER EHRLICHE WEG: Pfandflaschen

- Sammle Pfandflaschen an verschiedenen Orten
- Bringe sie zum Automaten
- Verdiene Geld langsam aber sicher
- Komplett legal und risikofrei

### 🌿 DER RISKANTE WEG: Cannabis-Business

- Baue Cannabis an
- Verkaufe es an verschiedene Kunden
- Verdiene VIEL mehr Geld
- ABER: Polizei-Risiko, Razzien, Verhaftung möglich!

## 🚀 Installation & Start

```bash
# Repository klonen oder downloaden
cd pfandtycoon

# Spiel starten
python3 game.py
```

Keine externen Dependencies benötigt - nur Python 3.6+!

## 🎮 Features

### Cannabis-Anbau
- **10 verschiedene Sorten** mit unterschiedlichen Eigenschaften
- **Wachstumssystem**: Pflanzen müssen gegossen und gedüngt werden
- **Qualitätssystem**: Von "Schwach" bis "Premium"
- **Equipment**: Lampen, Filter, Nährstoffe, etc.
- **Grow-Spaces**: Erweitere deine Anbaufläche

### Verkaufs-Mechanik
- **10 verschiedene Kunden** mit unterschiedlichen Präferenzen
- **Verhandlungen**: Handle um den besten Preis
- **Trust-System**: Baue Vertrauen zu Kunden auf
- **Locations**: Verschiedene Treffpunkte mit unterschiedlichem Risiko

### Polizei & Risiko
- **Heat-System**: Je mehr du machst, desto heißer wird's
- **Razzien**: Können jederzeit passieren
- **Verhaftung**: Bei schweren Razzien verlierst du alles
- **Stealth-Upgrades**: Reduziere das Risiko mit Tarnmaßnahmen

### Pfandflaschen
- **6 verschiedene Sammel-Orte**
- **Verschiedene Flaschentypen**
- **Zufällige Events** beim Sammeln
- **Reputation-System** bei Automaten

## 📊 Spielmechaniken im Detail

### Cannabis-Sorten

| Sorte | Preis/g | Ertrag | Grow-Zeit | Schwierigkeit | Geruch |
|-------|---------|--------|-----------|---------------|--------|
| Northern Lights | €12 | 450g | 8 Tage | ⭐⭐ | ⭐⭐ |
| White Widow | €15 | 500g | 9 Tage | ⭐⭐ | ⭐⭐⭐ |
| Sour Diesel | €18 | 550g | 10 Tage | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| OG Kush | €20 | 475g | 9 Tage | ⭐⭐⭐ | ⭐⭐⭐⭐ |
| Gorilla Glue | €22 | 600g | 10 Tage | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ |

### Kunden

- **Student Max**: Kauft regelmäßig kleine Mengen, niedriges Risiko
- **Geschäftsmann Schmidt**: Zahlt gut für Qualität, sehr zuverlässig
- **Wiederverkäufer Tony**: Große Mengen, HOHES RISIKO!
- **Medical-User Petra**: Medizinische Nutzerin, sehr vertrauenswürdig
- ...und 6 weitere!

### Polizei-Heat

- **0-10**: Keine Aufmerksamkeit - Sicher
- **10-30**: Niedrig - Sei vorsichtig
- **30-50**: Mittel - Polizei ist aufmerksam
- **50-70**: Hoch - Razzia möglich!
- **70-90**: Sehr Hoch - GEFAHR!
- **90+**: KRITISCH - Razzia sehr wahrscheinlich!

## 💡 Tipps & Tricks

1. **Starte langsam**: Sammle erst Flaschen, um Startkapital aufzubauen
2. **Kaufe Stealth-Upgrades**: Reduziere dein Polizei-Risiko
3. **Achte auf Geruch**: Sorten mit hohem Geruch = hohes Risiko
4. **Baue Trust auf**: Vertrauenswürdige Kunden = sicherere Deals
5. **Diversifiziere**: Nutze beide Einkommensquellen
6. **Investiere in Equipment**: Bessere Qualität = höhere Preise

## 🎯 Spielziele

- Verdiene €10,000
- Verdiene €50,000
- Verdiene €100,000
- Überlebe 100 Tage ohne Verhaftung
- Baue ein Cannabis-Imperium auf
- Oder bleib ehrlich mit Pfandflaschen!

## ⚠️ Disclaimer

Dies ist ein fiktives Videospiel. Es soll nicht zum illegalen Anbau oder Handel von Cannabis ermutigen.
In vielen Ländern ist Cannabis illegal. Bitte respektiere die Gesetze deines Landes.

## 📝 Projektstruktur

```
pfandtycoon/
├── src/
│   ├── cannabis_system.py  # Haupt-Cannabis-System
│   ├── strains.py          # Cannabis-Sorten & Qualität
│   ├── growing.py          # Anbau-Mechanik
│   ├── dealing.py          # Verkaufs-Mechanik
│   ├── police.py           # Polizei & Risiko-System
│   └── bottle_system.py    # Pfandflaschen-System
├── game.py                 # Haupt-Spiel
└── README.md
```

## 🤝 Credits

Erstellt für Pfandtycoon - Ein satirisches Tycoon-Spiel über deutsche Pfandflaschen und den Kontrast zum illegalen Cannabis-Markt.

---

**Viel Spaß beim Spielen! Und denk dran: Der ehrliche Weg ist der sichere Weg... aber auch der langsamere!** 😉