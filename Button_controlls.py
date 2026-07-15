import signal
import uinput
import time
from gpiozero import Button

PIN_UP = 16
PIN_DOWN = 6
PIN_LEFT = 26
PIN_RIGHT = 25
PIN_SPACE = 5
PIN_ESCAPE = 24 
PIN_RMB = 17 
PIN_ALT = 22 
PIN_SHIFT = 27 
PIN_SCROLL_PIN_UP = 23 
PIN_SCROLL_PIN_DOWN = 4 #GPLC - sudo raspi-config (->Interface Options-> 1-Wire)!!!Musí být vypnuté!!!

btn_up = Button(PIN_UP)
btn_down = Button(PIN_DOWN)
btn_left =Button(PIN_LEFT)
btn_right = Button(PIN_RIGHT)
btn_space = Button(PIN_SPACE)
btn_escape = Button(PIN_ESCAPE)
btn_rmb = Button(PIN_RMB)
btn_alt = Button(PIN_ALT)
btn_shift = Button(PIN_SHIFT)
btn_scroll_up = Button(PIN_SCROLL_PIN_UP)
btn_scroll_down = Button(PIN_SCROLL_PIN_DOWN)


device = uinput.Device([
	uinput.KEY_UP,
	uinput.KEY_DOWN,
	uinput.KEY_LEFT,
    uinput.KEY_RIGHT,
	uinput.KEY_SPACE,
	uinput.KEY_ESCAPE,
	uinput.KEY_RIGHT_MOUSE_BUTTON,
	uinput.KEY_ALT,
	uinput.KEY_SHIFT,
	uinput.KEY_SCROLL_UP,
	uinput.KEY_SCROLL_DOWN,
	# Přidané číselné klávesy pro zbraně (1 až 7)
    uinput.KEY_1,
    uinput.KEY_2,
    uinput.KEY_3,
    uinput.KEY_4,
    uinput.KEY_5,
    uinput.KEY_6,
    uinput.KEY_7,
])

# Seznam kláves zbraní v pořadí, v jakém se mají střídat
WEAPONS = [
    uinput.KEY_1,  # Pěst / Motorovka
    uinput.KEY_2,  # Pistole
    uinput.KEY_3,  # Brokovnice
    uinput.KEY_4,  # Kulomet
    uinput.KEY_5,  # Raketomet
    uinput.KEY_6,  # Plazma
    uinput.KEY_7   # BFG
]

# Začínáme na pistoli (index 1 v našem poli)
current_weapon_index = 1

def handle_press(key):
	device.emit(key, 1)

def handle_release(key):
	device.emit(key, 0)

def scroll_weapon_up():
    global current_weapon_index
    # Posuneme index dopředu, pokud jsme na konci, skočíme na 0
    current_weapon_index = (current_weapon_index + 1) % len(WEAPONS)
    
    # Simulujeme rychlé stisknutí a uvolnění číselné klávesy
    target_key = WEAPONS[current_weapon_index]
    device.emit(target_key, 1) # Stisk
    time.sleep(0.05)           # Krátká pauza, aby to hra zaregistrovala
    device.emit(target_key, 0) # Uvolnění

def scroll_weapon_down():
    global current_weapon_index
    # Posuneme index dozadu, pokud jsme pod nulou, skočíme na konec
    current_weapon_index = (current_weapon_index - 1) % len(WEAPONS)
    
    target_key = WEAPONS[current_weapon_index]
    device.emit(target_key, 1)
    time.sleep(0.05)
    device.emit(target_key, 0)

btn_up.when_pressed = lambda: handle_press(uinput.KEY_UP)
btn_down.when_pressed = lambda: handle_press(uinput.KEY_DOWN)
btn_left.when_pressed = lambda: handle_press(uinput.KEY_LEFT)
btn_right.when_pressed = lambda: handle_press(uinput.KEY_RIGHT)

btn_space.when_pressed = lambda: handle_press(uinput.KEY_SPACE)
btn_escape.when_pressed = lambda: handle_press(uinput.KEY_ESCAPE)
btn_rmb.when_pressed = lambda: handle_press(uinput.KEY_RIGHT_MOUSE_BUTTON)
btn_alt.when_pressed = lambda: handle_press(uinput.KEY_ALT)
btn_shift.when_pressed = lambda: handle_press(uinput.KEY_SHIFT)


# separator

btn_up.when_released = lambda: handle_release(uinput.KEY_UP)
btn_down.when_released = lambda: handle_release(uinput.KEY_DOWN)
btn_left.when_released = lambda: handle_release(uinput.KEY_LEFT)
btn_right.when_released = lambda: handle_release(uinput.KEY_RIGHT)

btn_space.when_released = lambda: handle_release(uinput.KEY_SPACE)
btn_escape.when_released = lambda: handle_release(uinput.KEY_ESCAPE)
btn_rmb.when_released = lambda: handle_release(uinput.KEY_RIGHT_MOUSE_BUTTON)
btn_alt.when_released = lambda: handle_release(uinput.KEY_ALT)
btn_shift.when_released = lambda: handle_release(uinput.KEY_SHIFT)
btn_scroll_up.when_released = lambda: handle_release(uinput.KEY_SCROLL_UP)
btn_scroll_down.when_released = lambda: handle_release(uinput.KEY_SCROLL_DOWN)

btn_scroll_up.when_pressed = scroll_weapon_up
btn_scroll_down.when_pressed = scroll_weapon_down





try:
	signal.pause()
except KeyboardInterrupt:
	pass
