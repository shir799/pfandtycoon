#!/usr/bin/env python3
"""
Pfandtycoon - Haupt-Entry-Point
Ein Spiel über das Sammeln von Pfandflaschen

Starte das Spiel mit: python main.py
"""

import sys
import os

# Füge das src-Verzeichnis zum Python-Pfad hinzu
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from game import Game


def main():
    """
    Hauptfunktion - Startet das Spiel
    """
    print("=" * 60)
    print("  PFANDTYCOON - Sammle Pfandflaschen und werde reich!")
    print("=" * 60)
    print()
    print("Steuerung:")
    print("  - Klicke auf Orte um dorthin zu reisen")
    print("  - Klicke auf 'Nach Flaschen suchen' um zu sammeln")
    print("  - Gehe zum Pfandautomaten um Flaschen abzugeben")
    print("  - Schlafe Zuhause um zum nächsten Tag zu springen")
    print("  - ESC oder 'Spiel beenden' zum Beenden")
    print("  - LEERTASTE zum Pausieren/Fortsetzen")
    print()
    print("Tipps:")
    print("  - Achte auf deine Energie - jede Aktion kostet Energie")
    print("  - Am Wochenende gibt es mehr Flaschen an manchen Orten")
    print("  - Verschiedene Flaschentypen haben unterschiedliche Werte")
    print("  - Reisen kostet Geld - plane deine Routen!")
    print()
    print("Viel Erfolg beim Sammeln!")
    print("=" * 60)
    print()

    try:
        # Erstelle und starte das Spiel
        game = Game()
        game.run()
    except Exception as e:
        print(f"\nFehler beim Ausführen des Spiels: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
