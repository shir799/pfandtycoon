"""
Pfandtycoon - Perk System
Verwaltet freischaltbare Perks und permanente Boni
"""


class Perk:
    """
    Repräsentiert einen einzelnen Perk
    """

    def __init__(self, id, name, description, tier, effects, requirements=None):
        """
        Initialisiert einen Perk

        Args:
            id (str): Eindeutige ID
            name (str): Name des Perks
            description (str): Beschreibung
            tier (int): Perk-Stufe (1-3)
            effects (dict): Effekte des Perks
            requirements (dict): Anforderungen
        """
        self.id = id
        self.name = name
        self.description = description
        self.tier = tier
        self.effects = effects
        self.requirements = requirements or {}
        self.unlocked = False

    def can_unlock(self, player_level, perk_points, unlocked_perks):
        """
        Prüft ob der Perk freigeschaltet werden kann

        Args:
            player_level (int): Level des Spielers
            perk_points (int): Verfügbare Perk-Punkte
            unlocked_perks (set): Set von IDs bereits freigeschalteter Perks

        Returns:
            tuple: (can_unlock, reason)
        """
        if self.unlocked:
            return False, "Bereits freigeschaltet"

        # Level-Anforderung
        required_level = self.requirements.get("level", 0)
        if player_level < required_level:
            return False, f"Level {required_level} benötigt"

        # Perk-Abhängigkeiten
        required_perks = self.requirements.get("perks", [])
        for req_perk in required_perks:
            if req_perk not in unlocked_perks:
                return False, f"Benötigt: {req_perk}"

        # Perk-Punkte prüfen
        if perk_points < self.tier:
            return False, f"{self.tier} Perk-Punkte benötigt"

        return True, "Kann freigeschaltet werden"

    def unlock(self):
        """
        Schaltet den Perk frei

        Returns:
            bool: True wenn erfolgreich
        """
        if self.unlocked:
            return False
        self.unlocked = True
        return True

    def get_effects(self):
        """
        Gibt die Effekte des Perks zurück

        Returns:
            dict: Effekte
        """
        return self.effects if self.unlocked else {}

    def to_dict(self):
        """Serialisiert den Perk"""
        return {
            "id": self.id,
            "unlocked": self.unlocked,
        }

    def from_dict(self, data):
        """Lädt den Perk aus Daten"""
        self.unlocked = data.get("unlocked", False)


