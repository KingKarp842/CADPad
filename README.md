
# CADPad

CADPad is a custom 11-key macropad designed to improve my CAD workflow in SolidWorks. I wanted something I could use alongside my SpaceMouse to quickly access common modeling commands without constantly reaching over to my keyboard.

## Features

- 11 mechanical keys, including a 2u key
- Rotary encoder for undo and redo
- SolidWorks and number modes
- OLED displaying the current mode
- Custom PCB with Rotom artwork
- Custom 3D-printed enclosure

## CAD Design

The case was designed in SolidWorks and consists of a top plate and bottom housing. The MX switches clip into the top plate, which also supports the PCB.

I made the top plate transparent in the assembly below to show how the internal components fit together.

<img width="670" height="648" alt="CADPad Assembly" src="https://github.com/user-attachments/assets/18d6efff-b9d2-453d-a21c-335147f59677" />

## PCB Design

I designed the PCB in KiCad using a 3x4 switch matrix. Unlike my previous macropad, which was direct-wired, using a matrix allowed me to fit more inputs while keeping enough GPIO pins available for the OLED and rotary encoder.

I also added Rotom artwork to the PCB using exposed copper and silkscreen!

### Schematic

<img width="672" height="402" alt="CADPad Schematic" src="https://github.com/user-attachments/assets/295227ae-6339-402d-bf4a-5ed4da79d2d9" />

### PCB

<img width="719" height="709" alt="CADPad PCB" src="https://github.com/user-attachments/assets/8ebf5057-deff-4ebe-88ad-747cb9f4d69e" />

## Firmware

CADPad runs KMK firmware on a Seeed XIAO RP2040 using CircuitPython.

Pressing the rotary encoder switches between two modes:

### SolidWorks Mode

| Sketch | Line | Circle | Rectangle |
|---|---|---|---|
| Extrude | Cut | Fillet | Dimension |
| Trim | Escape | Enter | |

### Number Mode

| 1 | 2 | 3 | 4 |
|---|---|---|---|
| 5 | 6 | 7 | 8 |
| 9 | 0 | Enter | |

Turning the encoder counterclockwise undoes an action, and turning it clockwise redoes an action. The OLED displays the current mode.

Custom keyboard shortcuts need to be assigned in SolidWorks. The firmware will be tested once the PCB is assembled.


## BOM

| Part | Quantity |
|---|---:|
| Seeed XIAO RP2040 | 1 |
| MX-style mechanical switches | 11 |
| 1N4148 through-hole diodes | 12 |
| EC11E rotary encoder with push button | 1 |
| 0.91" SSD1306 OLED display | 1 |
| 1u DSA keycaps | 10 |
| 3D-printed 2u keycap | 1 |
| M3 heat-set inserts | 4 |
| M3 × 8mm screws | 4 |
| Custom PCB | 1 |
| 3D-printed bottom case | 1 |
| 3D-printed top plate | 1 |


