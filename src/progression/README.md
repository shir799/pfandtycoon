# Pfandtycoon - Progression System

Ein vollständiges, motivierendes Upgrade- und Fortschritts-System für Pfandtycoon.

## Quick Start

```python
from progression import ProgressionManager

# Initialisierung
pm = ProgressionManager()

# XP hinzufügen (mit automatischem Level-Up)
result = pm.add_xp("bottle_collected", multiplier=1.0)
print(f"XP gewonnen: {result['xp_gained']}")
if result['leveled_up']:
    print(f"Level Up! Neues Level: {result['new_level']}")

# Skill verbessern
if pm.skill_manager.upgrade_skill("collection_speed"):
    print("Skill verbessert!")

# Upgrade kaufen
success, msg, cost = pm.upgrade_manager.buy_upgrade(
    "small_backpack",
    player_level=5,
    player_money=200
)

# Perk freischalten
success, msg, cost = pm.perk_manager.unlock_perk(
    "bottle_magnet",
    player_level=5
)

# Milestones checken
player_stats = {"total_bottles_collected": 100, "level": 5}
milestone_result = pm.check_milestones(player_stats)

# Alle Boni abrufen
bonuses = pm.get_all_bonuses()
print(f"Aktive Boni: {bonuses['total']}")
```

## System-Komponenten

### 1. Level-System
- **XP aus 12 verschiedenen Quellen**
- **Exponentielle Level-Kurve** (Level 1-100+)
- **Dynamische Titel** (Pfand-Neuling → Pfand-Gott)
- **Automatische Belohnungen** (Geld, Skill-Punkte, Perk-Punkte)

### 2. Skills (5 Skills, je 10 Levels)
- **Sammel-Geschwindigkeit** - Weniger Energie, mehr Flaschen
- **Energie-Effizienz** - Mehr Max-Energie, bessere Regen
- **Glücks-Faktor** - Seltene Flaschen, höherer Wert
- **Verhandlungs-Geschick** - Bessere Preise
- **Stealth** - Weniger Polizei-Risiko

### 3. Upgrades (18 Items, 4 Kategorien)
- **Rucksäcke** - Mehr Inventar (+20 bis +200)
- **Transport** - Weniger Kosten/Energie (Skateboard → Van)
- **Ausrüstung** - Diverse Boni (Handschuhe, Scanner, etc.)
- **Sicherheit** - Cannabis-Schutz (Fake ID → Hidden Room)

### 4. Perks (23 Perks, 3 Tiers)
- **Tier 1** (1 Punkt) - Basis-Boni
- **Tier 2** (2 Punkte) - Fortgeschrittene Fähigkeiten
- **Tier 3** (3 Punkte) - Ultimative Game-Changer

### 5. Milestones (31 Achievements)
- **Collection** - Flaschen sammeln
- **Money** - Geld verdienen
- **Level** - Level erreichen
- **Cannabis** - Anbauen & Dealen
- **Exploration** - Reisen & Entdecken
- **Police** - Polizei entkommen
- **Time** - Spielzeit
- **Special** - Besondere Erfolge

## API-Referenz

### ProgressionManager

**Hauptmethoden:**
```python
# XP hinzufügen
add_xp(source: str, multiplier: float = 1.0, player_stats: dict = None) -> dict

# Milestones prüfen
check_milestones(player_stats: dict) -> dict

# Alle Boni
get_all_bonuses() -> dict

# Zusammenfassung
get_progression_summary() -> dict

# Komplette Stats
get_complete_stats() -> dict

# Speichern/Laden
to_dict() -> dict
from_dict(data: dict)
```

### LevelSystem

```python
# XP hinzufügen
add_xp(source: str, multiplier: float = 1.0) -> tuple[int, bool, int]
add_xp_direct(xp_amount: int) -> tuple[int, bool, int]

# Infos
get_xp_to_next_level() -> int
get_xp_percentage() -> float
get_title() -> str
get_stats() -> dict
```

### SkillManager

```python
# Skill verbessern
upgrade_skill(skill_id: str) -> bool
can_upgrade_skill(skill_id: str) -> bool

# Skill abrufen
get_skill(skill_id: str) -> Skill

# Punkte hinzufügen
add_skill_points(points: int)
```

### UpgradeManager

```python
# Upgrade kaufen
buy_upgrade(upgrade_id: str, player_level: int, player_money: float) -> tuple[bool, str, float]
can_buy_upgrade(upgrade_id: str, player_level: int, player_money: float) -> tuple[bool, str]

# Upgrades abrufen
get_upgrade(upgrade_id: str) -> Upgrade
get_upgrades_by_category(category: str) -> list
get_owned_upgrades() -> list

# Effekte
get_total_effects() -> dict
```

### PerkManager

```python
# Perk freischalten
unlock_perk(perk_id: str, player_level: int) -> tuple[bool, str, int]
can_unlock_perk(perk_id: str, player_level: int) -> tuple[bool, str]

# Perks abrufen
get_perk(perk_id: str) -> Perk
get_perks_by_tier(tier: int) -> list
get_unlocked_perks() -> set

# Punkte hinzufügen
add_perk_points(points: int)

# Effekte
get_total_effects() -> dict
```

