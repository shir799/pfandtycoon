"""
Cannabis-Verkaufs-Mechanik für Pfandtycoon
"""
import random
from typing import List, Optional, Tuple
from dataclasses import dataclass
from strains import CannabisProduct, Strain


@dataclass
class Customer:
    """Ein Kunde"""
    name: str
    trust_level: float  # 0.0-1.0
    preferred_strains: List[str]  # Liste bevorzugter Sorten
    price_sensitivity: float  # 0.0-1.0, höher = preissensibler
    quantity_range: Tuple[float, float]  # Min/Max Gramm pro Deal
    frequency: int  # Wie oft sie kaufen (Tage)
    risk_level: float  # Wie riskant dieser Kunde ist
    description: str


class CustomerDatabase:
    """Datenbank aller möglichen Kunden"""

    CUSTOMERS = {
        "student": Customer(
            name="Student Max",
            trust_level=0.7,
            preferred_strains=["Northern_Lights", "White_Widow", "Blue_Dream"],
            price_sensitivity=0.8,
            quantity_range=(5, 15),
            frequency=7,
            risk_level=0.2,
            description="Student, kauft regelmäßig kleine Mengen"
        ),
        "hipster": Customer(
            name="Hipster Lars",
            trust_level=0.6,
            preferred_strains=["Blue_Dream", "Girl_Scout_Cookies", "Amnesia_Haze"],
            price_sensitivity=0.4,
            quantity_range=(10, 25),
            frequency=10,
            risk_level=0.3,
            description="Hipster, will nur Premium-Qualität"
        ),
        "businessman": Customer(
            name="Geschäftsmann Schmidt",
            trust_level=0.8,
            preferred_strains=["OG_Kush", "Gorilla_Glue", "Girl_Scout_Cookies"],
            price_sensitivity=0.2,
            quantity_range=(20, 50),
            frequency=14,
            risk_level=0.1,
            description="Wohlhabend, zahlt gut für Qualität"
        ),
        "party_girl": Customer(
            name="Party-Girl Lisa",
            trust_level=0.5,
            preferred_strains=["Sour_Diesel", "AK-47", "Amnesia_Haze"],
            price_sensitivity=0.6,
            quantity_range=(15, 30),
            frequency=5,
            risk_level=0.4,
            description="Feiert viel, kauft oft aber ist etwas riskant"
        ),
        "medical_user": Customer(
            name="Medical-User Petra",
            trust_level=0.9,
            preferred_strains=["Northern_Lights", "OG_Kush", "Blue_Dream"],
            price_sensitivity=0.5,
            quantity_range=(10, 20),
            frequency=7,
            risk_level=0.05,
            description="Medizinische Nutzerin, sehr zuverlässig"
        ),
        "dealer": Customer(
            name="Wiederverkäufer Tony",
            trust_level=0.4,
            preferred_strains=["White_Widow", "AK-47", "Skunk_#1"],
            price_sensitivity=0.9,
            quantity_range=(50, 150),
            frequency=14,
            risk_level=0.7,
            description="Kauft große Mengen, aber hohes Risiko!"
        ),
        "artist": Customer(
            name="Künstler Ben",
            trust_level=0.7,
            preferred_strains=["Amnesia_Haze", "Sour_Diesel", "Girl_Scout_Cookies"],
            price_sensitivity=0.7,
            quantity_range=(8, 18),
            frequency=10,
            risk_level=0.25,
            description="Kreativer Kopf, schätzt gute Qualität"
        ),
        "old_smoker": Customer(
            name="Veteran Klaus",
            trust_level=0.9,
            preferred_strains=["Skunk_#1", "Northern_Lights", "White_Widow"],
            price_sensitivity=0.5,
            quantity_range=(15, 35),
            frequency=7,
            risk_level=0.15,
            description="Raucht seit den 70ern, sehr entspannt"
        ),
        "rich_kid": Customer(
            name="Rich Kid Jonas",
            trust_level=0.3,
            preferred_strains=["Gorilla_Glue", "OG_Kush", "Girl_Scout_Cookies"],
            price_sensitivity=0.1,
            quantity_range=(25, 60),
            frequency=5,
            risk_level=0.6,
            description="Reiche Eltern, zahlt viel aber unzuverlässig"
        ),
        "neighbor": Customer(
            name="Nachbar Horst",
            trust_level=0.8,
            preferred_strains=["Northern_Lights", "Blue_Dream", "White_Widow"],
            price_sensitivity=0.6,
            quantity_range=(10, 20),
            frequency=14,
            risk_level=0.4,
            description="Dein Nachbar - praktisch aber riskant!"
        )
    }

    @staticmethod
    def get_random_customer() -> Customer:
        """Hole zufälligen Kunden"""
        return random.choice(list(CustomerDatabase.CUSTOMERS.values()))

    @staticmethod
    def get_customer(customer_id: str) -> Optional[Customer]:
        """Hole spezifischen Kunden"""
        return CustomerDatabase.CUSTOMERS.get(customer_id)


