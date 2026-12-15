# HotkeySettings
# Created by drewc Apr 22 2024
import os
import platform
import sys
from enum import IntEnum
from typing import List, Type

from otp.camera.CameraGlobals import CameraMode
from otp.otpbase import OTPLocalizer, OTPGlobals
from otp.settings.TOMLSettings import TOMLSettings
from toontown.social.SocialGlobals import ELoginPopupTypes, ETeleportRequestTypes
from toontown.toonbase.SettingsBase import SettingsCategory, FloatSetting, BoolSetting, IntegerSetting, StringSetting, EnumSetting, ListSetting, SettingBase


class HotkeySettingsMgr(TOMLSettings):
    globalSettings = None

    def __init__(self):
        TOMLSettings.__init__(self, 'hotkeys.toml')


HotkeySettingsManager = HotkeySettingsMgr()

""" Movement """


class HotkeySetting(StringSetting):
    SETTINGS_FILE = HotkeySettingsManager
    @classmethod
    def getPressed(cls) -> str:
        return f'hotkey-{cls.getSettingString()}'

    @classmethod
    def getReleased(cls) -> str:
        return f'hotkey-{cls.getSettingString()}-up'


class MoveForward(HotkeySetting):
    CATEGORY = SettingsCategory.HOTKEY_MOVEMENT
    DEFAULT = 'w'

class MoveBackward(HotkeySetting):
    CATEGORY = SettingsCategory.HOTKEY_MOVEMENT
    DEFAULT = 's'

class MoveLeft(HotkeySetting):
    CATEGORY = SettingsCategory.HOTKEY_MOVEMENT
    DEFAULT = 'a'

class MoveRight(HotkeySetting):
    CATEGORY = SettingsCategory.HOTKEY_MOVEMENT
    DEFAULT = 'd'

class Jump(HotkeySetting):
    CATEGORY = SettingsCategory.HOTKEY_MOVEMENT
    DEFAULT = 'space'

class Action(HotkeySetting):
    CATEGORY = SettingsCategory.HOTKEY_MOVEMENT
    DEFAULT = 'e'

class FlyDescend(HotkeySetting):
    CATEGORY = SettingsCategory.HOTKEY_MOVEMENT
    DEFAULT = 'control'

# == INTERACTION ==
class ToggleBook(HotkeySetting):
    CATEGORY = SettingsCategory.HOTKEY_INTERACTION
    DEFAULT = 'b'

class ExitActivity(HotkeySetting):
    CATEGORY = SettingsCategory.HOTKEY_INTERACTION
    DEFAULT = 'escape'

class PeekTasks(HotkeySetting):
    CATEGORY = SettingsCategory.HOTKEY_INTERACTION
    DEFAULT = 'o'

class PeekInventory(HotkeySetting):
    CATEGORY = SettingsCategory.HOTKEY_INTERACTION
    DEFAULT = 'i'

class ToggleSocialMenu(HotkeySetting):
    CATEGORY = SettingsCategory.HOTKEY_INTERACTION
    DEFAULT = 'p'

class ToggleMiniMap(HotkeySetting):
    CATEGORY = SettingsCategory.HOTKEY_INTERACTION
    DEFAULT = 'm'

class ToggleMagicMenu(HotkeySetting):
    CATEGORY = SettingsCategory.HOTKEY_INTERACTION
    DEFAULT = 'meta' if sys.platform == 'darwin' else 'insert'

class TakeScreenshot(HotkeySetting):
    CATEGORY = SettingsCategory.HOTKEY_INTERACTION
    DEFAULT = 'f9'

class Chat(HotkeySetting):
    CATEGORY = SettingsCategory.HOTKEY_INTERACTION
    DEFAULT = 't'

class Interact(HotkeySetting):
    CATEGORY = SettingsCategory.HOTKEY_INTERACTION
    DEFAULT = 'f'

# == MISC ==
class NextCameraView(HotkeySetting):
    CATEGORY = SettingsCategory.HOTKEY_MISC
    DEFAULT = 'tab'

class PreviousCameraView(HotkeySetting):
    CATEGORY = SettingsCategory.HOTKEY_MISC
    DEFAULT = 'shift-tab'

class ResetCameraView(HotkeySetting):
    CATEGORY = SettingsCategory.HOTKEY_MISC
    DEFAULT = 'control-tab'

class CameraModeMenu(HotkeySetting):
    CATEGORY = SettingsCategory.HOTKEY_MISC
    DEFAULT = 'f5'

class ZoomIn(HotkeySetting):
    CATEGORY = SettingsCategory.HOTKEY_MISC
    DEFAULT = 'page_up'

class ZoomOut(HotkeySetting):
    CATEGORY = SettingsCategory.HOTKEY_MISC
    DEFAULT = 'page_down'

class ToggleNametagVisibility(HotkeySetting):
    CATEGORY = SettingsCategory.HOTKEY_MISC
    DEFAULT = 'f2'

class ToggleMarginVisibility(HotkeySetting):
    CATEGORY = SettingsCategory.HOTKEY_MISC
    DEFAULT = 'f3'

class ToggleOobeCamera(HotkeySetting):
    CATEGORY = SettingsCategory.HOTKEY_MISC
    DEFAULT = 'f4'

class PropGeneratorRotateModifier(HotkeySetting):
    CATEGORY = SettingsCategory.HOTKEY_MISC
    DEFAULT = 'z'

