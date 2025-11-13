"""
Sound-Effekte System für Pfandtycoon
Organisiert und verwaltet alle Gameplay-Sound-Effekte
"""

from typing import Optional, Dict, Callable
import random
import time


class SFXCategory:
    """Kategorie von Sound-Effekten"""

    def __init__(self, name: str, base_volume: float = 1.0):
        self.name = name
        self.base_volume = base_volume
        self.sounds: Dict[str, list] = {}

    def add_sound(self, action: str, sound_id: str):
        """Fügt einen Sound zu einer Aktion hinzu"""
        if action not in self.sounds:
            self.sounds[action] = []
        self.sounds[action].append(sound_id)

    def get_sound(self, action: str) -> Optional[str]:
        """Gibt einen zufälligen Sound für eine Aktion zurück"""
        if action in self.sounds and self.sounds[action]:
            return random.choice(self.sounds[action])
        return None


class SFXManager:
    """
    Verwaltet alle Sound-Effekte im Spiel
    Organisiert Sounds in Kategorien und bietet einfache Schnittstellen
    """

    def __init__(self, sound_manager=None):
        self.sound_manager = sound_manager

        # Sound-Kategorien
        self.categories: Dict[str, SFXCategory] = {}

        # Cooldown-System (verhindert Sound-Spam)
        self.cooldowns: Dict[str, float] = {}
        self.default_cooldown = 0.1  # 100ms

        # Variations-System (leichte Tonhöhen-Variationen)
        self.enable_variations = True
        self.pitch_variation = 0.1  # +/- 10%

        self._initialize_categories()

    def _initialize_categories(self):
        """Initialisiert alle Sound-Kategorien"""

        # UI-Sounds
        ui = SFXCategory('ui', base_volume=0.7)
        ui.add_sound('click', 'ui_click')
        ui.add_sound('hover', 'ui_hover')
        ui.add_sound('back', 'ui_back')
        ui.add_sound('open', 'ui_click')
        ui.add_sound('close', 'ui_back')
        ui.add_sound('select', 'ui_click')
        self.categories['ui'] = ui

        # Flaschen-Sounds
        bottles = SFXCategory('bottles', base_volume=0.8)
        bottles.add_sound('collect', 'bottle_collect')
        bottles.add_sound('drop', 'bottle_drop')
        bottles.add_sound('sort', 'bottle_collect')
        bottles.add_sound('return', 'bottle_collect')
        self.categories['bottles'] = bottles

        # Geld-Sounds
        money = SFXCategory('money', base_volume=0.8)
        money.add_sound('receive', 'money_receive')
        money.add_sound('spend', 'money_spend')
        money.add_sound('earn', 'money_receive')
        money.add_sound('loss', 'money_spend')
        self.categories['money'] = money

        # Benachrichtigungs-Sounds
        notifications = SFXCategory('notifications', base_volume=0.7)
        notifications.add_sound('positive', 'notification_positive')
        notifications.add_sound('negative', 'notification_negative')
        notifications.add_sound('neutral', 'notification_neutral')
        notifications.add_sound('warning', 'notification_warning')
        notifications.add_sound('achievement', 'notification_positive')
        notifications.add_sound('level_up', 'notification_positive')
        notifications.add_sound('quest_complete', 'notification_positive')
        notifications.add_sound('quest_failed', 'notification_negative')
        self.categories['notifications'] = notifications

        # Cannabis-Sounds
        cannabis = SFXCategory('cannabis', base_volume=0.6)
        cannabis.add_sound('water', 'plant_water')
        cannabis.add_sound('plant', 'plant_water')
        cannabis.add_sound('harvest', 'bottle_collect')
        cannabis.add_sound('police', 'police_siren')
        self.categories['cannabis'] = cannabis

        # Bewegungs-Sounds
        movement = SFXCategory('movement', base_volume=0.5)
        movement.add_sound('walk', 'footstep')
        movement.add_sound('run', 'footstep')
        self.categories['movement'] = movement

        # Story/Dialog-Sounds
        story = SFXCategory('story', base_volume=0.6)
        story.add_sound('dialog_blip', 'ui_click')
        story.add_sound('choice_select', 'ui_click')
        story.add_sound('event_trigger', 'notification_neutral')
        self.categories['story'] = story

        # Interaktions-Sounds
        interactions = SFXCategory('interactions', base_volume=0.7)
        interactions.add_sound('door_open', 'ui_click')
        interactions.add_sound('door_close', 'ui_back')
        interactions.add_sound('pickup', 'bottle_collect')
        interactions.add_sound('place', 'bottle_drop')
        interactions.add_sound('use', 'ui_click')
        self.categories['interactions'] = interactions

    def play(self, category: str, action: str, volume: float = 1.0,
            position: tuple = None, ignore_cooldown: bool = False) -> bool:
        """
        Spielt einen Sound-Effekt ab

        Args:
            category: Kategorie (z.B. 'ui', 'bottles')
            action: Aktion (z.B. 'click', 'collect')
            volume: Relative Lautstärke
            position: (x, y) für 3D-Audio
            ignore_cooldown: Cooldown ignorieren

        Returns:
            True wenn Sound abgespielt wurde
        """
        if not self.sound_manager or not self.sound_manager.enabled:
            return False

        # Kategorie prüfen
        if category not in self.categories:
            print(f"[SFX] Unbekannte Kategorie: {category}")
            return False

        cat = self.categories[category]

        # Sound abrufen
        sound_id = cat.get_sound(action)
        if not sound_id:
            print(f"[SFX] Keine Sound für {category}.{action}")
            return False

        # Cooldown prüfen
        cooldown_key = f"{category}_{action}"
        if not ignore_cooldown and self._is_on_cooldown(cooldown_key):
            return False

        # Effektive Lautstärke
        effective_volume = cat.base_volume * volume

        # Mit oder ohne Position
        if position:
            self.sound_manager.play_sound_at(
                sound_id, position[0], position[1],
                category='sfx', volume=effective_volume
            )
        else:
            # Pitch-Variation für mehr Abwechslung
            pan = 0.0
            if self.enable_variations:
                pan = random.uniform(-0.1, 0.1)

            self.sound_manager.play_sound(
                sound_id, category='sfx',
                volume=effective_volume, pan=pan
            )

        # Cooldown setzen
        self._set_cooldown(cooldown_key)

        return True

    def _is_on_cooldown(self, key: str) -> bool:
        """Prüft ob ein Sound auf Cooldown ist"""
        if key not in self.cooldowns:
            return False

        elapsed = time.time() - self.cooldowns[key]
        return elapsed < self.default_cooldown

    def _set_cooldown(self, key: str):
        """Setzt Cooldown für einen Sound"""
        self.cooldowns[key] = time.time()

    # Convenience-Methoden für häufige Sounds

    def ui_click(self, volume: float = 1.0):
        """Spielt UI-Click-Sound"""
        self.play('ui', 'click', volume)

    def ui_hover(self, volume: float = 0.5):
        """Spielt UI-Hover-Sound"""
        self.play('ui', 'hover', volume)

    def ui_back(self, volume: float = 1.0):
        """Spielt UI-Back-Sound"""
        self.play('ui', 'back', volume)

    def bottle_collect(self, volume: float = 1.0, position: tuple = None):
        """Spielt Flaschen-Sammel-Sound"""
        self.play('bottles', 'collect', volume, position)

    def bottle_return(self, volume: float = 1.0):
        """Spielt Flaschen-Rückgabe-Sound"""
        self.play('bottles', 'return', volume)

    def money_receive(self, amount: float = 0, volume: float = 1.0):
        """
        Spielt Geld-Erhalten-Sound
        Lautstärke basierend auf Betrag
        """
        # Lautstärke basierend auf Betrag anpassen
        if amount > 0:
            volume = min(1.0, 0.5 + (amount / 10.0))

        self.play('money', 'receive', volume)

    def money_spend(self, amount: float = 0, volume: float = 1.0):
        """Spielt Geld-Ausgeben-Sound"""
        self.play('money', 'spend', volume)

    def notify_positive(self, volume: float = 1.0):
        """Spielt positive Benachrichtigung"""
        self.play('notifications', 'positive', volume)

    def notify_negative(self, volume: float = 1.0):
        """Spielt negative Benachrichtigung"""
        self.play('notifications', 'negative', volume)

    def notify_neutral(self, volume: float = 1.0):
        """Spielt neutrale Benachrichtigung"""
        self.play('notifications', 'neutral', volume)

    def notify_warning(self, volume: float = 1.0):
        """Spielt Warnungs-Benachrichtigung"""
        self.play('notifications', 'warning', volume)

    def achievement_unlocked(self, volume: float = 1.0):
        """Spielt Achievement-Sound"""
        self.play('notifications', 'achievement', volume)

    def level_up(self, volume: float = 1.0):
        """Spielt Level-Up-Sound"""
        self.play('notifications', 'level_up', volume)

    def plant_water(self, volume: float = 1.0):
        """Spielt Pflanzen-Gießen-Sound"""
        self.play('cannabis', 'water', volume)

    def police_siren(self, volume: float = 1.0, position: tuple = None):
        """Spielt Polizei-Sirene"""
        self.play('cannabis', 'police', volume, position)

    def footstep(self, volume: float = 1.0, position: tuple = None):
        """Spielt Schritt-Sound"""
        self.play('movement', 'walk', volume, position, ignore_cooldown=False)

    def dialog_blip(self, volume: float = 0.4):
        """Spielt Dialog-Text-Sound"""
        self.play('story', 'dialog_blip', volume)

    def door_open(self, volume: float = 1.0):
        """Spielt Tür-Öffnen-Sound"""
        self.play('interactions', 'door_open', volume)

    def door_close(self, volume: float = 1.0):
        """Spielt Tür-Schließen-Sound"""
        self.play('interactions', 'door_close', volume)

    def pickup_item(self, volume: float = 1.0):
        """Spielt Item-Aufheben-Sound"""
        self.play('interactions', 'pickup', volume)

    # Callback-System für komplexe Sound-Sequenzen

    def play_sequence(self, sequence: list, delay: float = 0.1):
        """
        Spielt eine Sequenz von Sounds

        Args:
            sequence: Liste von (category, action, volume) Tupeln
            delay: Verzögerung zwischen Sounds in Sekunden
        """
        import threading

        def play_worker():
            for item in sequence:
                category, action = item[0], item[1]
                volume = item[2] if len(item) > 2 else 1.0

                self.play(category, action, volume, ignore_cooldown=True)

                if item != sequence[-1]:  # Nicht nach letztem Sound
                    time.sleep(delay)

        thread = threading.Thread(target=play_worker, daemon=True)
        thread.start()

    def play_random_from_category(self, category: str, volume: float = 1.0):
        """Spielt einen zufälligen Sound aus einer Kategorie"""
        if category not in self.categories:
            return

        cat = self.categories[category]
        if not cat.sounds:
            return

        # Zufällige Aktion wählen
        action = random.choice(list(cat.sounds.keys()))
        self.play(category, action, volume)

    def set_category_volume(self, category: str, volume: float):
        """Setzt die Basis-Lautstärke einer Kategorie"""
        if category in self.categories:
            self.categories[category].base_volume = max(0.0, min(1.0, volume))

    def set_cooldown(self, cooldown: float):
        """Setzt den Standard-Cooldown"""
        self.default_cooldown = max(0.0, cooldown)

    def enable_pitch_variation(self, enabled: bool):
        """Aktiviert/Deaktiviert Tonhöhen-Variationen"""
        self.enable_variations = enabled

    def add_custom_sound(self, category: str, action: str, sound_id: str):
        """
        Fügt einen benutzerdefinierten Sound hinzu

        Args:
            category: Kategorie-Name
            action: Aktions-Name
            sound_id: Sound-ID
        """
        if category not in self.categories:
            self.categories[category] = SFXCategory(category)

        self.categories[category].add_sound(action, sound_id)
        print(f"[SFX] Sound hinzugefügt: {category}.{action} -> {sound_id}")

    def remove_sound(self, category: str, action: str):
        """Entfernt einen Sound"""
        if category in self.categories:
            cat = self.categories[category]
            if action in cat.sounds:
                del cat.sounds[action]
                print(f"[SFX] Sound entfernt: {category}.{action}")

    def clear_cooldowns(self):
        """Löscht alle Cooldowns"""
        self.cooldowns.clear()

    def get_categories(self) -> list:
        """Gibt alle Kategorien zurück"""
        return list(self.categories.keys())

    def get_actions(self, category: str) -> list:
        """Gibt alle Aktionen einer Kategorie zurück"""
        if category in self.categories:
            return list(self.categories[category].sounds.keys())
        return []

    def get_stats(self) -> dict:
        """Gibt Statistiken zurück"""
        total_sounds = sum(
            len(cat.sounds) for cat in self.categories.values()
        )

        return {
            'categories': len(self.categories),
            'total_sound_mappings': total_sounds,
            'active_cooldowns': len([
                k for k, v in self.cooldowns.items()
                if time.time() - v < self.default_cooldown
            ]),
            'pitch_variation': self.enable_variations,
            'default_cooldown': self.default_cooldown,
        }


