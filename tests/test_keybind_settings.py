"""Headless regression test for the keybind settings dialog (Control Settings > Change Keybinds).

Opening the dialog used to crash with:
    AttributeError: 'ToonBase' object has no attribute 'settings'
because the dialog still read/wrote keybinds through the removed base.settings system instead of
toontown.toonbase.HotkeySettings.
Run from the repo root:  python3 tests/test_keybind_settings.py
"""
import os
import sys
import warnings

warnings.filterwarnings('ignore')
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
sys.path.insert(0, ROOT)

from panda3d.core import loadPrcFile, loadPrcFileData, VirtualFileSystem, Filename, ConfigVariableList

loadPrcFile(os.path.join(ROOT, 'config/general.prc'))
loadPrcFile(os.path.join(ROOT, 'config/dev.prc'))
vfs = VirtualFileSystem.getGlobalPtr()
for mount in ConfigVariableList('vfs-mount'):
    mountFile, mountPoint = (mount.split(' ', 2) + [None, None])[:2]
    vfs.mount(Filename(os.path.join(ROOT, mountFile)), Filename(mountPoint), 0)
loadPrcFileData('', 'window-type none')
loadPrcFileData('', 'audio-library-name null')

# ToontownStart installs this before anything else imports game code
import builtins


class game:
    name = 'toontown'
    process = 'client'


builtins.game = game()

from direct.showbase.ShowBase import ShowBase

base = ShowBase()
# values ToonBase would normally set before the game modules import
for name, value in (('wantKarts', 1), ('wantPets', 1), ('wantBingo', 1), ('friendMode', 0),
                    ('wantNewSpecies', 0), ('inactivityTimeout', 0)):
    setattr(base, name, value)
base.transitions.fadeScreen = lambda *args, **kwargs: None
base.transitions.noTransitions = lambda *args, **kwargs: None

from otp.avatar import OTPControlManager
from otp.otpbase import OTPGlobals
from toontown.shtiker import ControlSettingsDialog
from toontown.toonbase import HotkeySettings

base.localAvatar = None
base.controlManager = OTPControlManager.OTPControlManager(True)

# the control manager has to provide what the dialog calls
for method in ('setChanging', 'getChanging', 'getControlName', 'reloadHotkeys'):
    assert hasattr(base.controlManager, method), method

dialog = ControlSettingsDialog.ControlSettingsDialog()
dialog.load()
dialog.inBook = True
dialog.enter()  # crashed with AttributeError: 'ToonBase' object has no attribute 'settings'
assert len(dialog.categoryButtons) == len(OTPGlobals.Hotkeys)
assert dialog.keyButtons, 'no key rows were built'

for index in range(len(dialog.categoryButtons)):
    dialog._ControlSettingsDialog__changeCategory(index)

moveSetting = HotkeySettings.MoveForward
original = moveSetting.get()

# every bindable row is backed by the HotkeySettings class that actually drives it
categoryIndex = OTPGlobals.Hotkeys.index('movement')
for hotkey in OTPGlobals.AllHotkeys[categoryIndex]:
    keySetting = HotkeySettings.getHotkeySetting(categoryIndex, hotkey)
    assert keySetting is not None, hotkey
    assert keySetting.get() == OTPGlobals.AllHotkeys[categoryIndex][hotkey], keySetting.__name__

# rebinding + apply persists through HotkeySettings / hotkeys.toml and rebinds the controls
dialog._ControlSettingsDialog__changeCategory(categoryIndex)
dialog.controls['movement'][moveSetting] = 'q'
dialog.applyChanges()
assert moveSetting.get() == 'q', moveSetting.get()
assert HotkeySettings.HotkeySettingsManager.data[moveSetting.CATEGORY.value][moveSetting.getSettingString()] == 'q'

# reset restores the shipped defaults
dialog._ControlSettingsDialog__confirmResetNotice(1)
assert moveSetting.get() == moveSetting.DEFAULT, moveSetting.get()
assert moveSetting.get() == original, (moveSetting.get(), original)

dialog.exit()
print('KEYBIND SETTINGS CHECKS PASSED')