class PropGeneratorDecreaseGridSize(HotkeySetting):
    CATEGORY = SettingsCategory.HOTKEY_MISC
    DEFAULT = '['

class PropGeneratorIncreaseGridSize(HotkeySetting):
    CATEGORY = SettingsCategory.HOTKEY_MISC
    DEFAULT = ']'

class PropGeneratorPreviousProp(HotkeySetting):
    CATEGORY = SettingsCategory.HOTKEY_MISC
    DEFAULT = 'mouse4'

class PropGeneratorNextProp(HotkeySetting):
    CATEGORY = SettingsCategory.HOTKEY_MISC
    DEFAULT = 'mouse5'

# == DEBUG ==
class ToggleDebugOverlay(HotkeySetting):
    CATEGORY = SettingsCategory.HOTKEY_DEBUG
    DEFAULT = 'shift-f1'

class DebugFacility(HotkeySetting):
    CATEGORY = SettingsCategory.HOTKEY_DEBUG
    DEFAULT = 'shift-f2'

class ToggleTaskMgrOverlay(HotkeySetting):
    CATEGORY = SettingsCategory.HOTKEY_DEBUG
    DEFAULT = 'shift-control-f1'

class ToggleIvalOverlay(HotkeySetting):
    CATEGORY = SettingsCategory.HOTKEY_DEBUG
    DEFAULT = 'shift-control-f2'

class DebugSync(HotkeySetting):
    CATEGORY = SettingsCategory.HOTKEY_DEBUG
    DEFAULT = 'shift-f6'

class DebugGarbageCollector(HotkeySetting):
    CATEGORY = SettingsCategory.HOTKEY_DEBUG
    DEFAULT = 'shift-f11'

class DebugCamera(HotkeySetting):
    CATEGORY = SettingsCategory.HOTKEY_DEBUG
    DEFAULT = 'shift-f12'


def getAllHotkeys() -> List[type]:
    keys = []
    for item in list(globals().values()):
        if isinstance(item, type) and issubclass(item, HotkeySetting) and item is not HotkeySetting:
            if item.SETTINGS_FILE is None:
                continue
            keys.append(item)
    return keys


# OTPGlobals.AllHotkeys uses its own key constants; map each one to the HotkeySetting class that
# actually drives that binding. Keys missing here (e.g. the "X-up" close entries) have no setting.
_HOTKEY_SETTING_NAMES = {
    OTPGlobals.HotkeyMovement: {OTPGlobals.HotkeyUp: 'MoveForward',
        OTPGlobals.HotkeyDown: 'MoveBackward',
        OTPGlobals.HotkeyLeft: 'MoveLeft',
        OTPGlobals.HotkeyRight: 'MoveRight',
        OTPGlobals.HotkeyJump: 'Jump',
        OTPGlobals.HotkeyAction: 'Action',
        OTPGlobals.HotkeyDescend: 'FlyDescend'},
    OTPGlobals.HotkeyInteraction: {OTPGlobals.HotkeyBook: 'ToggleBook',
        OTPGlobals.HotkeyBookSecondary: 'ExitActivity',
        OTPGlobals.HotkeyTasks: 'PeekTasks',
        OTPGlobals.HotkeyInventory: 'PeekInventory',
        OTPGlobals.HotkeyFriends: 'ToggleSocialMenu',
        OTPGlobals.HotkeyMap: 'ToggleMiniMap',
        OTPGlobals.HotkeyMagicMenu: 'ToggleMagicMenu',
        OTPGlobals.HotkeyScreenshot: 'TakeScreenshot',
        OTPGlobals.HotkeyChat: 'Chat',
        OTPGlobals.HotkeyInteract: 'Interact'},
    OTPGlobals.HotkeyDebug: {OTPGlobals.HotkeyDebugInfo: 'ToggleDebugOverlay',
        OTPGlobals.HotkeyFacilityDebug: 'DebugFacility',
        OTPGlobals.HotkeyCameraDebug: 'DebugCamera',
        OTPGlobals.HotkeyGarbage: 'DebugGarbageCollector',
        OTPGlobals.HotkeySync: 'DebugSync',
        OTPGlobals.HotkeyTaskMgr: 'ToggleTaskMgrOverlay',
        OTPGlobals.HotkeyIval: 'ToggleIvalOverlay'},
    OTPGlobals.HotkeyMisc: {OTPGlobals.HotkeyCameraForward: 'NextCameraView',
        OTPGlobals.HotkeyCameraBackward: 'PreviousCameraView',
        OTPGlobals.HotkeyCameraMode: 'CameraModeMenu',
        OTPGlobals.HotkeyPageUp: 'ZoomIn',
        OTPGlobals.HotkeyPageDown: 'ZoomOut',
        OTPGlobals.HotkeyNametags: 'ToggleNametagVisibility',
        OTPGlobals.HotkeyMargins: 'ToggleMarginVisibility',
        OTPGlobals.HotkeyOobe: 'ToggleOobeCamera'},
}


def getHotkeySetting(category: int, hotkey: int) -> Type[HotkeySetting] | None:
    """Find the HotkeySetting class that drives OTPGlobals.AllHotkeys[category][hotkey]."""
    categoryName = OTPGlobals.Hotkeys[category]
    settingName = _HOTKEY_SETTING_NAMES.get(categoryName, {}).get(hotkey)
    if not settingName:
        return None
    for key in getAllHotkeys():
        if key.__name__ == settingName:
            return key
    return None