class SoundEvent:
    """
    Ereignis-basierter Sound-Trigger
    Ermöglicht Verknüpfung von Spiel-Events mit Sounds
    """

    def __init__(self, sfx_manager: SFXManager):
        self.sfx = sfx_manager
        self.event_handlers: Dict[str, Callable] = {}

        self._register_default_handlers()

    def _register_default_handlers(self):
        """Registriert Standard-Event-Handler"""

        # Flaschen-Events
        self.register('bottle_found', lambda data: self.sfx.bottle_collect())
        self.register('bottle_collected', lambda data: self.sfx.bottle_collect())
        self.register('bottles_returned',
                     lambda data: self.sfx.bottle_return())

        # Geld-Events
        self.register('money_earned',
                     lambda data: self.sfx.money_receive(data.get('amount', 0)))
        self.register('money_spent',
                     lambda data: self.sfx.money_spend(data.get('amount', 0)))

        # Progression-Events
        self.register('level_up', lambda data: self.sfx.level_up())
        self.register('achievement_unlocked',
                     lambda data: self.sfx.achievement_unlocked())

        # Warnung-Events
        self.register('police_nearby', lambda data: self.sfx.police_siren())
        self.register('low_health', lambda data: self.sfx.notify_warning())

        # Story-Events
        self.register('dialog_start', lambda data: self.sfx.notify_neutral())
        self.register('quest_completed', lambda data: self.sfx.notify_positive())
        self.register('quest_failed', lambda data: self.sfx.notify_negative())

    def register(self, event_name: str, handler: Callable):
        """
        Registriert einen Event-Handler

        Args:
            event_name: Name des Events
            handler: Handler-Funktion (erhält data dict)
        """
        self.event_handlers[event_name] = handler

    def trigger(self, event_name: str, data: dict = None):
        """
        Triggert ein Event

        Args:
            event_name: Name des Events
            data: Event-Daten
        """
        if event_name in self.event_handlers:
            try:
                self.event_handlers[event_name](data or {})
            except Exception as e:
                print(f"[SoundEvent] Fehler bei Event '{event_name}': {e}")

    def unregister(self, event_name: str):
        """Entfernt einen Event-Handler"""
        if event_name in self.event_handlers:
            del self.event_handlers[event_name]
