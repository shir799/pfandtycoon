# Pfandtycoon - Achievement-System

Ein vollständiges, motivierendes Achievement-System mit über 50 Achievements, detailliertem Statistik-Tracking, Belohnungen und Leaderboards.

## Features

### 🏆 50+ Achievements
- **Flaschen sammeln**: Von der ersten Flasche bis 10.000 Flaschen
- **Geld verdienen**: Von 1€ bis zur Million
- **Cannabis-Geschäft**: Vom ersten Grow bis zum Imperium
- **Zeit & Ausdauer**: Von einer Woche bis zu einem Jahr
- **Herausforderungen**: Spezielle schwierige Ziele
- **Versteckt**: Geheime Achievements für Easter Eggs
- **Story**: Verschiedene Enden erreichen

### 📊 Statistik-System
- **Current Run**: Detaillierte Stats für aktuellen Spiellauf
- **Lifetime**: Gesamtstatistiken über alle Runs
- **Vergleiche**: Vergleich mit besten Runs
- **Tracking**: Automatisches Tracking aller relevanten Aktionen

### 🎁 Belohnungs-System
- **XP**: Erfahrungspunkte für Progression
- **Geld**: Direkte Geld-Belohnungen
- **Items**: Spezielle Items freischalten
- **Multiplikatoren**: Temporäre Boni
- **Bonus-Belohnungen**: Streaks, Seltenheit, Kategorie-Completion

### 🏅 Leaderboards
- **Geld**: Total und Single Run
- **Flaschen**: Total und Single Run
- **Cannabis**: Verkaufte Mengen
- **Tage**: Überlebte Tage
- **Speedruns**: Schnellste 100k Runs
- **Challenges**: Spezielle Challenge-Leaderboards

### ⭐ Seltenheiten
- **Common**: Einfache Achievements für Anfänger
- **Rare**: Fortgeschrittene Achievements
- **Epic**: Schwierige Achievements
- **Legendary**: Meisterhafte Leistungen
- **Secret**: Versteckte Achievements

### 📱 Steam-Kompatibel
- Alle Achievements haben Steam API-Namen
- Einfache Integration mit Steam-API möglich

## Installation

Das Achievement-System ist bereits im `src/achievements/` Verzeichnis installiert.

```python
from achievements import AchievementSystem

# Erstelle neues System
achievements = AchievementSystem(player_name="Spieler")

# Oder lade existierendes
achievements = AchievementSystem.load_from_file("save.json")
```

## Verwendung

### Grundlegende Verwendung

```python
from achievements import AchievementSystem

# Initialisiere
achievements = AchievementSystem(player_name="MaxMustermann")

# Tracke Aktionen
achievements.track_bottle_collected("park", 5)
achievements.track_money_earned(25.0, "bottles")
achievements.track_day_passed()

# Prüfe Freischaltungen
achievements.check_all_achievements()

# Zeige Benachrichtigungen
if achievements.has_notifications():
    notification = achievements.show_notifications()
    print(notification)

# Wende Belohnungen an
game_state = {"money": 100, "xp": 0}
messages = achievements.apply_rewards(game_state)
for msg in messages:
    print(msg)
```

### Cannabis-Tracking

```python
# Cannabis starten
achievements.track_cannabis_unlocked()

# Pflanzen
achievements.track_plant_planted("northern_lights")
achievements.track_plant_planted("white_widow")

# Ernten
achievements.track_plant_harvested(
    grams=50.0,
    health=100.0  # Perfekte Pflanze
)

# Verkaufen
achievements.track_sale(
    amount_grams=50.0,
    price=500.0,
    base_price=450.0  # Gute Verhandlung
)
```

### Statistiken abrufen

```python
# Aktuelle Stats
current_stats = achievements.statistics.get_current_stats()
print(f"Flaschen: {current_stats['bottles_collected']}")
print(f"Geld: €{current_stats['money_earned_total']:.2f}")

# Lifetime Stats
lifetime_stats = achievements.statistics.get_lifetime_stats()
print(f"Runs: {lifetime_stats['total_runs']}")
print(f"Beste Run: €{lifetime_stats['best_run_money']:.2f}")

# Formatierte Ausgabe
print(achievements.statistics.get_statistics_summary())
print(achievements.statistics.get_lifetime_summary())
```