class Deal:
    """Ein Verkaufs-Deal"""

    def __init__(self, customer: Customer, product: CannabisProduct, location: str):
        self.customer = customer
        self.product = product
        self.location = location
        self.negotiated_price: Optional[float] = None
        self.completed = False

    def calculate_base_price(self) -> float:
        """Berechne Basis-Preis"""
        return self.product.get_value()

    def negotiate_price(self, player_asking_price: float) -> Tuple[bool, float, str]:
        """
        Verhandle Preis mit Kunde
        Returns: (akzeptiert, finaler_preis, nachricht)
        """
        base_price = self.calculate_base_price()

        # Preis-Toleranz basierend auf Kunden-Eigenschaften
        max_acceptable_price = base_price * (1.0 + (1.0 - self.customer.price_sensitivity) * 0.3)
        min_acceptable_price = base_price * (0.7 + self.customer.price_sensitivity * 0.2)

        # Vertrauen erhöht Toleranz
        trust_bonus = self.customer.trust_level * 0.1
        max_acceptable_price *= (1.0 + trust_bonus)

        # Präferenz für Sorte
        strain_name = self.product.strain.name.replace(" ", "_")
        if strain_name in self.customer.preferred_strains:
            max_acceptable_price *= 1.15
            message_bonus = " (mag diese Sorte!)"
        else:
            message_bonus = ""

        # Qualitäts-Bonus
        if self.product.quality == "Premium":
            max_acceptable_price *= 1.2
            if self.customer.price_sensitivity < 0.5:
                message_bonus += " (liebt Premium-Qualität!)"

        if player_asking_price <= max_acceptable_price:
            # Deal akzeptiert!
            # Kunde könnte noch handeln
            if player_asking_price > base_price * 1.1 and random.random() < 0.3:
                counter_offer = player_asking_price * random.uniform(0.85, 0.95)
                return False, counter_offer, f"Zu teuer! Wie wäre es mit €{counter_offer:.2f}?{message_bonus}"

            self.negotiated_price = player_asking_price
            self.completed = True
            return True, player_asking_price, f"Deal! €{player_asking_price:.2f}{message_bonus}"

        else:
            # Abgelehnt
            counter_offer = random.uniform(min_acceptable_price, max_acceptable_price)
            return False, counter_offer, f"Viel zu teuer! Ich zahle maximal €{counter_offer:.2f}."

    def complete_deal(self) -> Tuple[float, float]:
        """
        Schließe Deal ab
        Returns: (geld_verdient, heat_erhöhung)
        """
        if not self.completed or self.negotiated_price is None:
            return 0.0, 0.0

        money = self.negotiated_price

        # Heat-Erhöhung basierend auf Risiko
        base_heat = self.customer.risk_level * 5

        # Location beeinflusst Heat
        location_heat = {
            "home": 2,
            "customer_place": 3,
            "park": 8,
            "street": 12,
            "public": 15
        }
        heat = base_heat + location_heat.get(self.location, 5)

        # Menge beeinflusst Heat
        if self.product.amount > 50:
            heat *= 1.5
        elif self.product.amount > 100:
            heat *= 2.0

        return money, heat


