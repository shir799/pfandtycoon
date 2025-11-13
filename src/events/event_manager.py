"""
Event-Manager für Pfandtycoon
Koordiniert alle Event-Systeme und verwaltet Event-Ausführung
"""

from .weather_system import WeatherSystem
from .random_events import RandomEventGenerator
from .daily_events import DailyEventSystem
from .seasonal_events import SeasonalEventSystem
from .news_system import NewsSystem
from .crisis_events import CrisisEventSystem


class EventManager:
    """Haupt-Koordinator für alle Events"""

    def __init__(self):
        self.weather = WeatherSystem()
        self.random_events = RandomEventGenerator()
        self.daily_events = DailyEventSystem()
        self.seasonal_events = SeasonalEventSystem()
        self.news = NewsSystem()
        self.crisis = CrisisEventSystem()

        self.event_queue = []
        self.game_day = 0

    def start_new_day(self, player, weekday=None):
        """Startet einen neuen Tag und prüft alle Event-Systeme"""
        self.game_day += 1
        all_events = []

        # Wetter updaten
        weather_event = self.weather.update_weather()
        if weather_event:
            all_events.append(weather_event)

        # Tages-Events prüfen
        if weekday is None:
            weekday = self.game_day % 7

        daily_events = self.daily_events.check_daily_events(
            self.game_day,
            weekday,
            self.weather
        )
        all_events.extend(daily_events)

        # Saisonale Events prüfen
        seasonal_event = self.seasonal_events.check_seasonal_event()
        if seasonal_event:
            all_events.append(seasonal_event)

        # Krisen prüfen/updaten
        if self.crisis.active_crisis:
            crisis_update = self.crisis.update_crisis()
            if crisis_update:
                all_events.append({
                    "title": "Krisen-Update",
                    "description": crisis_update.get('message', ''),
                    "type": "crisis_update"
                })
        else:
            new_crisis = self.crisis.check_for_crisis(self.game_day)
            if new_crisis:
                all_events.append(new_crisis)

        # Nachrichten generieren
        player_stats = self._get_player_stats(player)
        news = self.news.generate_daily_news(
            self.weather,
            all_events,
            player_stats
        )

        # Event-Queue füllen
        self.event_queue = all_events

        return {
            "day": self.game_day,
            "events": all_events,
            "news": news,
            "weather": self.weather.get_weather_info(),
            "crisis": self.crisis.get_active_crisis()
        }

    def check_random_event(self, player, location=None):
        """Prüft auf zufällige Events während des Spiels"""
        event = self.random_events.check_for_event(player, location)

        if event:
            self._apply_event_effects(event, player)

        return event

    def _apply_event_effects(self, event, player):
        """Wendet Event-Effekte auf den Spieler an"""
        effects = event.get('effects', {})

        if 'money' in effects:
            player.money = max(0, player.money + effects['money'])

        if 'health' in effects and hasattr(player, 'health'):
            player.health = max(0, min(100, player.health + effects['health']))

        if 'energy' in effects:
            player.energy = max(0, min(100, player.energy + effects['energy']))

        if 'mood' in effects and hasattr(player, 'mood'):
            player.mood = max(0, min(100, player.mood + effects['mood']))

        if 'stress' in effects and hasattr(player, 'stress'):
            player.stress = max(0, min(100, player.stress + effects['stress']))

        if 'reputation' in effects and hasattr(player, 'reputation'):
            player.reputation = max(0, min(100, player.reputation + effects['reputation']))

    def get_combined_modifiers(self):
        """Gibt kombinierte Modifikatoren aller aktiven Systeme zurück"""
        modifiers = {
            "pfand_modifier": 1.0,
            "energy_cost": 1.0,
            "health_risk": 1.0,
            "crime_rate": 1.0
        }

        # Wetter-Effekte
        weather_effects = self.weather.get_weather_effects()
        modifiers["pfand_modifier"] *= weather_effects.get("pfand_modifier", 1.0)
        modifiers["energy_cost"] *= weather_effects.get("energy_cost", 1.0)
        modifiers["health_risk"] *= (1.0 + abs(weather_effects.get("health_effect", 0)) / 50.0)

        # Saisonale Effekte
        seasonal_mods = self.seasonal_events.get_seasonal_modifiers()
        modifiers["pfand_modifier"] *= seasonal_mods.get("pfand_modifier", 1.0)
        modifiers["energy_cost"] *= seasonal_mods.get("energy_cost", 1.0)
        modifiers["health_risk"] *= seasonal_mods.get("health_risk", 1.0)

        # Krisen-Effekte
        crisis_effects = self.crisis.get_crisis_effects()
        if crisis_effects:
            modifiers["pfand_modifier"] *= crisis_effects.get("pfand_modifier", 1.0)
            modifiers["energy_cost"] *= crisis_effects.get("energy_cost", 1.0)
            modifiers["health_risk"] *= crisis_effects.get("health_risk", 1.0)
            modifiers["crime_rate"] *= crisis_effects.get("crime_rate", 1.0)

        # Tages-Event Boni
        for event in self.daily_events.get_active_events():
            event_effects = event.get('effects', {})
            if 'pfand_bonus' in event_effects:
                modifiers["pfand_bonus"] = modifiers.get("pfand_bonus", 0) + event_effects['pfand_bonus']

        return modifiers

    def get_current_status(self):
        """Gibt aktuellen Status aller Event-Systeme zurück"""
        return {
            "day": self.game_day,
            "weather": self.weather.get_weather_info(),
            "season": self.seasonal_events.current_season,
            "active_events": self.daily_events.get_active_events(),
            "crisis": self.crisis.get_active_crisis(),
            "modifiers": self.get_combined_modifiers(),
            "news_summary": self.news.get_news_summary()
        }

    def get_event_summary(self):
        """Gibt eine Zusammenfassung aller aktiven Events"""
        summary = []

        # Wetter
        weather = self.weather.get_weather_info()
        summary.append(f"🌤️ Wetter: {weather['weather']} ({weather['temperature']}°C)")

        # Jahreszeit
        summary.append(f"📅 Jahreszeit: {self.seasonal_events.current_season}")

        # Aktive Events
        active = self.daily_events.get_active_events()
        if active:
            summary.append(f"🎯 Aktive Events: {len(active)}")
            for event in active[:3]:  # Max 3 anzeigen
                summary.append(f"  • {event.get('title', 'Event')}")

        # Krise
        if self.crisis.active_crisis:
            crisis = self.crisis.active_crisis
            summary.append(f"⚠️ KRISE: {crisis['title']}")
            summary.append(f"   Tag {self.crisis.crisis_day}/{crisis['duration']}")

        return "\n".join(summary)

    def _get_player_stats(self, player):
        """Extrahiert relevante Spieler-Stats für News-Generierung"""
        return {
            "money": getattr(player, 'money', 0),
            "health": getattr(player, 'health', 100),
            "energy": getattr(player, 'energy', 100),
            "reputation": getattr(player, 'reputation', 50)
        }

    def force_event(self, event_type):
        """Erzwingt ein bestimmtes Event (für Testing/Cheats)"""
        if event_type == "weather":
            return self.weather.update_weather(force_change=True)
        elif event_type == "crisis":
            return self.crisis.check_for_crisis(self.game_day)
        elif event_type == "seasonal":
            return self.seasonal_events.check_seasonal_event()
        elif event_type == "daily":
            return self.daily_events.check_daily_events(
                self.game_day,
                self.game_day % 7,
                self.weather
            )
        return None
