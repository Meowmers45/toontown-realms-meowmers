# ClientSettings
# Created by drewc Apr 15 2024
import os
import platform
import sys
from enum import IntEnum

from panda3d.core import Vec4
from typing import List

from otp.settings.TOMLSettings import TOMLSettings
from toontown.social.SocialGlobals import ELoginPopupTypes, ETeleportRequestTypes
from toontown.toonbase.SettingsBase import SettingsCategory, FloatSetting, BoolSetting, IntegerSetting, StringSetting, \
    EnumSetting, ListSetting, SettingBase, SettingsWarning
from toontown.toonbase.ToontownSettings import ASPECT_RATIOS
from toontown.toontowngui.ColorUtils import hsvToRgb


class EChatFilterMode(IntEnum):
    DEFAULT = 0
    CENSOR = 1
    WHITELIST = 2


class EScreenshotFormat(IntEnum):
    JPG = 0
    PNG = 1
    TGA = 2
    TIF = 3
    EXR = 4


class EScreenshotDirectory(IntEnum):
    GAME = 0
    WINPHOTOS = 1


class EDisplayMode(IntEnum):
    WINDOWED = 0
    FULLSCREEN = 1
    BORDERLESS = 2


class EAnisotropicFiltering(IntEnum):
    OFF = 0
    AF_2x = 1
    AF_4x = 2
    AF_8x = 3
    AF_16x = 4


class EAntiAliasing(IntEnum):
    OFF = 0
    MSAA_2x = 1
    MSAA_4x = 2
    MSAA_8x = 3


class EAspectRatio(IntEnum):
    ADAPTIVE = 0
    FORCED_4_3 = 1
    FORCED_16_9 = 2
    FORCED_21_9 = 3


class EMaxFPS(IntEnum):
    UNLIMITED = 0
    LOCKED_30 = 1
    LOCKED_60 = 2
    LOCKED_120 = 3
    LOCKED_144 = 4
    LOCKED_165 = 5
    LOCKED_240 = 6
    LOCKED_360 = 7


class EReflectionQuality(IntEnum):
    OFF = 0
    LOW = 1
    MEDIUM = 2
    HIGH = 3
    ULTRA = 4


class ECameraMode(IntEnum):
    ORBITAL = 0
    CLASSIC = 1
    FIRSTPERSON = 2


class ETeleportGreeting(IntEnum):
    HI = 0
    HEYA = 1
    HELLO = 2
    HOWDY = 3
    WHATS_UP = 4
    YO = 5
    GREETINGS = 6
    HOW_ARE_YOU = 7
    TOON_NAME = 8
    NO_GREETING = 9


class ClientSettingsMgr(TOMLSettings):
    globalSettings = None

    def __init__(self):
        TOMLSettings.__init__(self, 'client.toml')


ClientSettingsManager = ClientSettingsMgr()