### Leaderboards

```python
# Update Leaderboards
achievements.update_leaderboards()

# Persönliche Bestleistungen
print(achievements.leaderboards.get_personal_bests_formatted())

# Alle Leaderboards
print(achievements.leaderboards.get_all_leaderboards_formatted())

# Spezifisches Leaderboard
from achievements import LeaderboardCategory

leaderboard = achievements.leaderboards.get_leaderboard(
    LeaderboardCategory.MONEY_RUN
)
print(leaderboard.format())
```

### Achievement-Übersicht

```python
# Gesamt-Übersicht
print(achievements.format_achievement_overview())

# Nach Kategorie
from achievements import AchievementCategory

bottle_achievements = achievements.get_achievement_list(
    category=AchievementCategory.BOTTLE_COLLECTING
)

for ach in bottle_achievements:
    print(f"{ach['name']}: {ach['percentage']:.1f}%")

# Kürzlich freigeschaltet
print(achievements.format_recent_unlocks(count=5))
```

### Speichern & Laden

```python
# Speichern
achievements.save_to_file("achievements.json")

# Laden
achievements = AchievementSystem.load_from_file("achievements.json")

# Auch einzelne Komponenten speicherbar
achievements.statistics.save_to_file("stats.json")
achievements.leaderboards.save_to_file("leaderboards.json")
```

## Tracking-Methoden

### Flaschen
```python
track_bottle_collected(location: str, count: int = 1)
```

### Geld
```python
track_money_earned(amount: float, source: str = "other")
track_current_money(money: float)
track_money_spent(amount: float)
```

### Cannabis
```python
track_cannabis_unlocked()
track_plant_planted(strain: str)
track_plant_harvested(grams: float, health: float = 100.0)
track_plant_died()
track_sale(amount_grams: float, price: float, base_price: float)
```

### Soziales
```python
track_customer_unlocked()
track_customer_trust(trust: float)
```

### Polizei
```python
track_arrest()
track_raid(survived: bool)
track_escape()
```

### Progression
```python
track_day_passed()
track_upgrade_purchased(upgrade_type: str)
track_ending(ending: str)
```

## Achievement-Kategorien

### Flaschen sammeln (8 Achievements)
- Erste Schritte (1 Flasche)
- Flaschen-Anfänger (10)
- Flaschen-Sammler (50)
- Flaschen-Veteran (100)
- Flaschen-Profi (500)
- Flaschen-Meister (1.000)
- Flaschen-Legende (5.000)
- Der Flaschen-Gott (10.000)

### Geld verdienen (7 Achievements)
- Erste Einnahmen (1€)
- Hundert Euro (100€)
- Tausender (1.000€)
- Zehntausend (10.000€)
- Sechsstellig (100.000€)
- Millionär (1.000.000€)
- Reich (50.000€ gleichzeitig)

### Cannabis (15 Achievements)
- Breaking Bad (Operation starten)
- Erster Grow (erste Pflanze)
- Erste Ernte
- Erster Deal
- Kleiner/Großer/Meister-Gärtner (10/50/100 Pflanzen)
- Erntezeit/Ernte-Meister (10/50 Ernten)
- Kleiner/Großer/Dealer-Legende (10/50/100 Verkäufe)
- Ein Kilo/Zehn Kilo Cannabis

### Zeit & Ausdauer (5 Achievements)
- Eine Woche (7 Tage)
- Ein Monat (30 Tage)
- Ein Quartal (90 Tage)
- Ein halbes Jahr (180 Tage)
- Ein Jahr (365 Tage)

