# Hardware

## The board

The supported hardware is the **LILYGO T-TWR Plus V2.0**, an ESP32-S3 module paired
with an SA868-family RF transceiver, a GNSS receiver, an SSD1306 OLED display, a
rotary encoder, and an AXP2101 power management IC with 18650 cell charging. Everything
the firmware needs is already on the board; no modification is required.

## Identify your radio variant

The SA868/SR-series RF module comes in several band variants, and the firmware needs to
know which one is fitted so it can enforce the right frequency range on the `/radio`
page:

| `rf_type` | Module | Frequency range |
| --- | --- | --- |
| SA868 VHF | G-NiceRF SA818/SA868 VHF | 134-174 MHz |
| SA868 UHF | G-NiceRF SA818/SA868 UHF | 400-470 MHz |
| SA868 350 | G-NiceRF SA818/SA868 350 | 320-400 MHz |
| SR-1WV | SUNRISE SR110V / FRS-1WV VHF | 136-174 MHz |
| SR-1WU | SUNRISE SR110U / FRS-1WU UHF | 400-470 MHz |
| SR-1W350 | SUNRISE SR350P | 350-390 MHz |
| SR-2WVS | SUNRISE SR120V VHF | 136-174 MHz |
| SR-2WUS | SUNRISE SR120U UHF | 400-470 MHz |

The factory-default build assumes an **SA868 VHF** module at 144.390 MHz. If your board
was sold for a different region or band, check the module's markings or the vendor
listing before you flash. Setting the wrong `rf_type` on `/radio` will let you enter
frequencies outside what your actual module can tune.

## Front panel

| Control | Function |
| --- | --- |
| Rotary encoder (push + turn) | Navigate the on-device menu and edit values without the web UI |
| OLED display | Shows status, last-heard packets, and the configuration menu |
| USB-C | Firmware flashing, serial console, and charging |
| Power button | Long-press to power on/off (via the AXP2101 PMIC) |

The rotary encoder lets you configure basic settings (WiFi, callsign, RF frequency)
without ever opening the web UI, which is useful for field setup when you have no phone
or laptop handy. The full configuration surface, however, is only reachable through the
web UI covered in [First configuration](first-config.md).

## Power

The AXP2101 manages the 18650 cell and USB power simultaneously. You can run the
station on USB alone, on battery alone, or both with USB charging the cell. Sleep and
standby behavior are configurable on the `/system` page.

## Next

[Flash the firmware](flashing.md).
