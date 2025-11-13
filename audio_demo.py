#!/usr/bin/env python3
"""
Audio-System Demo für Pfandtycoon
Demonstriert alle Features des prozeduralen Audio-Systems
"""

import pygame
import sys
import time
from src.audio import AudioManager


def print_section(title: str):
    """Druckt eine formatierte Sektion"""
    print("\n" + "="*60)
    print(f"  {title}")
    print("="*60)


def demo_sound_generation():
    """Demonstriert die prozedurale Sound-Generierung"""
    print_section("1. Prozedurale Sound-Generierung")

    audio = AudioManager(enable_sound=True)
    if not audio.enabled:
        print("Sound konnte nicht initialisiert werden!")
        return

    print("\nGeneriere verschiedene Sounds...")

    # UI-Sounds
    print("\n[UI-Sounds]")
    print("- Click...")
    audio.sfx.ui_click()
    time.sleep(0.5)

    print("- Hover...")
    audio.sfx.ui_hover()
    time.sleep(0.5)

    print("- Back...")
    audio.sfx.ui_back()
    time.sleep(0.5)

    # Gameplay-Sounds
    print("\n[Gameplay-Sounds]")
    print("- Flasche sammeln...")
    audio.sfx.bottle_collect()
    time.sleep(0.5)

    print("- Geld erhalten...")
    audio.sfx.money_receive(amount=5)
    time.sleep(0.5)

    # Benachrichtigungen
    print("\n[Benachrichtigungen]")
    print("- Positive Benachrichtigung...")
    audio.sfx.notify_positive()
    time.sleep(0.5)

    print("- Negative Benachrichtigung...")
    audio.sfx.notify_negative()
    time.sleep(0.5)

    print("- Warnung...")
    audio.sfx.notify_warning()
    time.sleep(0.5)

    audio.shutdown()
    print("\n✓ Sound-Generierung erfolgreich!")


def demo_music_system():
    """Demonstriert das Musik-System"""
    print_section("2. Musik-System")

    audio = AudioManager(enable_sound=True)
    if not audio.enabled:
        return

    print("\nSpiele verschiedene Musik-Tracks...")

    # Menu-Musik
    print("\n[Menu-Musik]")
    print("- Spiele Menu-Theme...")
    audio.music.play_for_context('menu', loop=True, fade_in=True)
    time.sleep(3)

    # Tag-Musik
    print("\n[Tag-Musik]")
    print("- Crossfade zu Tag-Theme...")
    audio.music.play_for_context('day', loop=True, fade_in=True)
    time.sleep(3)

    # Nacht-Musik
    print("\n[Nacht-Musik]")
    print("- Crossfade zu Nacht-Theme...")
    audio.music.play_for_context('night', loop=True, fade_in=True)
    time.sleep(3)

    # Spannung
    print("\n[Spannungs-Musik]")
    print("- Crossfade zu Tension-Theme...")
    audio.music.play_for_context('tension', loop=True, fade_in=True)
    time.sleep(3)

    print("\n- Stoppe Musik mit Fade-out...")
    audio.music.stop(fade_out=True)
    time.sleep(2)

    audio.shutdown()
    print("\n✓ Musik-System erfolgreich!")


def demo_ambient_system():
    """Demonstriert das Ambient-System"""
    print_section("3. Ambient-Sound-System")

    audio = AudioManager(enable_sound=True)
    if not audio.enabled:
        return

    print("\nSpiele verschiedene Ambient-Profile...")

    # Stadt - Tag
    print("\n[Stadt - Tag]")
    print("- Setze Profil: city_day")
    audio.ambient.set_profile('city_day', fade=True)
    time.sleep(3)

    # Wetter hinzufügen
    print("- Füge Regen hinzu...")
    audio.ambient.set_weather('rain', intensity=0.7)
    time.sleep(3)

    print("- Erhöhe zu Sturm...")
    audio.ambient.set_weather('storm', intensity=1.0)
    time.sleep(3)

    # Park - Tag
    print("\n[Park - Tag]")
    print("- Crossfade zu Park-Profil...")
    audio.ambient.set_profile('park_day', fade=True)
    audio.ambient.set_weather('clear', intensity=0.0)
    time.sleep(3)

    # Nacht
    print("\n[Nacht]")
    print("- Wechsel zu Nacht...")
    audio.ambient.set_time_of_day('night')
    time.sleep(3)

    # Indoor
    print("\n[Indoor]")
    print("- Wechsel zu Indoor-Profil...")
    audio.ambient.set_profile('indoor', fade=True)
    time.sleep(3)

    audio.ambient.stop_all_layers(fade_out=True)
    audio.shutdown()
    print("\n✓ Ambient-System erfolgreich!")