### MilestoneManager

```python
# Milestones checken
check_all_milestones(player_stats: dict) -> list
complete_milestone(milestone_id: str) -> dict

# Milestones abrufen
get_milestone(milestone_id: str) -> Milestone
get_milestones_by_category(category: str) -> list
get_completed_milestones() -> list

# Stats
get_stats() -> dict
get_category_stats() -> dict
```

## XP-Quellen

| Quelle | XP | Wann |
|--------|----|------|
| `bottle_collected` | 5 | Pro gesammelte Flasche |
| `bottle_returned` | 10 | Pro abgegebene Flasche |
| `rare_bottle_found` | 25 | Seltene Flasche gefunden |
| `epic_bottle_found` | 50 | Epische Flasche gefunden |
| `location_discovered` | 100 | Neue Location besucht |
| `milestone_achieved` | 200 | Achievement erreicht |
| `deal_successful` | 30 | Cannabis-Deal erfolgreich |
| `cannabis_sold` | 50 | Cannabis verkauft |
| `cannabis_grown` | 100 | Cannabis geerntet |
| `police_escaped` | 150 | Polizei entkommen |
| `story_completed` | 500 | Story-Event abgeschlossen |
| `quest_completed` | 250 | Quest erfüllt |

## Demo

```bash
# Demo ausführen
python3 src/progression/demo.py

# Oder vom Projekt-Root
python3 -m src.progression.demo
```

Die Demo zeigt alle Features in Aktion:
- Level-System und XP-Vergabe
- Skill-Verbesserungen
- Upgrade-Käufe
- Perk-Freischaltungen
- Milestone-Completion
- Kombinierte Boni

## Integration

### Mit dem Player-System

```python
class Player:
    def __init__(self):
        # ... existing code ...
        self.progression = ProgressionManager()

    def collect_bottles(self, bottles):
        added, not_added = self.inventory.add_bottles(bottles)

        if added > 0:
            self.total_bottles_collected += added

            # XP vergeben
            for _ in range(added):
                result = self.progression.add_xp(
                    "bottle_collected",
                    player_stats=self.get_stats()
                )

                # Level-Up behandeln
                if result['leveled_up']:
                    rewards = result['rewards']
                    if 'money' in rewards:
                        self.add_money(rewards['money'])
                    # ... Benachrichtigung anzeigen ...

                # Milestones behandeln
                if result.get('milestones_completed'):
                    for milestone_id in result['milestones_completed']:
                        # ... Benachrichtigung anzeigen ...
                        pass

        return added, not_added

    def get_stats(self):
        """Erweitere um Progression-relevante Stats"""
        stats = super().get_stats()
        stats.update({
            'level': self.progression.level_system.level,
            # ... weitere Stats ...
        })
        return stats

    def apply_progression_bonuses(self):
        """Wende Boni an"""
        bonuses = self.progression.get_all_bonuses()['total']

        # Inventar-Bonus
        self.inventory.max_size = MAX_INVENTORY_SIZE + bonuses.get('inventory_capacity', 0)

        # Energie-Bonus
        self.max_energy = MAX_ENERGY + bonuses.get('max_energy_bonus', 0)

        # ... weitere Boni ...
```

### Speichern/Laden

```python
# Speichern
def save_game(player):
    save_data = {
        'player': player.to_dict(),
        'progression': player.progression.to_dict()
    }
    with open('savegame.json', 'w') as f:
        json.dump(save_data, f)

# Laden
def load_game():
    with open('savegame.json', 'r') as f:
        save_data = json.load(f)

    player = Player()
    player.from_dict(save_data['player'])
    player.progression.from_dict(save_data['progression'])

    return player
```

## Balancing

### Skill-Punkte
- **Pro Level:** 1 Skill-Punkt
- **Aus Milestones:** ~50 Punkte total
- **Total bis Level 100:** ~150 Punkte
- **Benötigt für alles Max:** ~440 Punkte

→ **Spieler muss strategisch wählen!**

### Perk-Punkte
- **Alle 5 Level:** 1 Perk-Punkt
- **Aus Milestones:** ~30 Punkte
- **Total bis Level 100:** ~50 Punkte
- **Benötigt für alle Perks:** 46 Punkte

→ **Fast alles möglich, aber Prioritäten setzen!**

### Upgrade-Kosten
- **Gesamt für alle Upgrades:** ~25.000€
- **Verdient bis Level 50:** ~10.000-20.000€

→ **Langfristige Ziele, aber erreichbar!**

## Dateien

```
src/progression/
├── __init__.py          # ProgressionManager & Exports
├── level_system.py      # Level & XP (200 Zeilen)
├── skills.py            # Skills (470 Zeilen)
├── upgrades.py          # Upgrades (440 Zeilen)
├── perks.py             # Perks (530 Zeilen)
├── milestones.py        # Milestones (470 Zeilen)
├── demo.py              # Demo (300 Zeilen)
└── README.md            # Diese Datei
```

## Lizenz

Teil des Pfandtycoon-Projekts.

---

**Status:** ✅ Production-Ready
**Version:** 1.0
**Letzte Änderung:** 2025-11-13