### Herausforderungen (5 Achievements)
- Der ehrliche Weg (10k nur mit Flaschen)
- Schnelles Geld (1k in 7 Tagen)
- Perfekte Pflanze (100% Gesundheit)
- Vorsichtig (100 Tage ohne Arrest)
- Sortenvielfalt (alle Sorten)

### Versteckt (10 Achievements)
- Festival-Jackpot (50+ Flaschen)
- Vom Tellerwäscher zum Millionär
- Houdini (10x Polizei entkommen)
- Flaschen-Entdecker (alle Locations)
- Hoarder (100x volles Inventar)
- Vollständig Aufgerüstet
- Verhandlungsmeister (50 gute Deals)
- Speedrunner (100k in 30 Tagen)
- 420 (exakt 420g besitzen)
- Schlaflos (10 Tage ohne Schlaf)

### Story (4 Achievements)
- Das gute Ende
- Das schlechte Ende
- Das neutrale Ende
- Alle Wege (alle Enden erreicht)

### Weitere (6 Achievements)
- Vertrauenswürdig (100% Trust)
- Netzwerker (alle Kunden)
- Grow-Imperium (größter Space)
- Gesetzesbrecher (erste Verhaftung)
- Durchsucht (Razzia überlebt)

## Belohnungs-System

### Standard-Belohnungen
Jedes Achievement hat Basis-Belohnungen:
- **XP**: 10 - 2500 XP
- **Geld**: €5 - €2500
- **Items**: Spezielle Items (optional)

### Bonus-Belohnungen

#### Seltenheits-Bonus
- **Rare**: +50 XP
- **Epic**: +100 XP
- **Legendary**: +250 XP
- **Secret**: +€500

#### Streak-Bonus
- **3er Streak**: +10% XP für 7 Tage
- **5er Streak**: +€100
- **10er Streak**: +20% Geld für 14 Tage

#### Kategorie-Bonus
- **50% einer Kategorie**: +100 XP
- **100% einer Kategorie**: +50% XP für 30 Tage

#### Milestone-Belohnungen
- **10 Achievements**: Spezieller Kunde + €500
- **25 Achievements**: Spezielle Sorte + 10% Ernte-Bonus
- **50 Achievements**: Goldene Pfandflasche + €5000

## Integration ins Spiel

### 1. Initialisierung

```python
# In game.py oder main.py
from achievements import AchievementSystem

class Game:
    def __init__(self):
        # ... andere Initialisierungen
        self.achievements = AchievementSystem(player_name="Spieler")

        # Lade gespeicherte Achievements
        try:
            self.achievements = AchievementSystem.load_from_file("save/achievements.json")
        except:
            self.achievements = AchievementSystem(player_name="Spieler")
```

### 2. Tracking integrieren

```python
# Beim Flaschen sammeln
def collect_bottles(self, location, count):
    # ... bestehender Code
    self.achievements.track_bottle_collected(location, count)

# Beim Geld verdienen
def return_bottles(self):
    money = self.inventory.get_value()
    # ... bestehender Code
    self.achievements.track_money_earned(money, "bottles")

# Beim Tag weitergehen
def advance_day(self):
    # ... bestehender Code
    self.achievements.track_day_passed()
    self.achievements.check_all_achievements()
```

### 3. Benachrichtigungen zeigen

```python
def show_achievement_notifications(self):
    """Zeigt Achievement-Benachrichtigungen"""
    while self.achievements.has_notifications():
        notification = self.achievements.show_notifications()
        print(notification)
        input()  # Warte auf Bestätigung
```

### 4. Belohnungen anwenden

```python
def apply_achievement_rewards(self):
    """Wendet Achievement-Belohnungen an"""
    game_state = {
        "money": self.money,
        "xp": self.xp if hasattr(self, 'xp') else 0
    }

    messages = self.achievements.apply_rewards(game_state)

    # Update Game State
    self.money = game_state["money"]
    if hasattr(self, 'xp'):
        self.xp = game_state["xp"]

    # Zeige Messages
    for msg in messages:
        print(msg)
```

### 5. Menü-Integration

