# CADPad
# Preston Nguyen

import board

from kmk.kmk_keyboard import KMKKeyboard
from kmk.scanners import DiodeOrientation
from kmk.keys import KC
from kmk.modules.encoder import EncoderHandler
from kmk.modules.layers import Layers

TEST_MODE = False  # true to test the switches

keyboard = KMKKeyboard()
keyboard.modules.append(Layers())

# 3x4 matrix
keyboard.row_pins = (board.D0, board.D1, board.D2)
keyboard.col_pins = (board.D3, board.D6, board.D7, board.D8)
keyboard.diode_orientation = DiodeOrientation.COL2ROW

# encoder button is in the matrix
class CADPadEncoder(EncoderHandler):
    def before_matrix_scan(self, keyboard):
        result = super().before_matrix_scan(keyboard)
        update_oled(keyboard.active_layers[0])
        return result


encoder = CADPadEncoder()
keyboard.modules.append(encoder)
encoder.pins = ((board.D10, board.D9, None, False, 4),)

if TEST_MODE:
    keyboard.keymap = [
        [
            KC.A, KC.B, KC.C, KC.D,
            KC.E, KC.F, KC.G, KC.H,
            KC.I, KC.J, KC.K, KC.ENTER,
        ],
    ]

    encoder.map = [
        ((KC.L, KC.R, KC.NO),),
    ]
else:
    # set these shortcuts in solidworks
    keyboard.keymap = [
        [
            KC.LCTL(KC.LSFT(KC.K)), # sw1: sketch
            KC.LCTL(KC.LSFT(KC.L)), # sw2: line
            KC.LCTL(KC.LSFT(KC.C)), # sw3: circle
            KC.LCTL(KC.LSFT(KC.R)), # sw4: corner rectangle

            KC.LCTL(KC.LSFT(KC.E)), # sw5: extruded boss/base
            KC.LCTL(KC.LSFT(KC.X)), # sw6: extruded cut
            KC.LCTL(KC.LSFT(KC.F)), # sw7: fillet
            KC.LCTL(KC.LSFT(KC.D)), # sw8: smart dimension

            KC.LCTL(KC.LSFT(KC.T)), # sw9: trim entities
            KC.ESC,                 # sw10: cancel
            KC.ENTER,               # sw11: enter (2u)
            KC.TO(1),               # press for numbers
        ],
        [  # number mode
            KC.N1, KC.N2, KC.N3, KC.N4,
            KC.N5, KC.N6, KC.N7, KC.N8,
            KC.N9, KC.N0, KC.ENTER, KC.TO(0),
        ],
    ]

    # undo and redo on both layers
    encoder.map = [
        ((KC.LCTL(KC.Z), KC.LCTL(KC.Y), KC.NO),),
        ((KC.LCTL(KC.Z), KC.LCTL(KC.Y), KC.NO),),
    ]


def init_oled():
    # keep the keys working if the oled isn't connected
    try:
        import busio
        import adafruit_ssd1306

        i2c = busio.I2C(board.D5, board.D4)
        try:
            display = adafruit_ssd1306.SSD1306_I2C(
                128, 32, i2c, addr=0x3C
            )
        except OSError:
            display = adafruit_ssd1306.SSD1306_I2C(
                128, 32, i2c, addr=0x3D
            )

        display.fill(0)
        display.text("CADPad", 46, 5, 1)
        if TEST_MODE:
            display.text("INPUT TEST", 34, 19, 1)
        else:
            display.text("SOLIDWORKS MODE", 19, 19, 1)
        display.show()
        return display

    except Exception as error:
        print("OLED unavailable:", error)
        return None


oled = init_oled()
last_layer = 0


def update_oled(layer):
    global last_layer, oled
    if oled is None or TEST_MODE or layer == last_layer:
        return

    try:
        oled.fill(0)
        oled.text("CADPad", 46, 5, 1)
        if layer == 1:
            oled.text("NUMBER MODE", 31, 19, 1)
        else:
            oled.text("SOLIDWORKS MODE", 19, 19, 1)
        oled.show()
        last_layer = layer
    except Exception as error:
        print("OLED unavailable:", error)
        oled = None

if __name__ == "__main__":
    keyboard.go()
