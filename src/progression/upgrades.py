"""
Pfandtycoon - Upgrade System
Verwaltet kaufbare Verbesserungen für den Spieler
"""


class Upgrade:
    """
    Repräsentiert ein einzelnes Upgrade
    """

    def __init__(self, id, name, description, category, cost, requirements=None):
        """
        Initialisiert ein Upgrade

        Args:
            id (str): Eindeutige ID
            name (str): Name des Upgrades
            description (str): Beschreibung
            category (str): Kategorie (bag, transport, equipment, security)
            cost (float): Kosten in Euro
            requirements (dict): Anforderungen (level, other_upgrades, etc.)
        """
        self.id = id
        self.name = name
        self.description = description
        self.category = category
        self.cost = cost
        self.requirements = requirements or {}
        self.owned = False

    def can_buy(self, player_level, player_money, owned_upgrades):
        """
        Prüft ob das Upgrade gekauft werden kann

        Args:
            player_level (int): Level des Spielers
            player_money (float): Geld des Spielers
            owned_upgrades (set): Set von IDs bereits gekaufter Upgrades

        Returns:
            tuple: (can_buy, reason)
        """
        if self.owned:
            return False, "Bereits gekauft"

        # Level-Anforderung prüfen
        required_level = self.requirements.get("level", 0)
        if player_level < required_level:
            return False, f"Level {required_level} benötigt"

        # Upgrade-Abhängigkeiten prüfen
        required_upgrades = self.requirements.get("upgrades", [])
        for req_upgrade in required_upgrades:
            if req_upgrade not in owned_upgrades:
                return False, f"Benötigt: {req_upgrade}"

        # Geld prüfen
        if player_money < self.cost:
            return False, f"Nicht genug Geld ({self.cost:.2f}€ benötigt)"

        return True, "Kann gekauft werden"

    def buy(self):
        """
        Kauft das Upgrade

        Returns:
            bool: True wenn erfolgreich
        """
        if self.owned:
            return False
        self.owned = True
        return True

    def get_effect(self):
        """
        Gibt den Effekt des Upgrades zurück (wird von Subklassen überschrieben)

        Returns:
            dict: Effekt-Dictionary
        """
        return {}

    def to_dict(self):
        """Serialisiert das Upgrade"""
        return {
            "id": self.id,
            "owned": self.owned,
        }

    def from_dict(self, data):
        """Lädt das Upgrade aus Daten"""
        self.owned = data.get("owned", False)


class BagUpgrade(Upgrade):
    """
    Rucksack-Upgrade: Erhöht Inventar-Kapazität
    """

    def __init__(self, id, name, description, cost, capacity_bonus, requirements=None):
        super().__init__(id, name, description, "bag", cost, requirements)
        self.capacity_bonus = capacity_bonus

    def get_effect(self):
        return {"inventory_capacity": self.capacity_bonus}


class TransportUpgrade(Upgrade):
    """
    Transport-Upgrade: Reduziert Reisekosten und/oder Energie
    """

    def __init__(self, id, name, description, cost, travel_cost_reduction, energy_reduction, requirements=None):
        super().__init__(id, name, description, "transport", cost, requirements)
        self.travel_cost_reduction = travel_cost_reduction  # Prozent
        self.energy_reduction = energy_reduction  # Prozent

    def get_effect(self):
        return {
            "travel_cost_reduction": self.travel_cost_reduction,
            "travel_energy_reduction": self.energy_reduction,
        }


class EquipmentUpgrade(Upgrade):
    """
    Ausrüstungs-Upgrade: Verschiedene Boni
    """

    def __init__(self, id, name, description, cost, effects, requirements=None):
        super().__init__(id, name, description, "equipment", cost, requirements)
        self.effects = effects

    def get_effect(self):
        return self.effects


class SecurityUpgrade(Upgrade):
    """
    Sicherheits-Upgrade: Reduziert Polizei-Risiko
    """

    def __init__(self, id, name, description, cost, detection_reduction, requirements=None):
        super().__init__(id, name, description, "security", cost, requirements)
        self.detection_reduction = detection_reduction  # Prozent

    def get_effect(self):
        return {"police_detection_reduction": self.detection_reduction}