class DealingManager:
    """Manager für Verkaufs-Operationen"""

    def __init__(self):
        self.active_customers: dict = {}  # customer_id -> (Customer, last_contact_day, trust)
        self.completed_deals: List[Deal] = []
        self.total_money_earned = 0.0
        self.reputation = 0.0  # 0-100, beeinflusst Kundenanzahl

    def unlock_customer(self, customer_id: str, current_day: int):
        """Schalte neuen Kunden frei"""
        customer = CustomerDatabase.get_customer(customer_id)
        if customer:
            self.active_customers[customer_id] = {
                "customer": customer,
                "last_contact": current_day,
                "trust": customer.trust_level,
                "next_contact": current_day + customer.frequency
            }

    def get_available_customers(self, current_day: int) -> List[Tuple[str, Customer]]:
        """Hole Kunden die gerade kaufen wollen"""
        available = []

        for customer_id, data in self.active_customers.items():
            if current_day >= data["next_contact"]:
                available.append((customer_id, data["customer"]))

        return available

    def create_deal(self, customer_id: str, product: CannabisProduct,
                    location: str, current_day: int) -> Optional[Deal]:
        """Erstelle neuen Deal"""
        if customer_id not in self.active_customers:
            return None

        customer_data = self.active_customers[customer_id]
        customer = customer_data["customer"]

        # Prüfe ob Kunde überhaupt interessiert ist
        if product.amount < customer.quantity_range[0]:
            return None  # Zu wenig

        if product.amount > customer.quantity_range[1] * 2:
            # Kunde ist misstrauisch bei zu viel
            if random.random() > customer_data["trust"]:
                return None

        deal = Deal(customer, product, location)
        return deal

    def complete_deal(self, deal: Deal, customer_id: str, current_day: int) -> Tuple[float, float]:
        """Schließe Deal ab und update Kunden-Status"""
        money, heat = deal.complete_deal()

        if money > 0:
            self.completed_deals.append(deal)
            self.total_money_earned += money

            # Update Kunden-Trust
            if customer_id in self.active_customers:
                customer_data = self.active_customers[customer_id]

                # Gutes Geschäft erhöht Trust
                base_price = deal.calculate_base_price()
                if deal.negotiated_price <= base_price * 1.1:
                    # Fairer Preis
                    customer_data["trust"] = min(1.0, customer_data["trust"] + 0.05)
                elif deal.negotiated_price > base_price * 1.3:
                    # Zu teuer, Trust sinkt
                    customer_data["trust"] = max(0.3, customer_data["trust"] - 0.1)

                # Update Kontakt-Zeit
                customer_data["last_contact"] = current_day
                customer_data["next_contact"] = current_day + customer_data["customer"].frequency

                # Reputation steigt
                self.reputation += 1.0
                self.reputation = min(100, self.reputation)

        return money, heat

    def get_potential_deal_value(self, product: CannabisProduct, customer: Customer) -> float:
        """Schätze möglichen Deal-Wert"""
        base_value = product.get_value()

        # Kunde zahlt mehr für bevorzugte Sorte
        strain_name = product.strain.name.replace(" ", "_")
        if strain_name in customer.preferred_strains:
            base_value *= 1.1

        # Kunde zahlt mehr bei hohem Trust
        trust_bonus = 1.0 + (customer.trust_level * 0.1)
        base_value *= trust_bonus

        return base_value

    def get_customer_demand(self, customer_id: str) -> Optional[dict]:
        """Hole was ein Kunde gerade will"""
        if customer_id not in self.active_customers:
            return None

        customer_data = self.active_customers[customer_id]
        customer = customer_data["customer"]

        # Zufällige Menge in ihrem Range
        desired_amount = random.uniform(customer.quantity_range[0], customer.quantity_range[1])

        # Bevorzugte Sorte
        preferred_strain = random.choice(customer.preferred_strains)

        return {
            "customer": customer,
            "desired_amount": desired_amount,
            "preferred_strain": preferred_strain,
            "trust": customer_data["trust"]
        }

    def get_statistics(self) -> dict:
        """Hole Verkaufs-Statistiken"""
        total_deals = len(self.completed_deals)
        total_amount_sold = sum(deal.product.amount for deal in self.completed_deals)

        avg_deal_value = self.total_money_earned / total_deals if total_deals > 0 else 0

        return {
            "total_deals": total_deals,
            "total_money": self.total_money_earned,
            "total_amount_sold": total_amount_sold,
            "avg_deal_value": avg_deal_value,
            "reputation": self.reputation,
            "active_customers": len(self.active_customers)
        }


class LocationManager:
    """Verwaltet Verkaufs-Locations"""

    LOCATIONS = {
        "home": {
            "name": "Zuhause",
            "heat_multiplier": 0.5,
            "safety": 0.9,
            "description": "Sicher, aber Kunde kennt deinen Wohnort"
        },
        "customer_place": {
            "name": "Beim Kunden",
            "heat_multiplier": 0.7,
            "safety": 0.7,
            "description": "Relativ sicher, du musst aber hinfahren"
        },
        "park": {
            "name": "Park",
            "heat_multiplier": 1.5,
            "safety": 0.4,
            "description": "Öffentlich, höheres Risiko"
        },
        "street": {
            "name": "Straße",
            "heat_multiplier": 2.0,
            "safety": 0.3,
            "description": "Riskant! Polizei könnte vorbeikommen"
        },
        "cafe": {
            "name": "Café",
            "heat_multiplier": 1.2,
            "safety": 0.6,
            "description": "Unauffällig, aber Zeugen möglich"
        }
    }

    @staticmethod
    def get_location_info(location_id: str) -> dict:
        """Hole Location-Info"""
        return LocationManager.LOCATIONS.get(location_id, LocationManager.LOCATIONS["park"])
