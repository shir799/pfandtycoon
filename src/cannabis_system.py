"""
Haupt-Cannabis-System für Pfandtycoon
Integriert Anbau, Verkauf, Polizei und alle anderen Systeme
"""
from typing import Optional, List, Tuple
import random

from strains import StrainDatabase, CannabisProduct, Strain, QualityLevel
from growing import GrowingManager, GrowSpace, Plant, EquipmentShop, GrowEquipment
from dealing import DealingManager, CustomerDatabase, Deal, LocationManager
from police import PoliceSystem, StealthShop, RiskCalculator


class CannabisSystem:
    """Haupt-System das alles zusammenführt"""

    def __init__(self):
        self.growing_manager = GrowingManager()
        self.dealing_manager = DealingManager()
        self.police_system = PoliceSystem()

        self.current_day = 0
        self.money = 0.0
        self.started = False

        # Tutorial-Status
        self.tutorial_completed = False
        self.first_harvest = False
        self.first_sale = False

    def start_operation(self, starting_money: float):
        """Starte Cannabis-Operation"""
        self.started = True
        self.money = starting_money

        # Starte mit kleinem Grow-Space
        starter_space = GrowSpace("Schrank", max_plants=2)
        self.growing_manager.add_grow_space(starter_space)

        # Schalte ersten Kunden frei
        self.dealing_manager.unlock_customer("student", self.current_day)

    def advance_day(self) -> List[str]:
        """
        Lasse einen Tag vergehen
        Returns: Liste von Events die passiert sind
        """
        self.current_day += 1
        events = []

        # Update Pflanzen
        self.growing_manager.update_all_plants(days=1)

        # Polizei-System
        self.police_system.natural_heat_decay()

        # Berechne Polizei-Risiko
        smell_level = self.growing_manager.get_total_smell_level()
        plant_count = len(self.growing_manager.get_all_plants())

        if plant_count > 0:
            # Heat erhöht sich basierend auf Geruch
            heat_increase = RiskCalculator.calculate_growing_risk(
                plant_count,
                smell_level,
                self.police_system.get_total_heat_reduction()
            )
            self.police_system.increase_heat(heat_increase / 10, "growing")

        # Prüfe auf Polizei-Events
        is_raid, event = self.police_system.check_for_raid(self.current_day)

        if event:
            events.append(f"🚨 POLIZEI-EVENT: {event.description}")

            if is_raid:
                # Handle Raid
                consequences = self._handle_raid(event.severity)
                events.append(self._format_raid_consequences(consequences))

        # Zufällige Events
        if random.random() < 0.1:  # 10% Chance
            random_event = self._generate_random_event()
            if random_event:
                events.append(random_event)

        # Neue Kunden möglich
        if self.dealing_manager.reputation > 20 and random.random() < 0.05:
            new_customer = self._unlock_random_customer()
            if new_customer:
                events.append(f"📱 Neuer Kunde: {new_customer.name} - {new_customer.description}")

        return events

    def _handle_raid(self, severity: int) -> dict:
        """Handle Polizei-Raid"""
        plants = self.growing_manager.get_all_plants()
        inventory_value = sum(p.get_value() for p in self.growing_manager.inventory)

        consequences = self.police_system.handle_raid_consequences(
            severity,
            self.money,
            len(plants),
            inventory_value
        )

        # Wende Konsequenzen an
        if consequences["plants_lost"] > 0:
            plants_to_remove = plants[:consequences["plants_lost"]]
            for plant in plants_to_remove:
                plant.grow_space.remove_plant(plant)

        if consequences["inventory_lost"] > 0:
            # Entferne Inventar
            self.growing_manager.inventory.clear()

        self.money -= consequences["money_lost"]
        self.money -= consequences["fine"]
        self.money = max(0, self.money)

        return consequences

    def _format_raid_consequences(self, consequences: dict) -> str:
        """Formatiere Raid-Konsequenzen als String"""
        msg = "\n=== RAID-KONSEQUENZEN ===\n"

        if consequences["arrested"]:
            msg += f"❌ VERHAFTET! {consequences['jail_time']} Tage Gefängnis!\n"

        if consequences["plants_lost"] > 0:
            msg += f"🌱 {consequences['plants_lost']} Pflanzen beschlagnahmt!\n"

        if consequences["inventory_lost"] > 0:
            msg += f"💰 Inventar im Wert von €{consequences['inventory_lost']:.2f} verloren!\n"

        if consequences["money_lost"] > 0:
            msg += f"💸 €{consequences['money_lost']:.2f} konfisziert!\n"

        if consequences["fine"] > 0:
            msg += f"⚖️  Strafe: €{consequences['fine']:.2f}\n"

        return msg

    def _generate_random_event(self) -> Optional[str]:
        """Generiere zufälliges Event"""
        events = [
            ("Nachbar hat dich misstrauisch angeschaut...", 2),
            ("Stromrechnung ist verdächtig hoch!", 1),
            ("Perfektes Wetter für die Pflanzen!", 0),
            ("Ein Freund fragt ob du 'was hast'...", 1),
            ("Polizei-Sirene in der Nähe - falscher Alarm", 3),
        ]

        text, heat = random.choice(events)
        if heat > 0:
            self.police_system.increase_heat(heat, "random_event")

        return f"📰 {text}"

    def _unlock_random_customer(self) -> Optional:
        """Schalte zufälligen neuen Kunden frei"""
        all_customers = CustomerDatabase.CUSTOMERS
        active_ids = set(self.dealing_manager.active_customers.keys())

        available = [cid for cid in all_customers.keys() if cid not in active_ids]

        if available:
            customer_id = random.choice(available)
            self.dealing_manager.unlock_customer(customer_id, self.current_day)
            return CustomerDatabase.get_customer(customer_id)

        return None

    # === ANBAU-FUNKTIONEN ===

    def buy_seeds(self, strain: Strain, amount: int = 1) -> bool:
        """Kaufe Samen"""
        cost = strain.seed_price * amount

        if self.money >= cost:
            self.money -= cost
            self.growing_manager.add_seeds(strain, amount)
            return True
        return False

    def plant_seed(self, strain: Strain, grow_space_index: int = 0) -> Optional[Plant]:
        """Pflanze einen Samen"""
        if grow_space_index >= len(self.growing_manager.grow_spaces):
            return None

        space = self.growing_manager.grow_spaces[grow_space_index]
        plant = self.growing_manager.plant_seed(strain, space)

        if plant and not self.first_harvest:
            # Tutorial-Hilfe
            return plant

        return plant

    def water_plant(self, plant: Plant) -> bool:
        """Pflanze gießen"""
        return plant.water()

    def feed_plant(self, plant: Plant) -> bool:
        """Pflanze düngen"""
        return plant.feed()

    def harvest_plant(self, plant: Plant) -> Optional[CannabisProduct]:
        """Pflanze ernten"""
        product = self.growing_manager.harvest_plant(plant)

        if product and not self.first_harvest:
            self.first_harvest = True

        return product

    def buy_equipment(self, equipment_id: str, grow_space_index: int = 0) -> bool:
        """Kaufe Ausrüstung"""
        equipment = EquipmentShop.EQUIPMENT.get(equipment_id)

        if not equipment:
            return False

        if self.money >= equipment.price:
            self.money -= equipment.price

            if grow_space_index < len(self.growing_manager.grow_spaces):
                space = self.growing_manager.grow_spaces[grow_space_index]
                space.add_equipment(equipment)
                return True

        return False

    def buy_grow_space(self, name: str, max_plants: int, cost: float) -> bool:
        """Kaufe neuen Grow-Space"""
        if self.money >= cost:
            self.money -= cost
            space = GrowSpace(name, max_plants)
            self.growing_manager.add_grow_space(space)
            return True
        return False

    # === VERKAUFS-FUNKTIONEN ===

    def create_deal(self, customer_id: str, product_index: int, location: str) -> Optional[Deal]:
        """Erstelle Deal mit Kunde"""
        if product_index >= len(self.growing_manager.inventory):
            return None

        product = self.growing_manager.inventory[product_index]
        deal = self.dealing_manager.create_deal(customer_id, product, location, self.current_day)

        return deal

    def negotiate_deal(self, deal: Deal, asking_price: float) -> Tuple[bool, float, str]:
        """Verhandle Preis"""
        return deal.negotiate_price(asking_price)

    def complete_deal(self, deal: Deal, customer_id: str, product_index: int) -> Tuple[bool, str]:
        """Schließe Deal ab"""
        if not deal.completed:
            return False, "Deal wurde nicht akzeptiert!"

        if product_index >= len(self.growing_manager.inventory):
            return False, "Produkt nicht mehr verfügbar!"

        # Entferne Produkt aus Inventar
        product = self.growing_manager.inventory.pop(product_index)

        # Complete Deal
        money, heat = self.dealing_manager.complete_deal(deal, customer_id, self.current_day)

        self.money += money
        self.police_system.increase_heat(heat, "dealing")

        if not self.first_sale:
            self.first_sale = True

        return True, f"Deal abgeschlossen! +€{money:.2f} (Heat: +{heat:.1f})"

    # === STEALTH-FUNKTIONEN ===

    def buy_stealth_upgrade(self, upgrade_id: str) -> bool:
        """Kaufe Stealth-Upgrade"""
        upgrade = StealthShop.UPGRADES.get(upgrade_id)

        if not upgrade:
            return False

        if self.money >= upgrade.price:
            self.money -= upgrade.price
            self.police_system.add_stealth_upgrade(upgrade)
            return True

        return False

    # === STATUS UND INFO ===

    def get_growing_status(self) -> str:
        """Hole Anbau-Status"""
        plants = self.growing_manager.get_all_plants()

        status = f"""
=== ANBAU-STATUS ===
Tag: {self.current_day}
Geld: €{self.money:.2f}

Grow-Spaces: {len(self.growing_manager.grow_spaces)}
Aktive Pflanzen: {len(plants)}
Inventar: {len(self.growing_manager.inventory)} Produkte

Samen:
"""
        for strain_id, count in self.growing_manager.seeds.items():
            status += f"  - {strain_id}: {count}\n"

        if plants:
            status += "\nPflanzen:\n"
            for i, plant in enumerate(plants):
                status += f"\n{i+1}. {plant.get_status()}\n"

        if self.growing_manager.inventory:
            status += "\nInventar:\n"
            for i, product in enumerate(self.growing_manager.inventory):
                status += f"  {i+1}. {product.get_description()}\n"

        # Geruchslevel
        smell = self.growing_manager.get_total_smell_level()
        status += f"\nGeruchslevel: {smell:.1f}\n"

        return status

    def get_dealing_status(self) -> str:
        """Hole Verkaufs-Status"""
        stats = self.dealing_manager.get_statistics()
        available = self.dealing_manager.get_available_customers(self.current_day)

        status = f"""
=== VERKAUFS-STATUS ===
Reputation: {stats['reputation']:.1f}/100
Aktive Kunden: {stats['active_customers']}

Statistiken:
- Total Deals: {stats['total_deals']}
- Verdientes Geld: €{stats['total_money']:.2f}
- Verkaufte Menge: {stats['total_amount_sold']:.1f}g
- Durchschnitt/Deal: €{stats['avg_deal_value']:.2f}

Verfügbare Kunden (heute):
"""
        if available:
            for customer_id, customer in available:
                demand = self.dealing_manager.get_customer_demand(customer_id)
                status += f"\n- {customer.name}: {customer.description}\n"
                status += f"  Will: ~{demand['desired_amount']:.0f}g (bevorzugt: {demand['preferred_strain']})\n"
                status += f"  Trust: {demand['trust']:.0%}, Risiko: {customer.risk_level:.0%}\n"
        else:
            status += "  Keine Kunden heute verfügbar\n"

        return status

    def get_police_status(self) -> str:
        """Hole Polizei-Status"""
        return self.police_system.get_status_report()

    def get_full_status(self) -> str:
        """Kompletter Status-Report"""
        return f"""
{'='*50}
PFANDTYCOON - CANNABIS EDITION
Tag: {self.current_day} | Geld: €{self.money:.2f}
{'='*50}

{self.get_growing_status()}

{self.get_dealing_status()}

{self.get_police_status()}
"""

    def get_strain_catalog(self, starter_only: bool = False) -> str:
        """Hole Sorten-Katalog"""
        if starter_only:
            strains = StrainDatabase.get_starter_strains()
            title = "=== ANFÄNGER-SORTEN ==="
        else:
            strains = StrainDatabase.get_all_strains()
            title = "=== ALLE SORTEN ==="

        catalog = f"\n{title}\n\n"

        for strain_id, strain in strains.items():
            catalog += f"{strain.name}\n"
            catalog += f"  Preis/g: €{strain.base_price:.2f} | Samen: €{strain.seed_price:.2f}\n"
            catalog += f"  Ertrag: {strain.yield_per_plant:.0f}g | Wachstumszeit: {strain.grow_time} Tage\n"
            catalog += f"  THC: {strain.thc_content}% | Schwierigkeit: {strain.difficulty}/5\n"
            catalog += f"  Geruch: {strain.smell_intensity}/5 (höher = mehr Polizei-Risiko)\n"
            catalog += f"  {strain.description}\n"

            # Potential Profit
            potential_value = strain.base_price * strain.yield_per_plant
            roi = ((potential_value - strain.seed_price) / strain.seed_price) * 100
            catalog += f"  💰 Potenzieller Wert: €{potential_value:.2f} (ROI: {roi:.0f}%)\n"
            catalog += "\n"

        return catalog

    def get_equipment_shop(self) -> str:
        """Hole Equipment-Shop"""
        shop = "\n=== EQUIPMENT-SHOP ===\n\n"

        for eq_id, equipment in EquipmentShop.EQUIPMENT.items():
            shop += f"{equipment.name} - €{equipment.price:.2f}\n"
            shop += f"  {equipment.description}\n"
            shop += f"  Qualität: +{equipment.quality_bonus:.0f} | Ertrag: x{equipment.yield_bonus:.1f}\n"
            shop += f"  Geruch-Reduzierung: {equipment.smell_reduction*100:.0f}%\n"
            shop += "\n"

        return shop

    def get_stealth_shop(self) -> str:
        """Hole Stealth-Shop"""
        shop = "\n=== STEALTH-UPGRADES ===\n\n"

        for up_id, upgrade in StealthShop.UPGRADES.items():
            shop += f"{upgrade.name} - €{upgrade.price:.2f}\n"
            shop += f"  {upgrade.description}\n"
            shop += f"  Heat-Reduzierung: {upgrade.heat_reduction*100:.0f}%\n"
            shop += "\n"

        return shop
