from typing import Dict

from direct.controls import ControlManager
from direct.controls.InputState import InputStateToken
from direct.showbase.InputStateGlobal import inputState

from toontown.toonbase import HotkeySettings
from toontown.toonbase.ControlManager import ControlManager as HotkeyControlManager


class OTPControlManager(ControlManager.ControlManager):

    def __init__(self, enable = True):
        # This class owns Panda's control registry (add/use/get/remove + the walkers' collisions and
        # speeds). The global hotkey binds and the "changing bindings" state the keybind settings
        # dialog drives live in toontown.toonbase.ControlManager, so hold one and forward to it.
        self.hotkeys = HotkeyControlManager()
        self.controlManager = self  # base.controlManager.getControlName() is used by the dialog
        assert self.notify.debugCall(id(self))
        self.inputStateTokens: Dict[str, InputStateToken] = {}
        self.controls = {}
        self.currentControls = None
        self.currentControlsName = None
        self.isEnabled = False
        if enable:
            self.enable()
        self.forceAvJumpToken = None

    def enable(self):
        assert self.notify.debugCall(id(self))

        if self.isEnabled:
            assert self.notify.debug('already isEnabled')
            return

        self.isEnabled = True

        self.inputStateTokens['forward'] = inputState.watch(
            "forward",
            HotkeySettings.MoveForward.getPressed(),
            HotkeySettings.MoveForward.getReleased(),
            inputSource = 'OTPControls')
        self.inputStateTokens['reverse'] = inputState.watch(
            "reverse",
            HotkeySettings.MoveBackward.getPressed(),
            HotkeySettings.MoveBackward.getReleased(),
            inputSource = 'OTPControls')

        self.inputStateTokens['turnLeft'] = inputState.watch(
            "turnLeft",
            HotkeySettings.MoveLeft.getPressed(),
            HotkeySettings.MoveLeft.getReleased(),
            inputSource = 'OTPControls')
        self.inputStateTokens['turnRight'] = inputState.watch(
            "turnRight",
            HotkeySettings.MoveRight.getPressed(),
            HotkeySettings.MoveRight.getReleased(),
            inputSource = 'OTPControls')

        self.inputStateTokens['jump'] = inputState.watch(
            "jump",
            HotkeySettings.Jump.getPressed(),
            HotkeySettings.Jump.getReleased(),
            inputSource = 'OTPControls')

        self.inputStateTokens['descend'] = inputState.watch(
            'descend',
            HotkeySettings.FlyDescend.getPressed(),
            HotkeySettings.FlyDescend.getReleased(),
            inputSource = 'OTPControls'
        )

        if self.currentControls:
            self.currentControls.enableAvatarControls()

    # -- hotkey binds / keybind settings dialog (toontown.toonbase.ControlManager) --
    def setChanging(self, state):
        self.hotkeys.setChanging(state)

    def getChanging(self):
        return self.hotkeys.getChanging()

    def getControlName(self, name, label = False):
        return self.hotkeys.getControlName(name, label)

    def getKeyName(self, category, hotkey):
        return self.hotkeys.getKeyName(category, hotkey)

    def parseHotkey(self, category, hotkey):
        return self.hotkeys.parseHotkey(category, hotkey)

    def addDisabledHotkey(self, category, hotkey):
        self.hotkeys.addDisabledHotkey(category, hotkey)

    def removeDisabledHotkey(self, category, hotkey):
        self.hotkeys.removeDisabledHotkey(category, hotkey)

    def getChatDisabled(self):
        return self.hotkeys.getChatDisabled()

    @property
    def activeHotkeys(self):
        return self.hotkeys.activeHotkeys

    @property
    def disabledHotkeys(self):
        return self.hotkeys.disabledHotkeys

    @property
    def disableAlphaNumericHotkeys(self):
        return self.hotkeys.disableAlphaNumericHotkeys

    @disableAlphaNumericHotkeys.setter
    def disableAlphaNumericHotkeys(self, value):
        self.hotkeys.disableAlphaNumericHotkeys = value

    def reloadHotkeys(self, realtime = False):
        # rebind the global hotkeys, then re-watch the movement keys so new binds take effect at once
        self.hotkeys.reloadHotkeys(realtime)
        if not self.isEnabled:
            return
        # disable()/enable() swaps the input tokens without toggling the avatar controls off and on
        self.disable()
        self.enable()

    def setStrafing(self, wantStrafe):
        """
        Toggles strafing
        Changes whether the left and right keys should rotate or strafe
        :type wantStrafe bool
        """
        if not self.isEnabled:
            return
        # Store the currently pressed state to seamlessly transition
        turnLeftSet = inputState.isSet("turnLeft", inputSource = 'OTPControls')
        turnRightSet = inputState.isSet("turnRight", inputSource = 'OTPControls')
        slideLeftSet = inputState.isSet("slideLeft", inputSource = 'OTPControls')
        slideRightSet = inputState.isSet("slideRight", inputSource = 'OTPControls')

        # Release the current tokens
        if 'turnLeft' in self.inputStateTokens:
            self.inputStateTokens['turnLeft'].release()
            del self.inputStateTokens['turnLeft']

        if 'turnRight' in self.inputStateTokens:
            self.inputStateTokens['turnRight'].release()
            del self.inputStateTokens['turnRight']

        if 'slideLeft' in self.inputStateTokens:
            self.inputStateTokens['slideLeft'].release()
            del self.inputStateTokens['slideLeft']

        if 'slideRight' in self.inputStateTokens:
            self.inputStateTokens['slideRight'].release()
            del self.inputStateTokens['slideRight']

        if wantStrafe:
            self.inputStateTokens['slideLeft'] = inputState.watch(
                "slideLeft",
                HotkeySettings.MoveLeft.getPressed(),
                HotkeySettings.MoveLeft.getReleased(),
                inputSource = 'OTPControls')
            self.inputStateTokens['slideRight'] = inputState.watch(
                "slideRight",
                HotkeySettings.MoveRight.getPressed(),
                HotkeySettings.MoveRight.getReleased(),
                inputSource = 'OTPControls')

            # If we were turning when we switched to strafing, we can seamlessly transition that to
            # strafing if we're still holding it down
            inputState.set("slideLeft", turnLeftSet, inputSource = 'OTPControls')
            inputState.set("slideRight", turnRightSet, inputSource = 'OTPControls')

            # Stop the toon from turning
            inputState.set("turnLeft", False, inputSource = 'OTPControls')
            inputState.set("turnRight", False, inputSource = 'OTPControls')

        else:
            self.inputStateTokens['turnLeft'] = inputState.watch(
                "turnLeft",
                HotkeySettings.MoveLeft.getPressed(),
                HotkeySettings.MoveLeft.getReleased(),
                inputSource = 'OTPControls')
            self.inputStateTokens['turnRight'] = inputState.watch(
                "turnRight",
                HotkeySettings.MoveRight.getPressed(),
                HotkeySettings.MoveRight.getReleased(),
                inputSource = 'OTPControls')
            # If we were strafing when we switched to turning, we can seamlessly transition that to
            # turning if we're still holding it down
            inputState.set("turnLeft", slideLeftSet, inputSource = 'OTPControls')
            inputState.set("turnRight", slideRightSet, inputSource = 'OTPControls')

            # Stop the toon from strafing
            inputState.set("slideLeft", False, inputSource = 'OTPControls')
            inputState.set("slideRight", False, inputSource = 'OTPControls')

    def addToken(self, tokenName, token):
        self.inputStateTokens[tokenName] = token

    def releaseToken(self, tokenName):
        if tokenName in self.inputStateTokens.keys():
            self.inputStateTokens[tokenName].release()
            del self.inputStateTokens[tokenName]

    def disable(self):
        assert self.notify.debugCall(id(self))
        self.isEnabled = False

        for tokenName in self.inputStateTokens.keys():
            inputState.set(tokenName, False, inputSource = 'OTPControls')

        for token in list(self.inputStateTokens.values()):
            token.release()
        self.inputStateTokens: Dict[str, InputStateToken] = {}

        if self.currentControls:
            self.currentControls.disableAvatarControls()

    def delete(self):
        assert self.notify.debugCall(id(self))
        self.disable()
        for controls in list(self.controls.keys()):
            self.remove(controls)
        del self.controls
        del self.currentControls
        del self.inputStateTokens
        self.hotkeys.ignoreAll()
