import signal
import uinput
import time
from gpiozero import Button

# Definice GPIO pinů (podle vašeho zapojení)
PIN_UP = 16
PIN_DOWN = 6
PIN_LEFT = 26
PIN_RIGHT = 25
PIN_SPACE = 27 #22  #5 prohozeno s altem
PIN_ESC = 24
PIN_ENTER = 12 
PIN_LEFTCTRL = 17 
PIN_LEFTALT = 5  #22 prohozeno s mezerníkem 
PIN_LEFTSHIFT = 22 #27 
PIN_SCROLL_PIN_UP = 23 
PIN_SCROLL_PIN_DOWN = 18
#Dodělat ALT!!!

PIN_TAB = 13   # Změň na požadovaný volný pin (např. 13)
PIN_Y = 19     # Změň na požadovaný volný pin (např. 19)

# Inicializace GPIO tlačítek pomocí gpiozero
btn_up = Button(PIN_UP)
btn_down = Button(PIN_DOWN)
btn_left = Button(PIN_LEFT)
btn_right = Button(PIN_RIGHT)
btn_space = Button(PIN_SPACE)
btn_escape = Button(PIN_ESC)
btn_enter = Button(PIN_ENTER)
btn_rmb = Button(PIN_LEFTCTRL)
btn_alt = Button(PIN_LEFTALT)
btn_shift = Button(PIN_LEFTSHIFT)
btn_scroll_up = Button(PIN_SCROLL_PIN_UP)
btn_scroll_down = Button(PIN_SCROLL_PIN_DOWN)
btn_tab = Button(PIN_TAB)
btn_y = Button(PIN_Y)

# Pomocná proměnná pro toggle Shiftu (False = vypnuto, True = zapnuto)
shift_active = False

# Definice virtuální klávesnice pro uinput
# Odstraněny nefunkční KEY_SCROLL_* a nahrazeno KEY_LEFTCTRL pro střelbu
device = uinput.Device([
    uinput.KEY_UP,
    uinput.KEY_DOWN,
    uinput.KEY_LEFT,
    uinput.KEY_RIGHT,
    uinput.KEY_SPACE,
    uinput.KEY_ESC,
    uinput.KEY_ENTER,
    uinput.KEY_LEFTCTRL,  # Použito jako hlavní akční tlačítko / střelba v Doomovi
    uinput.KEY_LEFTALT,
    uinput.KEY_LEFTSHIFT,
    uinput.KEY_1,
    uinput.KEY_2,
    uinput.KEY_3,
    uinput.KEY_4,
    uinput.KEY_5,
    uinput.KEY_6,
    uinput.KEY_7,
    uinput.KEY_TAB,
    uinput.KEY_Y
])

# Seznam kláves zbraní pro sekvenční přepínání pomocí dvou tlačítek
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

# NOVÉ: Funkce pro toggle Shiftu
def toggle_shift():
    global shift_active
    if shift_active:
        device.emit(uinput.KEY_LEFTSHIFT, 0)  # Uvolnit Shift
        shift_active = False
        print("Běh: VYPNUTO")
    else:
        device.emit(uinput.KEY_LEFTSHIFT, 1)  # Stisknout a držet Shift
        shift_active = True
        print("Běh: ZAPNUTO")

# Logika pro rolování zbraní nahoru
def scroll_weapon_up():
    global current_weapon_index
    current_weapon_index = (current_weapon_index + 1) % len(WEAPONS)
    
    target_key = WEAPONS[current_weapon_index]
    device.emit(target_key, 1) # Stisk virtuálního čísla zbraně
    time.sleep(0.05)           # Krátká pauza pro registraci hrou
    device.emit(target_key, 0) # Uvolnění

# Logika pro rolování zbraní dolů
def scroll_weapon_down():
    global current_weapon_index
    current_weapon_index = (current_weapon_index - 1) % len(WEAPONS)
    
    target_key = WEAPONS[current_weapon_index]
    device.emit(target_key, 1) # Stisk virtuálního čísla zbraně
    time.sleep(0.05)           # Krátká pauza pro registraci hrou
    device.emit(target_key, 0) # Uvolnění

# Prirazeni akci při STISKNUTÍ tlačítek
btn_up.when_pressed = lambda: handle_press(uinput.KEY_UP)
btn_down.when_pressed = lambda: handle_press(uinput.KEY_DOWN)
btn_left.when_pressed = lambda: handle_press(uinput.KEY_LEFT)
btn_right.when_pressed = lambda: handle_press(uinput.KEY_RIGHT)
btn_space.when_pressed = lambda: handle_press(uinput.KEY_SPACE)
btn_escape.when_pressed = lambda: handle_press(uinput.KEY_ESC)
btn_enter.when_pressed = lambda: handle_press(uinput.KEY_ENTER)
btn_rmb.when_pressed = lambda: handle_press(uinput.KEY_LEFTCTRL)  # Mapováno na Ctrl (střelba)
btn_alt.when_pressed = lambda: handle_press(uinput.KEY_LEFTALT)
btn_shift.when_pressed = lambda: handle_press(uinput.KEY_LEFTSHIFT)
btn_tab.when_pressed = lambda: handle_press(uinput.KEY_TAB)
btn_y.when_pressed = lambda: handle_press(uinput.KEY_Y)

# Aktivace rolování zbraní při stisku pinů 23 a 4
btn_scroll_up.when_pressed = scroll_weapon_up
btn_scroll_down.when_pressed = scroll_weapon_down

# Prirazeni akci při UVOLNĚNÍ tlačítek
btn_up.when_released = lambda: handle_release(uinput.KEY_UP)
btn_down.when_released = lambda: handle_release(uinput.KEY_DOWN)
btn_left.when_released = lambda: handle_release(uinput.KEY_LEFT)
btn_right.when_released = lambda: handle_release(uinput.KEY_RIGHT)
btn_space.when_released = lambda: handle_release(uinput.KEY_SPACE)
btn_escape.when_released = lambda: handle_release(uinput.KEY_ESC)
btn_enter.when_released = lambda: handle_release(uinput.KEY_ENTER)
btn_rmb.when_released = lambda: handle_release(uinput.KEY_LEFTCTRL)
btn_alt.when_released = lambda: handle_release(uinput.KEY_LEFTALT)
btn_shift.when_released = lambda: handle_release(uinput.KEY_LEFTSHIFT)
btn_tab.when_released = lambda: handle_release(uinput.KEY_TAB)
btn_y.when_released = lambda: handle_release(uinput.KEY_Y)

# (Uvolnění scroll tlačítek zde není potřeba, řeší ho funkce scroll_weapon_* samy o sobě)

# Nekonečná smyčka čekající na signály z GPIO
try:
    signal.pause()
except KeyboardInterrupt:
    pass

"""
Přidány tlačítka TAB a Y pro mapu a odsouhlasení vypnutí doomu
Updatovaná logika shift (možnost togle)
"""