import signal
import uinput
import time
from gpiozero import Button

PIN_UP = 16
PIN_DOWN = 6
PIN_LEFT = 26
PIN_RIGHT = 0
PIN_SPACE = 2

btn_up = Button(PIN_UP)
btn_down = Button(PIN_DOWN)
btn_left =Button(PIN_LEFT)
btn_right = Button(PIN_RIGHT)
btn_space = Button(PIN_SPACE)


device = uinput.Device([
	uinput.KEY_UP,
	uinput.KEY_DOWN,
	uinput.KEY_LEFT,
    uinput.KEY_RIGHT,
	uinput.KEY_SPACE,
])

def handle_press(key):
	device.emit(key, 1)

def handle_release(key):
	device.emit(key, 0)

btn_up.when_pressed = lambda: handle_press(uinput.KEY_UP)
btn_down.when_pressed = lambda: handle_press(uinput.KEY_DOWN)
btn_left.when_pressed = lambda: handle_press(uinput.KEY_LEFT)
btn_space.when_pressed = lambda: handle_press(uinput.KEY_SPACE)
btn_right.when_pressed = lambda: handle_press(uinput.KEY_RIGHT)

btn_up.when_released = lambda: handle_release(uinput.KEY_UP)
btn_down.when_released = lambda: handle_release(uinput.KEY_DOWN)
btn_left.when_released = lambda: handle_release(uinput.KEY_LEFT)
btn_right.when_released = lambda: handle_release(uinput.KEY_RIGHT)
btn_space.when_released = lambda: handle_release(uinput.KEY_SPACE)

try:
	signal.pause()
except KeyboardInterrupt:
	pass