class PerkManager:
    """
    Verwaltet alle Perks
    """

    def __init__(self):
        """Initialisiert den Perk-Manager"""
        self.perk_points = 0
        self.total_perk_points_earned = 0
        self.perks = {}
        self._init_perks()

    def _init_perks(self):
        """Initialisiert alle verfügbaren Perks"""

        # === TIER 1 PERKS (1 Punkt) ===

        # Sammler-Perks
        self.perks["bottle_magnet"] = Perk(
            id="bottle_magnet",
            name="Flaschen-Magnet",
            description="Du findest 10% mehr Flaschen bei jeder Suche",
            tier=1,
            effects={"bottle_find_bonus": 0.1},
            requirements={"level": 5}
        )

        self.perks["efficient_collector"] = Perk(
            id="efficient_collector",
            name="Effizienter Sammler",
            description="Sammeln kostet 15% weniger Energie",
            tier=1,
            effects={"collection_energy_reduction": 0.15},
            requirements={"level": 5}
        )

        self.perks["quick_hands"] = Perk(
            id="quick_hands",
            name="Flinke Hände",
            description="15% schnelleres Sammeln (weniger Zeit pro Suche)",
            tier=1,
            effects={"collection_speed": 0.15},
            requirements={"level": 5}
        )

        # Wirtschafts-Perks
        self.perks["penny_pincher"] = Perk(
            id="penny_pincher",
            name="Pfennigfuchser",
            description="10% Rabatt auf alle Upgrades",
            tier=1,
            effects={"upgrade_discount": 0.1},
            requirements={"level": 5}
        )

        self.perks["money_multiplier"] = Perk(
            id="money_multiplier",
            name="Geld-Multiplikator",
            description="Verdiene 10% mehr Geld aus allen Quellen",
            tier=1,
            effects={"money_bonus": 0.1},
            requirements={"level": 5}
        )

        # Energie-Perks
        self.perks["energetic"] = Perk(
            id="energetic",
            name="Energiegeladen",
            description="+20 maximale Energie",
            tier=1,
            effects={"max_energy_bonus": 20},
            requirements={"level": 5}
        )

        self.perks["fast_recovery"] = Perk(
            id="fast_recovery",
            name="Schnelle Erholung",
            description="25% schnellere Energie-Regeneration",
            tier=1,
            effects={"energy_regen_bonus": 0.25},
            requirements={"level": 5}
        )

        # === TIER 2 PERKS (2 Punkte) ===

        # Glücks-Perks
        self.perks["lucky_finder"] = Perk(
            id="lucky_finder",
            name="Glücksfinder",
            description="50% höhere Chance auf seltene Flaschen",
            tier=2,
            effects={"rare_find_bonus": 0.5},
            requirements={"level": 10, "perks": ["bottle_magnet"]}
        )

        self.perks["treasure_hunter"] = Perk(
            id="treasure_hunter",
            name="Schatzjäger",
            description="Chance auf 'Goldene Flaschen' mit 5x Wert",
            tier=2,
            effects={"golden_bottle_chance": 0.05},
            requirements={"level": 15, "perks": ["lucky_finder"]}
        )

        # Kapazitäts-Perks
        self.perks["strong_back"] = Perk(
            id="strong_back",
            name="Starker Rücken",
            description="+50 permanente Inventar-Kapazität",
            tier=2,
            effects={"inventory_bonus": 50},
            requirements={"level": 10}
        )

        self.perks["master_organizer"] = Perk(
            id="master_organizer",
            name="Organisations-Meister",
            description="Flaschen nehmen 20% weniger Platz ein",
            tier=2,
            effects={"bottle_weight_reduction": 0.2},
            requirements={"level": 15, "perks": ["strong_back"]}
        )

        # Cannabis-Perks
        self.perks["green_thumb"] = Perk(
            id="green_thumb",
            name="Grüner Daumen",
            description="Cannabis wächst 25% schneller",
            tier=2,
            effects={"cannabis_growth_speed": 0.25},
            requirements={"level": 12}
        )

        self.perks["master_grower"] = Perk(
            id="master_grower",
            name="Meister-Züchter",
            description="Cannabis-Ertrag +30%",
            tier=2,
            effects={"cannabis_yield_bonus": 0.3},
            requirements={"level": 18, "perks": ["green_thumb"]}
        )

        self.perks["smooth_talker"] = Perk(
            id="smooth_talker",
            name="Überredungskünstler",
            description="Cannabis-Verkaufspreise +20%",
            tier=2,
            effects={"cannabis_price_bonus": 0.2},
            requirements={"level": 15}
        )

        # Stealth-Perks
        self.perks["shadow_walker"] = Perk(
            id="shadow_walker",
            name="Schattenläufer",
            description="30% weniger Polizei-Aufmerksamkeit",
            tier=2,
            effects={"police_attention_reduction": 0.3},
            requirements={"level": 12}
        )

        self.perks["escape_artist"] = Perk(
            id="escape_artist",
            name="Flucht-Künstler",
            description="50% höhere Chance der Polizei zu entkommen",
            tier=2,
            effects={"escape_bonus": 0.5},
            requirements={"level": 20, "perks": ["shadow_walker"]}
        )

        # === TIER 3 PERKS (3 Punkte) - Ultimative Perks ===

        self.perks["bottle_god"] = Perk(
            id="bottle_god",
            name="Flaschen-Gott",
            description="Du findest immer mindestens eine seltene Flasche pro Suche",
            tier=3,
            effects={"guaranteed_rare": True},
            requirements={"level": 25, "perks": ["treasure_hunter", "lucky_finder"]}
        )

        self.perks["endless_energy"] = Perk(
            id="endless_energy",
            name="Endlose Energie",
            description="+100 maximale Energie und doppelte Regeneration",
            tier=3,
            effects={"max_energy_bonus": 100, "energy_regen_multiplier": 2.0},
            requirements={"level": 30, "perks": ["energetic", "fast_recovery"]}
        )

        self.perks["master_of_stealth"] = Perk(
            id="master_of_stealth",
            name="Stealth-Meister",
            description="Die Polizei findet dich quasi nie (80% Reduktion)",
            tier=3,
            effects={"police_detection_reduction": 0.8},
            requirements={"level": 35, "perks": ["escape_artist", "shadow_walker"]}
        )

        self.perks["cannabis_kingpin"] = Perk(
            id="cannabis_kingpin",
            name="Cannabis-Kingpin",
            description="Alle Cannabis-Boni werden verdoppelt",
            tier=3,
            effects={"cannabis_all_bonus": 2.0},
            requirements={"level": 40, "perks": ["master_grower", "smooth_talker"]}
        )

        self.perks["tycoon_status"] = Perk(
            id="tycoon_status",
            name="Tycoon-Status",
            description="50% mehr Geld aus allen Quellen und 30% XP Bonus",
            tier=3,
            effects={"money_bonus": 0.5, "xp_bonus": 0.3},
            requirements={"level": 50, "perks": ["money_multiplier"]}
        )

        self.perks["ultrapack"] = Perk(
            id="ultrapack",
            name="Ultra-Inventar",
            description="+200 Inventar-Kapazität und keine Gewichtsbeschränkung",
            tier=3,
            effects={"inventory_bonus": 200, "unlimited_weight": True},
            requirements={"level": 45, "perks": ["master_organizer", "strong_back"]}
        )

        # Special Combo Perks
        self.perks["perfect_balance"] = Perk(
            id="perfect_balance",
            name="Perfekte Balance",
            description="Kleine Boni auf alles: +15% Geld, +15% XP, +15% Flaschen, -15% Energie",
            tier=3,
            effects={
                "money_bonus": 0.15,
                "xp_bonus": 0.15,
                "bottle_find_bonus": 0.15,
                "energy_cost_reduction": 0.15
            },
            requirements={"level": 55}
        )

    def add_perk_points(self, points):
        """
        Fügt Perk-Punkte hinzu

        Args:
            points (int): Anzahl der Punkte
        """
        if points > 0:
            self.perk_points += points
            self.total_perk_points_earned += points

    def get_perk(self, perk_id):
        """
        Gibt einen Perk zurück

        Args:
            perk_id (str): ID des Perks

        Returns:
            Perk: Der Perk oder None
        """
        return self.perks.get(perk_id)

    def get_perks_by_tier(self, tier):
        """
        Gibt alle Perks einer Stufe zurück

        Args:
            tier (int): Perk-Stufe

        Returns:
            list: Liste von Perks
        """
        return [p for p in self.perks.values() if p.tier == tier]

    def get_unlocked_perks(self):
        """
        Gibt alle freigeschalteten Perks zurück

        Returns:
            set: Set von Perk-IDs
        """
        return {pid for pid, perk in self.perks.items() if perk.unlocked}

    def can_unlock_perk(self, perk_id, player_level):
        """
        Prüft ob ein Perk freigeschaltet werden kann

        Args:
            perk_id (str): ID des Perks
            player_level (int): Level des Spielers

        Returns:
            tuple: (can_unlock, reason)
        """
        perk = self.get_perk(perk_id)
        if not perk:
            return False, "Perk nicht gefunden"

        unlocked = self.get_unlocked_perks()
        return perk.can_unlock(player_level, self.perk_points, unlocked)

    def unlock_perk(self, perk_id, player_level):
        """
        Schaltet einen Perk frei

        Args:
            perk_id (str): ID des Perks
            player_level (int): Level des Spielers

        Returns:
            tuple: (success, message, cost)
        """
        perk = self.get_perk(perk_id)
        if not perk:
            return False, "Perk nicht gefunden", 0

        unlocked = self.get_unlocked_perks()
        can_unlock, reason = perk.can_unlock(player_level, self.perk_points, unlocked)

        if not can_unlock:
            return False, reason, 0

        if perk.unlock():
            self.perk_points -= perk.tier
            return True, f"{perk.name} freigeschaltet!", perk.tier

        return False, "Fehler beim Freischalten", 0

    def get_total_effects(self):
        """
        Gibt die kombinierten Effekte aller freigeschalteten Perks zurück

        Returns:
            dict: Kombinierte Effekte
        """
        effects = {}

        for perk in self.perks.values():
            if perk.unlocked:
                perk_effects = perk.get_effects()
                for key, value in perk_effects.items():
                    if key in effects:
                        # Additive Boni
                        if isinstance(value, (int, float)) and not isinstance(value, bool):
                            effects[key] += value
                        else:
                            effects[key] = value
                    else:
                        effects[key] = value

        return effects

    def get_stats(self):
        """
        Gibt Statistiken zurück

        Returns:
            dict: Statistiken
        """
        unlocked = self.get_unlocked_perks()

        return {
            "perk_points": self.perk_points,
            "total_perk_points_earned": self.total_perk_points_earned,
            "total_perks": len(self.perks),
            "unlocked_perks": len(unlocked),
            "tier1_unlocked": len([p for p in unlocked if self.perks[p].tier == 1]),
            "tier2_unlocked": len([p for p in unlocked if self.perks[p].tier == 2]),
            "tier3_unlocked": len([p for p in unlocked if self.perks[p].tier == 3]),
            "effects": self.get_total_effects(),
        }

    def to_dict(self):
        """Serialisiert den Perk-Manager"""
        return {
            "perk_points": self.perk_points,
            "total_perk_points_earned": self.total_perk_points_earned,
            "perks": {pid: perk.to_dict() for pid, perk in self.perks.items()}
        }

    def from_dict(self, data):
        """Lädt den Perk-Manager aus Daten"""
        self.perk_points = data.get("perk_points", 0)
        self.total_perk_points_earned = data.get("total_perk_points_earned", 0)

        perks_data = data.get("perks", {})
        for pid, perk_data in perks_data.items():
            if pid in self.perks:
                self.perks[pid].from_dict(perk_data)