def demo_3d_audio():
    """Demonstriert 3D-Audio (Panning)"""
    print_section("4. 3D-Audio / Stereo-Panning")

    audio = AudioManager(enable_sound=True)
    if not audio.enabled:
        return

    print("\nSpiele Sounds mit verschiedenen Positionen...")

    # Listener-Position
    listener_x, listener_y = 400, 300
    audio.sound.update_listener_position(listener_x, listener_y)

    # Sounds von verschiedenen Positionen
    positions = [
        (0, 300, "Links"),
        (400, 300, "Mitte"),
        (800, 300, "Rechts"),
        (200, 300, "Links-Mitte"),
        (600, 300, "Rechts-Mitte"),
    ]

    for x, y, label in positions:
        print(f"- Sound von Position: {label} ({x}, {y})")
        audio.sound.play_sound_at('bottle_collect', x, y)
        time.sleep(1)

    audio.shutdown()
    print("\n✓ 3D-Audio erfolgreich!")


def demo_volume_control():
    """Demonstriert Lautstärke-Kontrolle"""
    print_section("5. Lautstärke-Kontrolle")

    audio = AudioManager(enable_sound=True)
    if not audio.enabled:
        return

    print("\nDemonstriere Lautstärke-Anpassungen...")

    # Musik starten
    print("\n[Musik-Lautstärke]")
    audio.music.play_for_context('day', loop=True)

    print("- Normale Lautstärke (0.5)")
    audio.sound.set_music_volume(0.5)
    time.sleep(2)

    print("- Erhöhe auf 1.0")
    audio.sound.set_music_volume(1.0)
    time.sleep(2)

    print("- Reduziere auf 0.2")
    audio.sound.set_music_volume(0.2)
    time.sleep(2)

    # Master-Lautstärke
    print("\n[Master-Lautstärke]")
    print("- Normale Master-Lautstärke (0.7)")
    audio.sound.set_master_volume(0.7)
    audio.sound.set_music_volume(0.5)
    time.sleep(2)

    print("- Master-Fade-out...")
    audio.sound.fade_out_all(duration=2.0)
    time.sleep(2.5)

    print("- Master-Fade-in...")
    audio.music.play_for_context('day', loop=True)
    audio.sound.fade_in_all(duration=2.0, target_volume=0.7)
    time.sleep(2.5)

    audio.shutdown()
    print("\n✓ Lautstärke-Kontrolle erfolgreich!")


def demo_event_system():
    """Demonstriert das Event-basierte Sound-System"""
    print_section("6. Event-basiertes Sound-System")

    audio = AudioManager(enable_sound=True)
    if not audio.enabled:
        return

    print("\nTrigger verschiedene Game-Events...")

    events = [
        ('bottle_collected', {}, "Flasche gesammelt"),
        ('money_earned', {'amount': 5}, "Geld erhalten (5€)"),
        ('level_up', {}, "Level Up!"),
        ('achievement_unlocked', {}, "Achievement freigeschaltet"),
        ('police_nearby', {}, "Polizei in der Nähe!"),
        ('quest_completed', {}, "Quest abgeschlossen"),
    ]

    for event_name, data, description in events:
        print(f"- Event: {description}")
        audio.trigger_event(event_name, data)
        time.sleep(1.5)

    audio.shutdown()
    print("\n✓ Event-System erfolgreich!")


def demo_complex_scenario():
    """Demonstriert ein komplexes Szenario"""
    print_section("7. Komplexes Szenario")

    audio = AudioManager(enable_sound=True)
    if not audio.enabled:
        return

    print("\nSimuliere Gameplay-Sequenz...\n")

    # Szene 1: Morgen, Stadt
    print("[Szene 1: Morgen in der Stadt]")
    audio.music.play_for_context('day', loop=True, fade_in=True)
    audio.ambient.set_location('city', is_indoor=False)
    audio.ambient.set_time_of_day('morning')
    time.sleep(2)

    # Flaschen sammeln
    print("- Flaschen sammeln...")
    for i in range(3):
        audio.sfx.bottle_collect()
        time.sleep(0.8)

    print("- Flaschen zurückgeben...")
    audio.sfx.bottle_return()
    time.sleep(0.5)

    print("- Geld erhalten!")
    audio.sfx.money_receive(amount=5)
    time.sleep(1.5)

    # Szene 2: Regen beginnt
    print("\n[Szene 2: Es beginnt zu regnen]")
    audio.ambient.set_weather('rain', intensity=0.8)
    time.sleep(3)

    # Szene 3: Nach Hause gehen
    print("\n[Szene 3: Nach Hause gehen]")
    audio.ambient.set_location('home', is_indoor=True)
    audio.ambient.set_weather('clear', intensity=0.0)
    time.sleep(2)

    # Szene 4: Cannabis-Anbau
    print("\n[Szene 4: Pflanzen gießen]")
    audio.sfx.plant_water()
    time.sleep(2)

    # Szene 5: Abend
    print("\n[Szene 5: Abend wird Nacht]")
    audio.ambient.set_time_of_day('night')
    time.sleep(3)

    # Szene 6: Polizei!
    print("\n[Szene 6: Polizei-Warnung!]")
    audio.sfx.police_siren()
    audio.music.play_for_context('tension', loop=True, fade_in=True)
    time.sleep(3)

    # Ende
    print("\n[Ende des Szenarios]")
    print("- Fade-out aller Sounds...")
    audio.sound.fade_out_all(duration=2.0)
    time.sleep(2.5)

    audio.shutdown()
    print("\n✓ Komplexes Szenario abgeschlossen!")


