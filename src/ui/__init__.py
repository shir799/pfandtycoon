"""
Pfandtycoon UI-System
Komplettes UI-Framework für das Pfandtycoon-Spiel
"""

from .ui_manager import UIManager
from .hud import HUD, DebugOverlay
from .menus import (
    MainMenu, PauseMenu, InventoryMenu, ShopMenu,
    UpgradeMenu, StatsMenu, OptionsMenu
)
from .dialogs import (
    MessageDialog, ConfirmDialog, ConversationDialog,
    Notification, NotificationManager
)
from .widgets import (
    Button, Label, ProgressBar, Checkbox, Slider,
    ScrollableList, InputBox
)
from .styles import Colors, Fonts, UIStyle

__all__ = [
    # Manager
    'UIManager',

    # HUD
    'HUD',
    'DebugOverlay',

    # Menus
    'MainMenu',
    'PauseMenu',
    'InventoryMenu',
    'ShopMenu',
    'UpgradeMenu',
    'StatsMenu',
    'OptionsMenu',

    # Dialogs
    'MessageDialog',
    'ConfirmDialog',
    'ConversationDialog',
    'Notification',
    'NotificationManager',

    # Widgets
    'Button',
    'Label',
    'ProgressBar',
    'Checkbox',
    'Slider',
    'ScrollableList',
    'InputBox',

    # Styles
    'Colors',
    'Fonts',
    'UIStyle',
]