```python
def achievement_menu(self):
    """Achievement-Menü"""
    print(self.achievements.format_achievement_overview())
    print("\n[1] Nach Kategorie")
    print("[2] Kürzlich freigeschaltet")
    print("[3] Statistiken")
    print("[4] Leaderboards")
    print("[0] Zurück")

    choice = input("\nWähle: ")

    if choice == '1':
        self.show_achievements_by_category()
    elif choice == '2':
        print(self.achievements.format_recent_unlocks())
    elif choice == '3':
        print(self.achievements.statistics.get_statistics_summary())
    elif choice == '4':
        print(self.achievements.leaderboards.get_personal_bests_formatted())
```

### 6. Speichern

```python
def save_game(self):
    # ... anderer Save-Code

    # Speichere Achievements
    self.achievements.save_to_file("save/achievements.json")
```

## Demo

Eine vollständige Demo ist verfügbar:

```bash
cd src/achievements
python demo.py
```

Die Demo zeigt:
1. Grundlegende Verwendung
2. Cannabis-Tracking
3. Kategorien und Seltenheit
4. Leaderboards
5. Belohnungen und Progression
6. Statistiken
7. Speichern und Laden

## API-Referenz

### AchievementSystem

#### Eigenschaften
- `player_name`: Name des Spielers
- `statistics`: StatisticsTracker-Instanz
- `rewards`: RewardManager-Instanz
- `notifications`: RewardNotificationSystem-Instanz
- `leaderboards`: LeaderboardManager-Instanz

#### Methoden

**Tracking:**
- `track_bottle_collected(location, count)`
- `track_money_earned(amount, source)`
- `track_cannabis_unlocked()`
- `track_plant_planted(strain)`
- `track_plant_harvested(grams, health)`
- `track_sale(amount_grams, price, base_price)`
- `track_day_passed()`
- ... und viele mehr

**Abfragen:**
- `is_unlocked(achievement_id)` → bool
- `get_progress(achievement_id)` → AchievementProgress
- `get_progress_percentage(achievement_id)` → float
- `get_unlocked_count()` → int
- `get_total_count()` → int
- `get_completion_percentage()` → float

**Checks:**
- `check_all_achievements()`
- `check_category_achievements(category)`

**Anzeige:**
- `format_achievement_overview()` → str
- `format_recent_unlocks(count)` → str

**Belohnungen:**
- `apply_rewards(game_state)` → List[str]
- `show_notifications()` → Optional[str]
- `has_notifications()` → bool

**Speichern:**
- `save_to_file(filepath)`
- `load_from_file(filepath)` → AchievementSystem

## Erweiterung

### Neue Achievements hinzufügen

In `achievement_data.py`:

```python
register_achievement(Achievement(
    id="my_new_achievement",
    name="Mein Achievement",
    description="Beschreibung",
    category=AchievementCategory.SPECIAL,
    rarity=AchievementRarity.RARE,
    reward=AchievementReward(xp=100, money=50.0),
    requirement_value=10,
    hidden=False,
    steam_api_name="ACH_MY_NEW"
))
```

### Tracking hinzufügen

In `achievement_system.py`, füge Tracking-Methode hinzu:

```python
def track_my_action(self, value: int):
    """Trackt meine Aktion"""
    self.statistics.track_custom("my_stat", value)
    self.update_progress("my_new_achievement", value)
```

## Performance

Das Achievement-System ist optimiert für:
- Schnelles Tracking (< 1ms pro Tracking-Call)
- Effizientes Progress-Checking
- Minimaler Memory-Footprint
- Lazy Loading von Achievements

## Lizenz

Teil von Pfandtycoon.

## Support

Bei Fragen oder Problemen:
1. Siehe Demo: `python demo.py`
2. Siehe Beispiele oben
3. Prüfe Achievement-Definitionen in `achievement_data.py`

## Changelog

### Version 1.0.0
- Initiales Release
- 50+ Achievements
- Vollständiges Statistik-System
- Belohnungs-System
- Leaderboards
- Steam-Kompatibilität
