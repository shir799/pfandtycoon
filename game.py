"""
PFANDTYCOON - Das ultimative Flaschen- und Cannabis-Tycoon-Spiel
"""
import os
import sys

# Füge src zum Python-Path hinzu
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from cannabis_system import CannabisSystem
from bottle_system import BottleSystem
from strains import StrainDatabase
from growing import EquipmentShop
from dealing import CustomerDatabase, LocationManager
from police import StealthShop


class Game:
    """Haupt-Spiel-Klasse"""

    def __init__(self):
        self.cannabis_system = CannabisSystem()
        self.bottle_system = BottleSystem()

        self.day = 0
        self.money = 100.0  # Startgeld
        self.game_over = False

        # Unlock-Status
        self.cannabis_unlocked = False
        self.tutorial_shown = False

    def start(self):
        """Starte das Spiel"""
        self.show_intro()

        while not self.game_over:
            self.show_main_menu()

    def show_intro(self):
        """Zeige Intro"""
        print("""
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║              WILLKOMMEN ZU PFANDTYCOON                    ║
║                                                           ║
║     Vom Flaschensammler zum Cannabis-Imperium?            ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝

Du bist pleite, aber motiviert!

Du kannst auf zwei Wegen Geld verdienen:

1. 💚 DER EHRLICHE WEG 💚
   Sammle Pfandflaschen, bring sie zum Automaten.
   Langsam aber sicher. Völlig legal!

2. 🌿 DER RISKANTE WEG 🌿
   Baue Cannabis an und verkaufe es.
   Viel mehr Geld, aber Polizei-Risiko!

Du startest mit €100.
Cannabis-Operation kostet €500 zum Starten.

Viel Erfolg!
""")
        input("\n[Enter drücken zum Starten]")

    def show_main_menu(self):
        """Hauptmenü"""
        os.system('clear' if os.name == 'posix' else 'cls')

        print(f"""
╔═══════════════════════════════════════════════════════════╗
║  PFANDTYCOON - Tag {self.day}
║  Geld: €{self.money:.2f}
╚═══════════════════════════════════════════════════════════╝

=== HAUPTMENÜ ===

PFANDFLASCHEN (Ehrlich):
  [1] Flaschen sammeln
  [2] Flaschen zurückgeben
  [3] Sammel-Orte ansehen

""")

        if self.cannabis_unlocked:
            print("""CANNABIS-OPERATION (Riskant):
  [4] Anbau verwalten
  [5] Verkaufen/Dealen
  [6] Shops (Seeds, Equipment, Stealth)
  [7] Status ansehen
""")
        else:
            print(f"""CANNABIS-OPERATION:
  [4] Cannabis-Operation starten (€500) {'❌ Zu wenig Geld' if self.money < 500 else '✓ Verfügbar'}
""")

        print("""
ALLGEMEIN:
  [8] Tag weitergehen
  [9] Vollständiger Status
  [0] Spiel beenden

Wähle eine Option: """, end='')

        choice = input().strip()
        self.handle_main_choice(choice)

    def handle_main_choice(self, choice: str):
        """Handle Hauptmenü-Auswahl"""
        if choice == '1':
            self.collect_bottles_menu()
        elif choice == '2':
            self.return_bottles()
        elif choice == '3':
            self.show_locations()
        elif choice == '4':
            if self.cannabis_unlocked:
                self.growing_menu()
            else:
                self.start_cannabis_operation()
        elif choice == '5' and self.cannabis_unlocked:
            self.dealing_menu()
        elif choice == '6' and self.cannabis_unlocked:
            self.shop_menu()
        elif choice == '7' and self.cannabis_unlocked:
            self.show_cannabis_status()
        elif choice == '8':
            self.advance_day()
        elif choice == '9':
            self.show_full_status()
        elif choice == '0':
            self.game_over = True
            print("\nDanke fürs Spielen!")
        else:
            print("Ungültige Option!")
            input("\n[Enter]")

    # === PFANDFLASCHEN-MENÜS ===

    def collect_bottles_menu(self):
        """Flaschen sammeln"""
        os.system('clear' if os.name == 'posix' else 'cls')

        print(self.bottle_system.get_locations())

        print("""
Wo möchtest du sammeln?
[1] Stadtpark
[2] Festival-Gelände
[3] Müllcontainer
[4] Straßen/Gehwege
[5] Supermarkt-Parkplatz
[6] Stadion (nach Spiel)
[0] Zurück

Wähle: """, end='')

        choice = input().strip()

        location_map = {
            '1': 'park',
            '2': 'festival',
            '3': 'containers',
            '4': 'street',
            '5': 'supermarket',
            '6': 'stadium'
        }

        if choice in location_map:
            bottles, text = self.bottle_system.collect_bottles(location_map[choice])
            print(f"\n{text}")
            input("\n[Enter]")

    def return_bottles(self):
        """Flaschen zurückgeben"""
        money, text = self.bottle_system.return_bottles()
        self.money += money

        print(text)
        input("\n[Enter]")

    def show_locations(self):
        """Zeige Locations"""
        print(self.bottle_system.get_locations())
        input("\n[Enter]")

    # === CANNABIS-MENÜS ===

    def start_cannabis_operation(self):
        """Starte Cannabis-Operation"""
        if self.money < 500:
            print("\n❌ Du brauchst €500 um zu starten!")
            input("\n[Enter]")
            return

        print("""
⚠️  WARNUNG ⚠️

Du bist dabei, eine Cannabis-Operation zu starten!

Das bedeutet:
- Viel mehr Geld verdienen
- Aber: POLIZEI-RISIKO!
- Razzien möglich
- Verhaftung möglich
- Pflanzen können beschlagnahmt werden

Bist du sicher?

[J] Ja, starte Operation
[N] Nein, zurück

Wähle: """, end='')

        choice = input().strip().upper()

        if choice == 'J':
            self.money -= 500
            self.cannabis_system.start_operation(0)
            self.cannabis_unlocked = True

            print("""
✓ Cannabis-Operation gestartet!

Du hast jetzt:
- Einen kleinen Grow-Space (2 Pflanzen)
- Deinen ersten Kunden

Du brauchst jetzt:
- Samen kaufen
- Pflanzen
- Warten und pflegen
- Ernten
- Verkaufen!

Viel Erfolg (und pass auf die Polizei auf)!
""")
            input("\n[Enter]")

    def growing_menu(self):
        """Anbau-Menü"""
        os.system('clear' if os.name == 'posix' else 'cls')

        print(self.cannabis_system.get_growing_status())

        print("""
=== ANBAU-MENÜ ===
[1] Samen pflanzen
[2] Pflanzen pflegen (gießen/düngen)
[3] Pflanze ernten
[4] Samen kaufen
[0] Zurück

Wähle: """, end='')

        choice = input().strip()

        if choice == '1':
            self.plant_seed_menu()
        elif choice == '2':
            self.care_plants_menu()
        elif choice == '3':
            self.harvest_menu()
        elif choice == '4':
            self.buy_seeds_menu()

    def plant_seed_menu(self):
        """Samen pflanzen"""
        print("\n=== SAMEN PFLANZEN ===\n")

        if not self.cannabis_system.growing_manager.seeds:
            print("Du hast keine Samen!")
            input("\n[Enter]")
            return

        print("Verfügbare Samen:")
        seed_list = list(self.cannabis_system.growing_manager.seeds.items())

        for i, (strain_id, count) in enumerate(seed_list):
            strain = StrainDatabase.get_strain(strain_id)
            if strain and count > 0:
                print(f"[{i+1}] {strain.name} ({count} Samen)")

        print("\nWelche Sorte pflanzen? (0 = Zurück): ", end='')
        choice = input().strip()

        try:
            idx = int(choice) - 1
            if 0 <= idx < len(seed_list):
                strain_id = seed_list[idx][0]
                strain = StrainDatabase.get_strain(strain_id)

                plant = self.cannabis_system.plant_seed(strain, 0)

                if plant:
                    print(f"\n✓ {strain.name} gepflanzt!")
                else:
                    print("\n❌ Kein Platz oder keine Samen!")
        except:
            pass

        input("\n[Enter]")

    def care_plants_menu(self):
        """Pflanzen pflegen"""
        plants = self.cannabis_system.growing_manager.get_all_plants()

        if not plants:
            print("\nKeine Pflanzen vorhanden!")
            input("\n[Enter]")
            return

        print("\n=== PFLANZEN PFLEGEN ===\n")

        for i, plant in enumerate(plants):
            print(f"[{i+1}] {plant.strain.name} - Gesundheit: {plant.health:.1f}%")
            print(f"     Gegossen: {'✓' if plant.watered_today else '❌'} | Gedüngt: {'✓' if plant.fed_today else '❌'}")

        print("\nWelche Pflanze? (0 = Zurück): ", end='')
        choice = input().strip()

        try:
            idx = int(choice) - 1
            if 0 <= idx < len(plants):
                plant = plants[idx]

                print(f"\n{plant.get_status()}")
                print("\n[1] Gießen")
                print("[2] Düngen")
                print("[3] Beides")
                print("[0] Zurück")

                action = input("\nWähle: ").strip()

                if action in ['1', '3']:
                    if plant.water():
                        print("✓ Gegossen!")
                    else:
                        print("Schon heute gegossen!")

                if action in ['2', '3']:
                    if plant.feed():
                        print("✓ Gedüngt!")
                    else:
                        print("Schon heute gedüngt!")
        except:
            pass

        input("\n[Enter]")

    def harvest_menu(self):
        """Ernte-Menü"""
        plants = self.cannabis_system.growing_manager.get_all_plants()
        ready_plants = [p for p in plants if p.harvest_ready]

        if not ready_plants:
            print("\nKeine Pflanzen bereit zur Ernte!")
            input("\n[Enter]")
            return

        print("\n=== ERNTEREIFE PFLANZEN ===\n")

        for i, plant in enumerate(ready_plants):
            print(f"[{i+1}] {plant.strain.name} - Gesundheit: {plant.health:.1f}%")

        print("\nWelche ernten? (0 = Zurück): ", end='')
        choice = input().strip()

        try:
            idx = int(choice) - 1
            if 0 <= idx < len(ready_plants):
                plant = ready_plants[idx]
                product = self.cannabis_system.harvest_plant(plant)

                if product:
                    print(f"\n🌿 ERNTE! 🌿")
                    print(product.get_description())
                    print(f"\n✓ Zum Inventar hinzugefügt!")
        except:
            pass

        input("\n[Enter]")

    def buy_seeds_menu(self):
        """Samen kaufen"""
        print("\n" + self.cannabis_system.get_strain_catalog())

        print(f"\nDein Geld: €{self.money:.2f}")
        print("\nWelche Sorte kaufen?")

        strains = list(StrainDatabase.get_all_strains().items())
        for i, (strain_id, strain) in enumerate(strains):
            print(f"[{i+1}] {strain.name} - €{strain.seed_price:.2f}")

        print("\nWähle (0 = Zurück): ", end='')
        choice = input().strip()

        try:
            idx = int(choice) - 1
            if 0 <= idx < len(strains):
                strain = strains[idx][1]

                print(f"\nWie viele Samen? (€{strain.seed_price:.2f} pro Stück): ", end='')
                amount = int(input().strip())

                if self.cannabis_system.buy_seeds(strain, amount):
                    cost = strain.seed_price * amount
                    self.money -= cost
                    print(f"\n✓ {amount}x {strain.name} Samen gekauft!")
                else:
                    print("\n❌ Nicht genug Geld!")
        except:
            pass

        input("\n[Enter]")

    def dealing_menu(self):
        """Verkaufs-Menü"""
        os.system('clear' if os.name == 'posix' else 'cls')

        print(self.cannabis_system.get_dealing_status())

        inventory = self.cannabis_system.growing_manager.inventory

        if not inventory:
            print("\n❌ Nichts zu verkaufen!")
            input("\n[Enter]")
            return

        print("\n=== VERKAUFEN ===")
        print("\nDein Inventar:")
        for i, product in enumerate(inventory):
            print(f"[{i+1}] {product}")

        print("\nWas verkaufen? (0 = Zurück): ", end='')
        product_choice = input().strip()

        try:
            product_idx = int(product_choice) - 1
            if 0 <= product_idx < len(inventory):
                self.make_deal_menu(product_idx)
        except:
            pass

    def make_deal_menu(self, product_idx: int):
        """Erstelle Deal"""
        product = self.cannabis_system.growing_manager.inventory[product_idx]
        available_customers = self.cannabis_system.dealing_manager.get_available_customers(
            self.cannabis_system.current_day
        )

        if not available_customers:
            print("\n❌ Keine Kunden verfügbar heute!")
            input("\n[Enter]")
            return

        print(f"\nVerkaufe: {product}")
        print("\nVerfügbare Kunden:")

        for i, (customer_id, customer) in enumerate(available_customers):
            print(f"[{i+1}] {customer.name} - {customer.description}")
            demand = self.cannabis_system.dealing_manager.get_customer_demand(customer_id)
            print(f"     Will: ~{demand['desired_amount']:.0f}g, Trust: {demand['trust']:.0%}")

        print("\nAn wen verkaufen? (0 = Zurück): ", end='')
        choice = input().strip()

        try:
            idx = int(choice) - 1
            if 0 <= idx < len(available_customers):
                customer_id, customer = available_customers[idx]

                # Wähle Location
                print("\nWo treffen?")
                locations = list(LocationManager.LOCATIONS.items())
                for i, (loc_id, loc) in enumerate(locations):
                    print(f"[{i+1}] {loc['name']} (Risiko: x{loc['heat_multiplier']:.1f})")

                loc_choice = int(input("\nWähle: ").strip()) - 1
                location_id = locations[loc_choice][0]

                # Erstelle Deal
                deal = self.cannabis_system.create_deal(customer_id, product_idx, location_id)

                if deal:
                    # Verhandle Preis
                    base_price = deal.calculate_base_price()
                    print(f"\nBasis-Wert: €{base_price:.2f}")
                    print(f"Dein Preis? (Enter für €{base_price:.2f}): ", end='')

                    price_input = input().strip()
                    asking_price = float(price_input) if price_input else base_price

                    accepted, final_price, message = self.cannabis_system.negotiate_deal(deal, asking_price)

                    print(f"\n{message}")

                    if accepted:
                        success, msg = self.cannabis_system.complete_deal(deal, customer_id, product_idx)
                        self.money = self.cannabis_system.money  # Sync money
                        print(f"\n{msg}")
                    else:
                        print("\n[1] Akzeptiere Gegenangebot")
                        print("[0] Abbrechen")

                        if input("\nWähle: ").strip() == '1':
                            accepted2, _, _ = self.cannabis_system.negotiate_deal(deal, final_price)
                            if accepted2:
                                success, msg = self.cannabis_system.complete_deal(deal, customer_id, product_idx)
                                self.money = self.cannabis_system.money
                                print(f"\n{msg}")
        except Exception as e:
            print(f"\n❌ Fehler: {e}")

        input("\n[Enter]")

    def shop_menu(self):
        """Shop-Menü"""
        os.system('clear' if os.name == 'posix' else 'cls')

        print(f"Geld: €{self.money:.2f}\n")
        print("""
=== SHOPS ===
[1] Equipment kaufen
[2] Stealth-Upgrades kaufen
[3] Grow-Space erweitern
[0] Zurück

Wähle: """, end='')

        choice = input().strip()

        if choice == '1':
            self.buy_equipment_menu()
        elif choice == '2':
            self.buy_stealth_menu()
        elif choice == '3':
            self.buy_grow_space_menu()

    def buy_equipment_menu(self):
        """Equipment kaufen"""
        print("\n" + self.cannabis_system.get_equipment_shop())

        equipment_list = list(EquipmentShop.EQUIPMENT.items())

        for i, (eq_id, eq) in enumerate(equipment_list):
            print(f"[{i+1}] {eq.name} - €{eq.price:.2f}")

        print(f"\nDein Geld: €{self.money:.2f}")
        print("\nKaufen? (0 = Zurück): ", end='')

        choice = input().strip()

        try:
            idx = int(choice) - 1
            if 0 <= idx < len(equipment_list):
                eq_id = equipment_list[idx][0]

                if self.cannabis_system.buy_equipment(eq_id, 0):
                    self.money = self.cannabis_system.money
                    print("\n✓ Gekauft!")
                else:
                    print("\n❌ Nicht genug Geld!")
        except:
            pass

        input("\n[Enter]")

    def buy_stealth_menu(self):
        """Stealth-Upgrades kaufen"""
        print("\n" + self.cannabis_system.get_stealth_shop())

        upgrades_list = list(StealthShop.UPGRADES.items())

        for i, (up_id, up) in enumerate(upgrades_list):
            print(f"[{i+1}] {up.name} - €{up.price:.2f}")

        print(f"\nDein Geld: €{self.money:.2f}")
        print("\nKaufen? (0 = Zurück): ", end='')

        choice = input().strip()

        try:
            idx = int(choice) - 1
            if 0 <= idx < len(upgrades_list):
                up_id = upgrades_list[idx][0]

                if self.cannabis_system.buy_stealth_upgrade(up_id):
                    self.money = self.cannabis_system.money
                    print("\n✓ Gekauft!")
                else:
                    print("\n❌ Nicht genug Geld!")
        except:
            pass

        input("\n[Enter]")

    def buy_grow_space_menu(self):
        """Grow-Space kaufen"""
        print("""
=== GROW-SPACE ERWEITERN ===

[1] Kleines Zelt (4 Pflanzen) - €1000
[2] Großes Zelt (8 Pflanzen) - €2500
[3] Raum umbauen (12 Pflanzen) - €5000
[0] Zurück

Wähle: """, end='')

        choice = input().strip()

        spaces = {
            '1': ("Kleines Zelt", 4, 1000),
            '2': ("Großes Zelt", 8, 2500),
            '3': ("Umgebauter Raum", 12, 5000)
        }

        if choice in spaces:
            name, plants, cost = spaces[choice]

            if self.cannabis_system.buy_grow_space(name, plants, cost):
                self.money = self.cannabis_system.money
                print(f"\n✓ {name} gekauft!")
            else:
                print("\n❌ Nicht genug Geld!")

            input("\n[Enter]")

    def show_cannabis_status(self):
        """Zeige Cannabis-Status"""
        print(self.cannabis_system.get_police_status())
        input("\n[Enter]")

    def advance_day(self):
        """Tag weitergehen"""
        self.day += 1

        print(f"\n{'='*50}")
        print(f"Tag {self.day} beginnt...")
        print(f"{'='*50}\n")

        # Cannabis-System updaten
        if self.cannabis_unlocked:
            events = self.cannabis_system.advance_day()
            self.money = self.cannabis_system.money  # Sync money

            if events:
                print("\n=== EREIGNISSE ===")
                for event in events:
                    print(event)
                    print()

        print(f"\nNeuer Tag! Es ist jetzt Tag {self.day}")
        print(f"Geld: €{self.money:.2f}")

        input("\n[Enter zum Fortfahren]")

    def show_full_status(self):
        """Zeige vollständigen Status"""
        os.system('clear' if os.name == 'posix' else 'cls')

        print(f"""
{'='*60}
PFANDTYCOON - VOLLSTÄNDIGER STATUS
Tag {self.day} | Geld: €{self.money:.2f}
{'='*60}
""")

        print(self.bottle_system.get_status())

        if self.cannabis_unlocked:
            print(self.cannabis_system.get_full_status())

        input("\n[Enter]")


def main():
    """Hauptfunktion"""
    game = Game()
    game.start()


if __name__ == "__main__":
    main()