# == GAME ==
class SmoothThrowing(BoolSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.GAME
    DEFAULT = True

class AllowServerPATScreens(BoolSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.GAME
    DEFAULT = True

class MagicWordActivator(IntegerSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.GAME
    DEFAULT = 0
    MIN = 0
    MAX = 5

class PropGeneratorCollisions(BoolSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.GAME
    DEFAULT = True
    CHANGE_WARNING = SettingsWarning.SWReload

class DefaultCameraMode(EnumSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.GAME
    ENUM = ECameraMode
    DEFAULT = ECameraMode.ORBITAL

class ScreenshotFormat(EnumSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.GAME
    ENUM = EScreenshotFormat
    DEFAULT = EScreenshotFormat.JPG

class ScreenshotDirectory(EnumSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.GAME
    ENUM = EScreenshotDirectory
    DEFAULT = EScreenshotDirectory.GAME

class TeleportGreeting(EnumSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.GAME
    ENUM = ETeleportGreeting
    DEFAULT = ETeleportGreeting.HI

class WantDiscordRPC(BoolSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.GAME
    DEFAULT = True
    CHANGE_WARNING = SettingsWarning.SWRestart

# == AUDIO ==

class MusicEnabled(BoolSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.SOUND
    DEFAULT = True

    @classmethod
    def onUpdate(cls, value):
        base.updateSfxMgrs()

class MusicVolume(FloatSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.SOUND
    DEFAULT = 0.35
    MIN = 0.0
    MAX = 1.0

    @classmethod
    def onUpdate(cls, value):
        base.updateSfxMgrs()

class VolumeMasterEnabled(BoolSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.SOUND
    DEFAULT = True

    @classmethod
    def onUpdate(cls, value):
        base.updateSfxMgrs()

class VolumeMaster(FloatSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.SOUND
    DEFAULT = 0.35
    MIN = 0.0
    MAX = 1.0

    @classmethod
    def onUpdate(cls, value):
        base.updateSfxMgrs()

class VolumeSFXEnabled(BoolSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.SOUND
    DEFAULT = True

    @classmethod
    def onUpdate(cls, value):
        base.updateSfxMgrs()

class VolumeSFX(FloatSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.SOUND
    DEFAULT = 1.0
    MIN = 0.0
    MAX = 1.0

    @classmethod
    def onUpdate(cls, value):
        base.updateSfxMgrs()

class VolumeDialogEnabled(BoolSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.SOUND
    DEFAULT = True

    @classmethod
    def onUpdate(cls, value):
        base.updateSfxMgrs()

class VolumeDialog(FloatSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.SOUND
    DEFAULT = 1.0
    MIN = 0.0
    MAX = 1.0

    @classmethod
    def onUpdate(cls, value):
        base.updateSfxMgrs()

class VolumeBattleEnabled(BoolSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.SOUND
    DEFAULT = True

    @classmethod
    def onUpdate(cls, value):
        base.updateSfxMgrs()

class VolumeBattle(FloatSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.SOUND
    DEFAULT = 1.0
    MIN = 0.0
    MAX = 1.0

    @classmethod
    def onUpdate(cls, value):
        base.updateSfxMgrs()

class VolumeEnvironmentEnabled(BoolSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.SOUND
    DEFAULT = True

    @classmethod
    def onUpdate(cls, value):
        base.updateSfxMgrs()

class VolumeEnvironment(FloatSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.SOUND
    DEFAULT = 1.0
    MIN = 0.0
    MAX = 1.0

    @classmethod
    def onUpdate(cls, value):
        base.updateSfxMgrs()

class VolumeStreetPropsEnabled(BoolSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.SOUND
    DEFAULT = True

    @classmethod
    def onUpdate(cls, value):
        base.updateSfxMgrs()

class VolumeStreetProps(FloatSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.SOUND
    DEFAULT = 1.0
    MIN = 0.0
    MAX = 1.0

    @classmethod
    def onUpdate(cls, value):
        base.updateSfxMgrs()

class VolumeGuiEnabled(BoolSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.SOUND
    DEFAULT = True

    @classmethod
    def onUpdate(cls, value):
        base.updateSfxMgrs()

class VolumeGui(FloatSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.SOUND
    DEFAULT = 1.0
    MIN = 0.0
    MAX = 1.0

    @classmethod
    def onUpdate(cls, value):
        base.updateSfxMgrs()


class ToonChatSounds(BoolSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.SOUND
    DEFAULT = True

class PropSounds(BoolSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.SOUND
    DEFAULT = True

class TextToSpeechEnabled(BoolSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.SOUND
    DEFAULT = False

class TextToSpeechVolume(FloatSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.SOUND
    DEFAULT = 0.35
    MIN = 0.0
    MAX = 1.0


def getDefaultTTSPath() -> str:
    if sys.platform == 'win32':
        if platform.machine().endswith('64'):
            programFiles = os.environ['PROGRAMFILES(x86)']
        else:
            programFiles = os.environ['PROGRAMFILES']
        defaultPath = programFiles + '\\eSpeak\\command_line\\espeak'
    elif sys.platform == 'linux2':
        defaultPath = '/usr/bin/espeak'
    else:
        defaultPath = ''
    return defaultPath

class TextToSpeechPath(StringSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.SOUND
    DEFAULT = getDefaultTTSPath()

class JapanDialog(BoolSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.SOUND
    DEFAULT = False

# == VIDEO ==
class DisplayMode(EnumSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.VIDEO
    ENUM = EDisplayMode
    DEFAULT = EDisplayMode.WINDOWED

class Resolution(ListSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.VIDEO
    TYPE = int
    DEFAULT = [1280, 720]
    LENGTH = 2

class AnisotropicFiltering(EnumSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.VIDEO
    ENUM = EAnisotropicFiltering
    DEFAULT = EAnisotropicFiltering.AF_4x
    CHANGE_WARNING = SettingsWarning.SWRestart

class AntiAliasing(EnumSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.VIDEO
    ENUM = EAntiAliasing
    DEFAULT = EAntiAliasing.MSAA_2x
    CHANGE_WARNING = SettingsWarning.SWRestart

class AspectRatio(EnumSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.VIDEO
    ENUM = EAspectRatio
    DEFAULT = EAspectRatio.ADAPTIVE

    @classmethod
    def onUpdate(cls, value):
        base.setAspectRatio(ASPECT_RATIOS[value])

class ShtickerBookBackground(ListSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.GAME
    TYPE = int
    DEFAULT = [266, 87, 40, 70]
    LENGTH = 4

    @classmethod
    def onUpdate(cls, value: List[int]):
        base.cr.makeACogEgg = value == [0, 0, 0, 0]

        if hasattr(base, 'localAvatar'):
            if value[3] == 1.0:
                base.render.hide()
            else:
                base.render.show()
            base.localAvatar.book.background.setColor(Vec4(*hsvToRgb(*value)))

class ShtickerBookScale(FloatSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.GAME
    DEFAULT = 1.0
    MIN = 0.9
    MAX = 1.1

    @classmethod
    def onUpdate(cls, value):
        # Force the book to update live, the book itself only checks when opened
        if hasattr(base, 'localAvatar') and hasattr(base.localAvatar, 'book'):
            base.localAvatar.book.updateScale()

class PropSpawnerGUIScale(FloatSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.VIDEO
    DEFAULT = 1.0
    MIN = 0.75
    MAX = 1.0

class SmoothAnimations(BoolSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.VIDEO
    DEFAULT = True
    CHANGE_WARNING = SettingsWarning.SWRestart

class StreetMapOpacity(FloatSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.VIDEO
    DEFAULT = 1.0
    MIN = 0.25
    MAX = 1.0

class VerticalSync(BoolSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.VIDEO
    DEFAULT = True
    CHANGE_WARNING = SettingsWarning.SWRestart

class VisualizeCollisionGenerators(BoolSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.VIDEO
    DEFAULT = True

class CameraFOV(FloatSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.VIDEO
    DEFAULT = 39
    MIN = 30
    MAX = 120

class ReflectionQuality(EnumSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.VIDEO
    ENUM = EReflectionQuality
    DEFAULT = EReflectionQuality.MEDIUM
    CHANGE_WARNING = SettingsWarning.SWReload

class AvatarLODs(BoolSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.VIDEO
    DEFAULT = True
    CHANGE_WARNING = SettingsWarning.SWReload

class AvatarFrustumCulling(BoolSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.VIDEO
    DEFAULT = False
    CHANGE_WARNING = SettingsWarning.SWReload

class GUIAnimations(BoolSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.VIDEO
    DEFAULT = True

class FrameRateCap(EnumSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.VIDEO
    ENUM = EMaxFPS
    DEFAULT = EMaxFPS.LOCKED_165

# == SOCIAL ==
class AcceptingNewFriends(BoolSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.SOCIAL
    DEFAULT = True

class AcceptingNonFriendWhispers(BoolSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.SOCIAL
    DEFAULT = True

class GlobalChatPopups(BoolSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.SOCIAL
    DEFAULT = True

class LoginMessages(EnumSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.SOCIAL
    ENUM = ELoginPopupTypes
    DEFAULT = ELoginPopupTypes.EVERYONE

class TeleportRequests(EnumSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.SOCIAL
    ENUM = ETeleportRequestTypes
    DEFAULT = ETeleportRequestTypes.EVERYONE

class ChatFilterMode(EnumSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.SOCIAL
    ENUM = EChatFilterMode
    DEFAULT = EChatFilterMode.CENSOR

# == CONTROLS ==
class DoorInteraction(BoolSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.CONTROL
    DEFAULT = True

class NPCInteraction(BoolSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.CONTROL
    DEFAULT = True

class ActivityInteraction(BoolSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.CONTROL
    DEFAULT = True

class CogInteraction(BoolSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.CONTROL
    DEFAULT = False

class CameraSensitivity(FloatSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.CONTROL
    DEFAULT = 0.24
    MIN = 0.1
    MAX = 1.0
    
class GamepadCameraSensitivity(FloatSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.CONTROL
    DEFAULT = 0.5
    MIN = 0.1
    MAX = 1.0

# == HIDDEN ==
class LastWelcomeVersion(StringSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.HIDDEN
    DEFAULT = '0'

class SoftwareMode(BoolSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.HIDDEN
    DEFAULT = False

class MickeyModeEasterEgg(BoolSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.HIDDEN
    DEFAULT = False

class SmootherDelay(FloatSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.HIDDEN
    DEFAULT = 0.2
    MIN = 0.0
    MAX = 1.0

class PositionSendRate(FloatSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.HIDDEN
    DEFAULT = 0.04
    MIN = 0.0
    MAX = 1.0

class DistancedDialog(BoolSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.HIDDEN
    DEFAULT = False

class SelectedAccount(StringSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.HIDDEN
    DEFAULT = ''

class ThreadedNetwork(BoolSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.HIDDEN
    DEFAULT = True

class LastDirectConnectAddress(StringSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.HIDDEN
    DEFAULT = ''

# == SAVED ==
class FavoriteProps(ListSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.SAVED
    TYPE = str
    DEFAULT = []

class SavedPropTextures(ListSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.SAVED
    TYPE = str
    DEFAULT = []

class SavedSwatches(ListSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.SAVED
    TYPE = list
    DEFAULT = []

class FavoriteMagicWords(ListSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.SAVED
    TYPE = str
    DEFAULT = []

# == RETRO ==
class NewStreetBattleMusic(BoolSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.RETRO
    DEFAULT = True

class EstateMusic(BoolSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.RETRO
    DEFAULT = True
    CHANGE_WARNING = SettingsWarning.SWEstate

class EstatePopsicleTreasures(BoolSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.RETRO
    DEFAULT = True
    CHANGE_WARNING = SettingsWarning.SWEstate

class UpdatedMap(BoolSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.GAME
    DEFAULT = True
    CHANGE_WARNING = SettingsWarning.SWRestart

class NewSpeedchatPhrases(BoolSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.RETRO
    DEFAULT = True
    CHANGE_WARNING = SettingsWarning.SWRestart

class NewRecordColor(BoolSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.RETRO
    DEFAULT = True

class CogBattlePanels(BoolSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.RETRO
    DEFAULT = True

class PhotoAlbumPage(BoolSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.RETRO
    DEFAULT = True
    CHANGE_WARNING = SettingsWarning.SWRestart

class CEOTableSquish(BoolSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.RETRO
    DEFAULT = True

class BetaPlaygroundInterface(BoolSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.RETRO
    DEFAULT = True

class BetaPlaygroundMovement(BoolSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.RETRO
    DEFAULT = True

class ClassicPickAToon(BoolSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.RETRO
    DEFAULT = False
    CHANGE_WARNING = SettingsWarning.SWRestart

class ClassicLoadingScreen(BoolSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.RETRO
    DEFAULT = False
    CHANGE_WARNING = SettingsWarning.SWRestart

class ClassicMakeAToon(BoolSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.RETRO
    DEFAULT = False

class ClassicNametags(BoolSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.RETRO
    DEFAULT = False
    CHANGE_WARNING = SettingsWarning.SWRestart

class ClassicChatBubbles(BoolSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.RETRO
    DEFAULT = False
    CHANGE_WARNING = SettingsWarning.SWRestart

class ClassicSFX(BoolSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.RETRO
    DEFAULT = False
    CHANGE_WARNING = SettingsWarning.SWRestart

class ClassicDogs(BoolSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.RETRO
    DEFAULT = False
    CHANGE_WARNING = SettingsWarning.SWReload

class ShowAccessoriesInPickAToon(BoolSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.RETRO
    DEFAULT = True

class PerPlaygroundTrolleyGagShops(BoolSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.RETRO
    DEFAULT = True

class ClassicTrolleyGamePortraits(BoolSetting):
    SETTINGS_FILE = ClientSettingsManager
    CATEGORY = SettingsCategory.RETRO
    DEFAULT = False