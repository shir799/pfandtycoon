#!/usr/bin/env python3
"""
Pfandtycoon Cannabis-System Demo
Zeigt alle Features des Systems
"""
import os
import sys

# Füge src zum Python-Path hinzu
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from cannabis_system import CannabisSystem
from bottle_system import BottleSystem
from strains import StrainDatabase


def print_header(text):
    """Print schöner Header"""
    print(f"\n{'='*60}")
    print(f"  {text}")
    print(f"{'='*60}\n")


def demo_strains():
    """Zeige alle Cannabis-Sorten"""
    print_header("🌿 CANNABIS-SORTEN")

    strains = StrainDatabase.get_all_strains()

    for strain_id, strain in strains.items():
        print(f"\n{strain.name}")
        print(f"  Preis: €{strain.base_price:.2f}/g | Samen: €{strain.seed_price:.2f}")
        print(f"  Ertrag: {strain.yield_per_plant:.0f}g | Wachstum: {strain.grow_time} Tage")
        print(f"  THC: {strain.thc_content}% | Schwierigkeit: {'⭐' * strain.difficulty}")
        print(f"  Geruch: {'👃' * strain.smell_intensity} (Polizei-Risiko!)")
        print(f"  {strain.description}")

        # Berechne Potential
        potential_value = strain.base_price * strain.yield_per_plant
        roi = ((potential_value - strain.seed_price) / strain.seed_price) * 100
        days_to_roi = strain.grow_time

        print(f"  💰 Potential: €{potential_value:.2f} (ROI: {roi:.0f}% in {days_to_roi} Tagen)")


def demo_growing():
    """Demo Anbau-System"""
    print_header("🌱 ANBAU-SYSTEM DEMO")

    # Erstelle System
    cs = CannabisSystem()
    cs.start_operation(1000)

    # Kaufe Samen
    strain = StrainDatabase.get_strain("Northern_Lights")
    cs.buy_seeds(strain, 2)

    print(f"✓ Gekauft: 2x {strain.name} Samen")
    print(f"  Kosten: €{strain.seed_price * 2:.2f}")
    print(f"  Geld übrig: €{cs.money:.2f}")

    # Pflanze Samen
    plant1 = cs.plant_seed(strain, 0)
    plant2 = cs.plant_seed(strain, 0)

    print(f"\n✓ 2 Pflanzen gepflanzt!")

    # Simuliere Wachstum
    print(f"\n📅 Simuliere {strain.grow_time} Tage Wachstum...\n")

    for day in range(strain.grow_time + 1):
        cs.advance_day()

        if day % 3 == 0:
            # Pflege Pflanzen
            for plant in cs.growing_manager.get_all_plants():
                plant.water()
                plant.feed()

        if day == 5:
            print(f"Tag {day}: Pflanzen wachsen gut...")
        elif day == strain.grow_time:
            print(f"Tag {day}: Pflanzen sind erntereif!")

    # Ernte
    print("\n🌿 ERNTE!")
    harvested = []
    for plant in cs.growing_manager.get_all_plants()[:]:
        if plant.harvest_ready:
            product = cs.harvest_plant(plant)
            if product:
                harvested.append(product)
                print(f"  ✓ Geerntet: {product.get_description()}")

    total_value = sum(p.get_value() for p in harvested)
    print(f"\n💰 Gesamt-Ernte-Wert: €{total_value:.2f}")
    print(f"📊 Profit: €{total_value - (strain.seed_price * 2):.2f}")


def demo_customers():
    """Zeige Kunden"""
    print_header("👥 KUNDEN-DATENBANK")

    from dealing import CustomerDatabase

    customers = CustomerDatabase.CUSTOMERS

    for customer_id, customer in customers.items():
        print(f"\n{customer.name}")
        print(f"  {customer.description}")
        print(f"  Kaufmenge: {customer.quantity_range[0]:.0f}-{customer.quantity_range[1]:.0f}g")
        print(f"  Frequenz: alle {customer.frequency} Tage")
        print(f"  Trust: {customer.trust_level:.0%} | Risiko: {customer.risk_level:.0%}")
        print(f"  Preissensitiv: {customer.price_sensitivity:.0%}")


def demo_bottle_system():
    """Demo Pfandflaschen-System"""
    print_header("🍺 PFANDFLASCHEN-SYSTEM")

    bs = BottleSystem()

    # Sammle an verschiedenen Orten
    locations = ["park", "supermarket", "festival"]

    for loc in locations:
        bottles, text = bs.collect_bottles(loc)
        print(f"\n{text}")

    # Gib Flaschen zurück
    money, text = bs.return_bottles()
    print(f"\n{text}")
    print(f"\n💰 Verdient: €{money:.2f}")


def demo_police():
    """Demo Polizei-System"""
    print_header("🚨 POLIZEI-SYSTEM")

    from police import PoliceSystem, HeatLevel

    ps = PoliceSystem()

    print("Verschiedene Heat-Levels:\n")

    heat_levels = [0, 15, 35, 55, 75, 95]

    for heat in heat_levels:
        ps.heat = heat
        level = ps.get_heat_level()
        chance = ps.calculate_raid_chance(10) * 100

        print(f"Heat {heat:3.0f}: {level:20s} - Raid-Chance: {chance:5.1f}%")


def main():
    """Hauptfunktion"""
    print("""
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║              PFANDTYCOON - SYSTEM DEMO                    ║
║                                                           ║
║     Demonstration aller Cannabis-System Features          ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝
""")

    print("\nWas möchtest du sehen?\n")
    print("[1] Cannabis-Sorten")
    print("[2] Anbau-System Demo")
    print("[3] Kunden-Datenbank")
    print("[4] Pfandflaschen-System")
    print("[5] Polizei-System")
    print("[6] ALLES")
    print("[0] Beenden")

    choice = input("\nWähle: ").strip()

    if choice == '1':
        demo_strains()
    elif choice == '2':
        demo_growing()
    elif choice == '3':
        demo_customers()
    elif choice == '4':
        demo_bottle_system()
    elif choice == '5':
        demo_police()
    elif choice == '6':
        demo_strains()
        demo_growing()
        demo_customers()
        demo_bottle_system()
        demo_police()

    print("\n\n" + "="*60)
    print("Demo beendet! Starte das Spiel mit: python3 game.py")
    print("="*60 + "\n")


if __name__ == "__main__":
    main()
