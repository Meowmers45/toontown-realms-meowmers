# GamepadManager
# Created by drew Dec 06 2026
import math
from typing import TYPE_CHECKING, Final

from direct.showbase.DirectObject import DirectObject
from panda3d.core import InputDevice, Vec2

if TYPE_CHECKING:
    from toontown.toonbase.ToonBase import ToonBase

    base: ToonBase

GAMEPAD_DEADZONE: Final[float] = 0.15
class GamepadManager(DirectObject):

    def __init__(self):
        DirectObject.__init__(self)
        self.activeGamepad: InputDevice | None = None

    def detectGamepad(self):
        print(base.devices.getDevices())
        if base.devices.getDevices(InputDevice.DeviceClass.gamepad):
            self.activeGamepad = base.devices.getDevices(InputDevice.DeviceClass.gamepad)[0]
            if self.activeGamepad is not None:
                base.attachInputDevice(self.activeGamepad, "gamepad")

def getGamepadMovementDirection() -> Vec2 | None:
    """
    Gets input direction for LEFT joystick on a controller (Movement) with a deaddzone applied
    :return: Vec2 of left stick direction, None if no gamepad.
    """
    if not (gamepad := base.gamepadMgr.activeGamepad):
        return None

    joyvals = Vec2(
        applyDeadZone(gamepad.findAxis(InputDevice.Axis.left_x).value),
        applyDeadZone(gamepad.findAxis(InputDevice.Axis.left_y).value)
    )
    if __debug__:
        onScreenDebug.add('gp lstick', f'{joyvals=}')
    if joyvals.lengthSquared() == 0.0:
        return None
    if joyvals.length() > 1.0:
        joyvals.normalize()
    return joyvals

def getGamepadCameraDirection() -> Vec2 | None:
    """
    Gets input direction for RIGHT joystick on a controller (Camera) with a deaddzone applied
    :return: Vec2 of right stick direction, None if no gamepad.
    """
    if not (gamepad := base.gamepadMgr.activeGamepad):
        return None

    joyvals = Vec2(
        applyDeadZone(gamepad.findAxis(InputDevice.Axis.right_x).value),
        applyDeadZone(gamepad.findAxis(InputDevice.Axis.right_y).value)
    )
    if __debug__:
        onScreenDebug.add('gp rstick', f'{joyvals=}')
    if joyvals.lengthSquared() == 0.0:
        return None
    if joyvals.length() > 1.0:
        joyvals.normalize()
    return joyvals

def applyDeadZone(value: float) -> float:
    mag = abs(value) -GAMEPAD_DEADZONE
    if mag <= 0:
        return 0
    return math.copysign(mag / (1.0 - GAMEPAD_DEADZONE), value)