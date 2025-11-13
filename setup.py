#!/usr/bin/env python3
"""
Pfandtycoon - Setup Script
Automatische Installation und Konfiguration

Dieses Script:
- Prüft Python-Version
- Installiert Dependencies
- Erstellt Verzeichnisse
- Prüft System-Requirements
- Führt ersten Test durch
"""

import sys
import os
import subprocess
import platform
from pathlib import Path


class Colors:
    """ANSI Farben für Terminal"""
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BLUE = '\033[94m'
    BOLD = '\033[1m'
    END = '\033[0m'


def print_header(text: str):
    """Druckt formatierten Header"""
    print(f"\n{Colors.BOLD}{Colors.BLUE}{'=' * 60}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.BLUE}{text.center(60)}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.BLUE}{'=' * 60}{Colors.END}\n")


def print_success(text: str):
    """Druckt Erfolgs-Nachricht"""
    print(f"{Colors.GREEN}✓ {text}{Colors.END}")


def print_warning(text: str):
    """Druckt Warnung"""
    print(f"{Colors.YELLOW}⚠ {text}{Colors.END}")


def print_error(text: str):
    """Druckt Fehler"""
    print(f"{Colors.RED}✗ {text}{Colors.END}")


def print_info(text: str):
    """Druckt Info"""
    print(f"{Colors.BLUE}ℹ {text}{Colors.END}")


def check_python_version() -> bool:
    """Prüft Python-Version"""
    print_info("Prüfe Python-Version...")

    version = sys.version_info
    required = (3, 7)

    if version >= required:
        print_success(f"Python {version.major}.{version.minor}.{version.micro}")
        return True
    else:
        print_error(f"Python {required[0]}.{required[1]}+ erforderlich!")
        print_error(f"Aktuelle Version: {version.major}.{version.minor}.{version.micro}")
        return False


def check_pip() -> bool:
    """Prüft ob pip verfügbar ist"""
    print_info("Prüfe pip...")

    try:
        result = subprocess.run(
            [sys.executable, "-m", "pip", "--version"],
            capture_output=True,
            text=True
        )
        if result.returncode == 0:
            print_success("pip verfügbar")
            return True
        else:
            print_error("pip nicht verfügbar!")
            return False
    except Exception as e:
        print_error(f"pip-Fehler: {e}")
        return False


def install_dependencies() -> bool:
    """Installiert Dependencies"""
    print_info("Installiere Dependencies...")

    requirements_file = Path(__file__).parent / "requirements.txt"

    if not requirements_file.exists():
        print_error("requirements.txt nicht gefunden!")
        return False

    try:
        result = subprocess.run(
            [sys.executable, "-m", "pip", "install", "-r", str(requirements_file)],
            capture_output=True,
            text=True
        )

        if result.returncode == 0:
            print_success("Dependencies installiert")
            return True
        else:
            print_error("Fehler bei Installation:")
            print(result.stderr)
            return False
    except Exception as e:
        print_error(f"Installations-Fehler: {e}")
        return False


def create_directories():
    """Erstellt benötigte Verzeichnisse"""
    print_info("Erstelle Verzeichnisse...")

    dirs = [
        "saves",
        "screenshots",
        "logs",
        "assets/images",
        "assets/sounds",
        "assets/music"
    ]

    for dir_path in dirs:
        full_path = Path(__file__).parent / dir_path
        full_path.mkdir(parents=True, exist_ok=True)
        print_success(f"Verzeichnis erstellt: {dir_path}")


def check_pygame() -> bool:
    """Prüft Pygame-Installation"""
    print_info("Prüfe Pygame...")

    try:
        import pygame
        print_success(f"Pygame {pygame.version.ver} installiert")

        # Test Pygame Init
        pygame.init()
        pygame.quit()
        print_success("Pygame funktioniert")

        return True
    except ImportError:
        print_error("Pygame nicht installiert!")
        return False
    except Exception as e:
        print_error(f"Pygame-Fehler: {e}")
        return False


def check_system_info():
    """Zeigt System-Informationen"""
    print_info("System-Informationen:")

    print(f"  OS: {platform.system()} {platform.release()}")
    print(f"  Architecture: {platform.machine()}")
    print(f"  Python: {platform.python_version()}")
    print(f"  Python Implementation: {platform.python_implementation()}")


def test_imports() -> bool:
    """Testet wichtige Imports"""
    print_info("Teste Imports...")

    required_modules = [
        "pygame",
        "json",
        "os",
        "sys",
        "datetime",
        "random",
        "typing"
    ]

    all_ok = True

    for module_name in required_modules:
        try:
            __import__(module_name)
            print_success(f"  {module_name}")
        except ImportError as e:
            print_error(f"  {module_name} - FEHLER: {e}")
            all_ok = False

    return all_ok


def test_project_structure() -> bool:
    """Prüft Projekt-Struktur"""
    print_info("Prüfe Projekt-Struktur...")

    required_files = [
        "pfandtycoon_complete.py",
        "launcher.py",
        "requirements.txt",
        "src/__init__.py",
        "src/config.py",
        "src/game_controller.py",
        "src/game_integration.py"
    ]

    all_ok = True

    for file_path in required_files:
        full_path = Path(__file__).parent / file_path
        if full_path.exists():
            print_success(f"  {file_path}")
        else:
            print_warning(f"  {file_path} - FEHLT")
            all_ok = False

    return all_ok