def demo_statistics():
    """Zeigt Audio-System-Statistiken"""
    print_section("8. System-Statistiken")

    audio = AudioManager(enable_sound=True)
    if not audio.enabled:
        return

    # Einige Sounds abspielen
    audio.music.play_for_context('day', loop=True)
    audio.ambient.set_profile('city_day')
    audio.sfx.ui_click()

    time.sleep(1)

    # Statistiken abrufen
    stats = audio.get_stats()

    print("\nAudio-System-Statistiken:")
    print(f"\nSystem aktiviert: {stats['enabled']}")

    if 'sound_manager' in stats:
        sm = stats['sound_manager']
        print(f"\n[Sound Manager]")
        print(f"  Initialisiert: {sm['initialized']}")
        print(f"  Gecachte Sounds: {sm['cached_sounds']}")
        print(f"  Aktive Channels: {sm['active_channels']}/{sm['total_channels']}")
        print(f"  Master-Lautstärke: {sm['master_volume']:.1%}")
        print(f"  Musik-Lautstärke: {sm['music_volume']:.1%}")
        print(f"  SFX-Lautstärke: {sm['sfx_volume']:.1%}")
        print(f"  Ambient-Lautstärke: {sm['ambient_volume']:.1%}")

    if 'music' in stats:
        m = stats['music']
        print(f"\n[Musik-System]")
        print(f"  Gesamt Tracks: {m['total_tracks']}")
        print(f"  Aktueller Track: {m['current_track']}")
        print(f"  Spielt ab: {m['is_playing']}")

    if 'sfx' in stats:
        sfx = stats['sfx']
        print(f"\n[SFX-System]")
        print(f"  Kategorien: {sfx['categories']}")
        print(f"  Sound-Mappings: {sfx['total_sound_mappings']}")
        print(f"  Aktive Cooldowns: {sfx['active_cooldowns']}")
        print(f"  Pitch-Variation: {sfx['pitch_variation']}")

    if 'ambient' in stats:
        amb = stats['ambient']
        print(f"\n[Ambient-System]")
        print(f"  Aktuelles Profil: {amb['current_profile']}")
        print(f"  Aktive Layers: {amb['active_layers']}")
        print(f"  Wetter: {amb['weather']} (Intensität: {amb['weather_intensity']:.1%})")
        print(f"  Tageszeit: {amb['time_of_day']}")
        print(f"  Läuft: {amb['running']}")

    audio.shutdown()
    print("\n✓ Statistiken erfolgreich abgerufen!")


def main():
    """Hauptfunktion"""
    pygame.init()

    print("\n" + "="*60)
    print("  PFANDTYCOON - AUDIO-SYSTEM DEMO")
    print("="*60)
    print("\nDieses Demo zeigt alle Features des prozeduralen Audio-Systems.")
    print("Bitte stelle sicher, dass deine Lautsprecher eingeschaltet sind!")

    # Menü
    demos = [
        ("1", "Sound-Generierung", demo_sound_generation),
        ("2", "Musik-System", demo_music_system),
        ("3", "Ambient-System", demo_ambient_system),
        ("4", "3D-Audio", demo_3d_audio),
        ("5", "Lautstärke-Kontrolle", demo_volume_control),
        ("6", "Event-System", demo_event_system),
        ("7", "Komplexes Szenario", demo_complex_scenario),
        ("8", "System-Statistiken", demo_statistics),
        ("9", "Alle Demos", None),
        ("0", "Beenden", None),
    ]

    while True:
        print("\n" + "-"*60)
        print("Wähle eine Demo:")
        print("-"*60)
        for key, name, _ in demos:
            print(f"  [{key}] {name}")
        print("-"*60)

        choice = input("\nDeine Wahl: ").strip()

        if choice == "0":
            print("\nAuf Wiedersehen!")
            break

        elif choice == "9":
            print("\nFühre alle Demos aus...")
            for key, name, func in demos:
                if func:
                    try:
                        func()
                        time.sleep(1)
                    except KeyboardInterrupt:
                        print("\n\nDemo unterbrochen!")
                        break
                    except Exception as e:
                        print(f"\n✗ Fehler in Demo '{name}': {e}")
            print("\n✓ Alle Demos abgeschlossen!")

        else:
            demo = next((d for d in demos if d[0] == choice), None)
            if demo and demo[2]:
                try:
                    demo[2]()
                except KeyboardInterrupt:
                    print("\n\nDemo unterbrochen!")
                except Exception as e:
                    print(f"\n✗ Fehler: {e}")
            else:
                print("\n✗ Ungültige Auswahl!")

        input("\nDrücke Enter zum Fortfahren...")

    pygame.quit()
    sys.exit(0)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nProgramm beendet.")
        pygame.quit()
        sys.exit(0)
