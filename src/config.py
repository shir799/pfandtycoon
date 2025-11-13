"""
Pfandtycoon - Spielkonfiguration
Enthält alle wichtigen Konstanten und Einstellungen für das Spiel
"""

# Fenster-Einstellungen
SCREEN_WIDTH = 1200
SCREEN_HEIGHT = 800
FPS = 60
TITLE = "Pfandtycoon - Sammle Pfandflaschen und werde reich!"

# Farben (RGB)
COLOR_WHITE = (255, 255, 255)
COLOR_BLACK = (0, 0, 0)
COLOR_GRAY = (128, 128, 128)
COLOR_LIGHT_GRAY = (200, 200, 200)
COLOR_DARK_GRAY = (50, 50, 50)
COLOR_GREEN = (34, 139, 34)
COLOR_RED = (220, 20, 60)
COLOR_BLUE = (30, 144, 255)
COLOR_YELLOW = (255, 215, 0)
COLOR_ORANGE = (255, 140, 0)
COLOR_PURPLE = (138, 43, 226)
COLOR_GOLD = (255, 215, 0)

# Tag/Nacht Farben
COLOR_DAY_SKY = (135, 206, 235)
COLOR_NIGHT_SKY = (25, 25, 112)
COLOR_DAWN_SKY = (255, 182, 193)

# Spieler-Einstellungen
STARTING_MONEY = 5.0  # Euro
MAX_ENERGY = 100
ENERGY_REGEN_PER_HOUR = 5
ENERGY_COST_SEARCH = 10
ENERGY_COST_TRAVEL = 15

# Zeit-Einstellungen
MINUTES_PER_SECOND = 10  # 10 Spielminuten = 1 echte Sekunde
HOURS_PER_DAY = 24
DAYS_OF_WEEK = ["Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag", "Sonntag"]

# Inventar-Einstellungen
MAX_INVENTORY_SIZE = 50

# Flaschentypen und ihre Werte (in Euro)
BOTTLE_TYPES = {
    "Einweg-Plastik (0.25€)": {
        "value": 0.25,
        "weight": 1,
        "rarity": 0.4,  # 40% Chance
        "color": COLOR_BLUE
    },
    "Mehrweg-Plastik (0.15€)": {
        "value": 0.15,
        "weight": 1,
        "rarity": 0.3,  # 30% Chance
        "color": COLOR_GREEN
    },
    "Glasflasche (0.08€)": {
        "value": 0.08,
        "weight": 2,
        "rarity": 0.2,  # 20% Chance
        "color": (139, 90, 43)  # Braun
    },
    "Bierflasche (0.08€)": {
        "value": 0.08,
        "weight": 2,
        "rarity": 0.15,  # 15% Chance
        "color": (160, 82, 45)  # Sienna
    },
    "Dose (0.25€)": {
        "value": 0.25,
        "weight": 1,
        "rarity": 0.35,  # 35% Chance
        "color": COLOR_GRAY
    },
    "Energy-Drink Dose (0.25€)": {
        "value": 0.25,
        "weight": 1,
        "rarity": 0.1,  # 10% Chance - selten
        "color": COLOR_PURPLE
    },
    "Champagner-Flasche (0.25€)": {
        "value": 0.25,
        "weight": 3,
        "rarity": 0.05,  # 5% Chance - sehr selten
        "color": COLOR_GOLD
    }
}

# Locations und ihre Eigenschaften
LOCATIONS = {
    "Zuhause": {
        "description": "Deine kleine Wohnung. Hier kannst du schlafen und dich ausruhen.",
        "search_enabled": False,
        "can_sleep": True,
        "travel_cost": 0,
        "bottle_spawn_rate": 0,
        "color": (139, 69, 19)
    },
    "Park": {
        "description": "Ein großer Park mit vielen Bänken. Viele Menschen entspannen hier.",
        "search_enabled": True,
        "can_sleep": False,
        "travel_cost": 5,
        "bottle_spawn_rate": 3,  # Mittlere Spawn-Rate
        "min_bottles": 1,
        "max_bottles": 4,
        "color": COLOR_GREEN
    },
    "Innenstadt": {
        "description": "Das Zentrum der Stadt. Viele Geschäfte und Menschen.",
        "search_enabled": True,
        "can_sleep": False,
        "travel_cost": 10,
        "bottle_spawn_rate": 5,  # Hohe Spawn-Rate
        "min_bottles": 2,
        "max_bottles": 6,
        "color": COLOR_GRAY
    },
    "Bahnhof": {
        "description": "Der Hauptbahnhof. Viele Reisende lassen hier Flaschen zurück.",
        "search_enabled": True,
        "can_sleep": False,
        "travel_cost": 15,
        "bottle_spawn_rate": 6,  # Sehr hohe Spawn-Rate
        "min_bottles": 3,
        "max_bottles": 8,
        "color": COLOR_RED
    },
    "Strand": {
        "description": "Ein schöner Strand am See. Am Wochenende sind viele Besucher hier.",
        "search_enabled": True,
        "can_sleep": False,
        "travel_cost": 20,
        "bottle_spawn_rate": 4,  # Mittlere bis hohe Spawn-Rate
        "min_bottles": 2,
        "max_bottles": 7,
        "bonus_weekend": 2,  # Bonus-Multiplikator am Wochenende
        "color": COLOR_YELLOW
    },
    "Festival-Gelände": {
        "description": "Ein Event-Gelände. Nach Veranstaltungen besonders lohnenswert!",
        "search_enabled": True,
        "can_sleep": False,
        "travel_cost": 25,
        "bottle_spawn_rate": 2,  # Normal niedrig
        "min_bottles": 1,
        "max_bottles": 3,
        "bonus_weekend": 5,  # Sehr hoher Wochenend-Bonus
        "color": COLOR_PURPLE
    },
    "Pfandautomat": {
        "description": "Der Pfandautomat im Supermarkt. Hier kannst du deine Flaschen abgeben.",
        "search_enabled": False,
        "can_sleep": False,
        "travel_cost": 10,
        "can_return_bottles": True,
        "bottle_spawn_rate": 0,
        "color": COLOR_BLUE
    }
}

# UI-Einstellungen
FONT_SIZE_LARGE = 32
FONT_SIZE_MEDIUM = 24
FONT_SIZE_SMALL = 18
FONT_SIZE_TINY = 14

BUTTON_WIDTH = 200
BUTTON_HEIGHT = 50
BUTTON_PADDING = 10

# Nachrichten-System
MESSAGE_DISPLAY_TIME = 3000  # Millisekunden