class UpgradeManager:
    """
    Verwaltet alle Upgrades
    """

    def __init__(self):
        """Initialisiert den Upgrade-Manager"""
        self.upgrades = {}
        self._init_upgrades()

    def _init_upgrades(self):
        """Initialisiert alle verfügbaren Upgrades"""

        # === RUCKSACK UPGRADES ===
        self.upgrades["small_backpack"] = BagUpgrade(
            id="small_backpack",
            name="Kleiner Rucksack",
            description="Ein einfacher Rucksack. +20 Inventar-Plätze",
            cost=100,
            capacity_bonus=20,
            requirements={"level": 2}
        )

        self.upgrades["medium_backpack"] = BagUpgrade(
            id="medium_backpack",
            name="Mittelgroßer Rucksack",
            description="Ein größerer Rucksack für mehr Flaschen. +50 Inventar-Plätze",
            cost=300,
            capacity_bonus=50,
            requirements={"level": 5, "upgrades": ["small_backpack"]}
        )

        self.upgrades["large_backpack"] = BagUpgrade(
            id="large_backpack",
            name="Großer Rucksack",
            description="Ein professioneller Rucksack. +100 Inventar-Plätze",
            cost=800,
            capacity_bonus=100,
            requirements={"level": 10, "upgrades": ["medium_backpack"]}
        )

        self.upgrades["mega_backpack"] = BagUpgrade(
            id="mega_backpack",
            name="Mega-Rucksack",
            description="Der ultimative Rucksack! +200 Inventar-Plätze",
            cost=2000,
            capacity_bonus=200,
            requirements={"level": 20, "upgrades": ["large_backpack"]}
        )

        # === TRANSPORT UPGRADES ===
        self.upgrades["skateboard"] = TransportUpgrade(
            id="skateboard",
            name="Skateboard",
            description="Ein einfaches Skateboard. -20% Reisekosten, -10% Energie",
            cost=150,
            travel_cost_reduction=0.2,
            energy_reduction=0.1,
            requirements={"level": 3}
        )

        self.upgrades["bicycle"] = TransportUpgrade(
            id="bicycle",
            name="Fahrrad",
            description="Ein gutes Fahrrad. -40% Reisekosten, -25% Energie",
            cost=500,
            travel_cost_reduction=0.4,
            energy_reduction=0.25,
            requirements={"level": 7, "upgrades": ["skateboard"]}
        )

        self.upgrades["ebike"] = TransportUpgrade(
            id="ebike",
            name="E-Bike",
            description="Ein elektrisches Fahrrad. -60% Reisekosten, -50% Energie",
            cost=1500,
            travel_cost_reduction=0.6,
            energy_reduction=0.5,
            requirements={"level": 15, "upgrades": ["bicycle"]}
        )

        self.upgrades["cargo_bike"] = TransportUpgrade(
            id="cargo_bike",
            name="Lastenfahrrad",
            description="Perfekt für viele Flaschen! -70% Reisekosten, -40% Energie, +30 Inventar",
            cost=2500,
            travel_cost_reduction=0.7,
            energy_reduction=0.4,
            requirements={"level": 25, "upgrades": ["ebike"]}
        )

        self.upgrades["van"] = TransportUpgrade(
            id="van",
            name="Lieferwagen",
            description="Der Traum jedes Pfandsammlers! -90% Reisekosten, -80% Energie, +100 Inventar",
            cost=8000,
            travel_cost_reduction=0.9,
            energy_reduction=0.8,
            requirements={"level": 40, "upgrades": ["cargo_bike"]}
        )

        # === AUSRÜSTUNGS UPGRADES ===
        self.upgrades["gloves"] = EquipmentUpgrade(
            id="gloves",
            name="Arbeitshandschuhe",
            description="Schützt deine Hände. +5% Sammel-Geschwindigkeit",
            cost=50,
            effects={"collection_speed": 0.05},
            requirements={"level": 1}
        )

        self.upgrades["headlamp"] = EquipmentUpgrade(
            id="headlamp",
            name="Stirnlampe",
            description="Sammle auch nachts! +10% Flaschen nachts",
            cost=80,
            effects={"night_bonus": 0.1},
            requirements={"level": 4}
        )

        self.upgrades["metal_detector"] = EquipmentUpgrade(
            id="metal_detector",
            name="Metalldetektor",
            description="Finde verborgene Dosen! +20% Chance auf Dosen",
            cost=400,
            effects={"can_find_bonus": 0.2},
            requirements={"level": 8}
        )

        self.upgrades["bottle_scanner"] = EquipmentUpgrade(
            id="bottle_scanner",
            name="Flaschen-Scanner",
            description="High-Tech Ausrüstung! +15% Glück, +10% mehr Flaschen",
            cost=1200,
            effects={"luck": 0.15, "bottle_bonus": 0.1},
            requirements={"level": 18}
        )

        self.upgrades["lucky_charm"] = EquipmentUpgrade(
            id="lucky_charm",
            name="Glücksbringer",
            description="Erhöht dein Glück massiv! +25% Glück",
            cost=2000,
            effects={"luck": 0.25},
            requirements={"level": 30}
        )

        # === SICHERHEITS UPGRADES (für Cannabis) ===
        self.upgrades["fake_id"] = SecurityUpgrade(
            id="fake_id",
            name="Gefälschter Ausweis",
            description="Reduziert Verdacht. -10% Entdeckungs-Risiko",
            cost=200,
            detection_reduction=0.1,
            requirements={"level": 5}
        )

        self.upgrades["burner_phone"] = SecurityUpgrade(
            id="burner_phone",
            name="Wegwerf-Handy",
            description="Für sichere Deals. -20% Entdeckungs-Risiko",
            cost=500,
            detection_reduction=0.2,
            requirements={"level": 10, "upgrades": ["fake_id"]}
        )

        self.upgrades["security_system"] = SecurityUpgrade(
            id="security_system",
            name="Sicherheitssystem",
            description="Überwachung deiner Grow-Op. -30% Entdeckungs-Risiko",
            cost=1500,
            detection_reduction=0.3,
            requirements={"level": 20, "upgrades": ["burner_phone"]}
        )

        self.upgrades["hidden_room"] = SecurityUpgrade(
            id="hidden_room",
            name="Versteckter Raum",
            description="Geheimer Grow-Raum. -50% Entdeckungs-Risiko",
            cost=5000,
            detection_reduction=0.5,
            requirements={"level": 35, "upgrades": ["security_system"]}
        )

    def get_upgrade(self, upgrade_id):
        """
        Gibt ein Upgrade zurück

        Args:
            upgrade_id (str): ID des Upgrades

        Returns:
            Upgrade: Das Upgrade oder None
        """
        return self.upgrades.get(upgrade_id)

    def get_upgrades_by_category(self, category):
        """
        Gibt alle Upgrades einer Kategorie zurück

        Args:
            category (str): Kategorie

        Returns:
            list: Liste von Upgrades
        """
        return [u for u in self.upgrades.values() if u.category == category]

    def get_all_upgrades(self):
        """
        Gibt alle Upgrades zurück

        Returns:
            dict: Alle Upgrades
        """
        return self.upgrades

    def get_owned_upgrades(self):
        """
        Gibt alle gekauften Upgrades zurück

        Returns:
            list: Liste von Upgrade-IDs
        """
        return [uid for uid, upgrade in self.upgrades.items() if upgrade.owned]

    def can_buy_upgrade(self, upgrade_id, player_level, player_money):
        """
        Prüft ob ein Upgrade gekauft werden kann

        Args:
            upgrade_id (str): ID des Upgrades
            player_level (int): Level des Spielers
            player_money (float): Geld des Spielers

        Returns:
            tuple: (can_buy, reason)
        """
        upgrade = self.get_upgrade(upgrade_id)
        if not upgrade:
            return False, "Upgrade nicht gefunden"

        owned = set(self.get_owned_upgrades())
        return upgrade.can_buy(player_level, player_money, owned)

    def buy_upgrade(self, upgrade_id, player_level, player_money):
        """
        Kauft ein Upgrade

        Args:
            upgrade_id (str): ID des Upgrades
            player_level (int): Level des Spielers
            player_money (float): Geld des Spielers

        Returns:
            tuple: (success, message, cost)
        """
        upgrade = self.get_upgrade(upgrade_id)
        if not upgrade:
            return False, "Upgrade nicht gefunden", 0

        owned = set(self.get_owned_upgrades())
        can_buy, reason = upgrade.can_buy(player_level, player_money, owned)

        if not can_buy:
            return False, reason, 0

        if upgrade.buy():
            return True, f"{upgrade.name} gekauft!", upgrade.cost

        return False, "Fehler beim Kauf", 0

    def get_total_effects(self):
        """
        Gibt die kombinierten Effekte aller gekauften Upgrades zurück

        Returns:
            dict: Kombinierte Effekte
        """
        effects = {
            "inventory_capacity": 0,
            "travel_cost_reduction": 0,
            "travel_energy_reduction": 0,
            "collection_speed": 0,
            "night_bonus": 0,
            "can_find_bonus": 0,
            "luck": 0,
            "bottle_bonus": 0,
            "police_detection_reduction": 0,
        }

        for upgrade in self.upgrades.values():
            if upgrade.owned:
                upgrade_effects = upgrade.get_effect()
                for key, value in upgrade_effects.items():
                    if key in effects:
                        effects[key] += value
                    else:
                        effects[key] = value

        return effects

    def get_stats(self):
        """
        Gibt Statistiken zurück

        Returns:
            dict: Statistiken
        """
        owned = self.get_owned_upgrades()
        total_spent = sum(self.upgrades[uid].cost for uid in owned)

        return {
            "total_upgrades": len(self.upgrades),
            "owned_upgrades": len(owned),
            "total_spent": total_spent,
            "effects": self.get_total_effects(),
        }

    def to_dict(self):
        """Serialisiert den Upgrade-Manager"""
        return {
            "upgrades": {uid: upgrade.to_dict() for uid, upgrade in self.upgrades.items()}
        }

    def from_dict(self, data):
        """Lädt den Upgrade-Manager aus Daten"""
        upgrades_data = data.get("upgrades", {})
        for uid, upgrade_data in upgrades_data.items():
            if uid in self.upgrades:
                self.upgrades[uid].from_dict(upgrade_data)