def create_launcher_scripts():
    """Erstellt Launcher-Scripts für verschiedene Plattformen"""
    print_info("Erstelle Launcher-Scripts...")

    # Windows BAT
    if platform.system() == "Windows":
        bat_content = """@echo off
echo Starting Pfandtycoon Launcher...
python launcher.py
pause
"""
        with open("start_launcher.bat", "w") as f:
            f.write(bat_content)
        print_success("start_launcher.bat erstellt")

        # Game direkt
        bat_game_content = """@echo off
echo Starting Pfandtycoon...
python pfandtycoon_complete.py
pause
"""
        with open("start_game.bat", "w") as f:
            f.write(bat_game_content)
        print_success("start_game.bat erstellt")

    # Unix/Linux/Mac SH
    else:
        sh_content = """#!/bin/bash
echo "Starting Pfandtycoon Launcher..."
python3 launcher.py
"""
        with open("start_launcher.sh", "w") as f:
            f.write(sh_content)

        # Mache ausführbar
        os.chmod("start_launcher.sh", 0o755)
        print_success("start_launcher.sh erstellt")

        # Game direkt
        sh_game_content = """#!/bin/bash
echo "Starting Pfandtycoon..."
python3 pfandtycoon_complete.py
"""
        with open("start_game.sh", "w") as f:
            f.write(sh_game_content)

        os.chmod("start_game.sh", 0o755)
        print_success("start_game.sh erstellt")


def run_quick_test() -> bool:
    """Führt schnellen Test durch"""
    print_info("Führe Quick-Test durch...")

    try:
        # Test Config Import
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))
        from src.config import SCREEN_WIDTH, SCREEN_HEIGHT
        print_success(f"  Config geladen ({SCREEN_WIDTH}x{SCREEN_HEIGHT})")

        # Test Pygame Surface Creation
        import pygame
        pygame.init()
        test_surface = pygame.Surface((100, 100))
        pygame.quit()
        print_success("  Pygame Surface-Test bestanden")

        return True
    except Exception as e:
        print_error(f"  Test fehlgeschlagen: {e}")
        return False


def print_final_instructions():
    """Druckt finale Anweisungen"""
    print_header("Installation Abgeschlossen!")

    print(f"{Colors.BOLD}Wie man das Spiel startet:{Colors.END}\n")

    if platform.system() == "Windows":
        print("  1. Doppelklick auf 'start_launcher.bat' für Launcher")
        print("  2. Oder Doppelklick auf 'start_game.bat' für direkten Start")
        print("  3. Oder in der Kommandozeile: python launcher.py")
    else:
        print("  1. Terminal: ./start_launcher.sh für Launcher")
        print("  2. Oder: ./start_game.sh für direkten Start")
        print("  3. Oder: python3 launcher.py")

    print(f"\n{Colors.BOLD}Tastenkombinationen:{Colors.END}")
    print("  ESC        - Pause")
    print("  F1         - Hilfe/Tutorial")
    print("  F5         - Quicksave")
    print("  F9         - Quickload")
    print("  F11        - Fullscreen Toggle")
    print("  F12        - Screenshot")

    print(f"\n{Colors.BOLD}Ingame-Shortcuts:{Colors.END}")
    print("  I - Inventar")
    print("  M - Map")
    print("  C - Cannabis-Menü")
    print("  N - NPC-Menü")
    print("  S - Skills")
    print("  T - Tutorial Toggle")

    print(f"\n{Colors.BOLD}Dokumentation:{Colors.END}")
    print("  Siehe SPIELANLEITUNG.md für detaillierte Anleitung")
    print("  Siehe FEATURES.md für Feature-Liste")
    print("  Siehe CHANGELOG.md für Änderungen")

    print(f"\n{Colors.GREEN}{Colors.BOLD}Viel Spaß beim Spielen!{Colors.END}\n")


def main():
    """Hauptfunktion"""
    print_header("Pfandtycoon Setup")

    print("Dieses Script installiert und konfiguriert Pfandtycoon.\n")

    # Checks
    checks = [
        ("Python-Version", check_python_version),
        ("pip", check_pip),
        ("System-Info", lambda: (check_system_info(), True)[1]),
    ]

    for check_name, check_func in checks:
        if not check_func():
            print_error(f"\n{check_name}-Check fehlgeschlagen!")
            print_error("Setup kann nicht fortgesetzt werden.")
            sys.exit(1)

    # Installation
    print_header("Installation")

    if not install_dependencies():
        print_warning("Dependency-Installation fehlgeschlagen!")
        print_info("Versuche manuell: pip install -r requirements.txt")
        sys.exit(1)

    # Setup
    print_header("Setup")

    create_directories()
    create_launcher_scripts()

    # Tests
    print_header("Tests")

    test_imports()
    test_project_structure()
    check_pygame()
    run_quick_test()

    # Fertig
    print_final_instructions()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n\n{Colors.YELLOW}Setup abgebrochen.{Colors.END}")
        sys.exit(0)
    except Exception as e:
        print(f"\n\n{Colors.RED}FEHLER: {e}{Colors.END}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
