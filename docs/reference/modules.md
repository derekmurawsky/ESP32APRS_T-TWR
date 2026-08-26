# Modules (`/mod`)

The peripheral/bus configuration page: GNSS, both UARTs, the RF module's own GPIO
wiring and ADC calibration, both I2C buses, Modbus RS-485, the external TNC serial
port, 1-Wire, and the two GPIO event counters. Each section is its own form. Most
changes here require a hardware reboot to take effect, which the page's confirmation
alert states explicitly.

On a stock T-TWR Plus, the RF module wiring, ADC, and GNSS sections are already
correct for the board and rarely need to change. They matter mainly if you're
adapting this firmware to different hardware, or debugging why a stock board isn't
reading its sensors.

## GNSS

| Field | Type | Range | Default | Notes |
| --- | --- | --- | --- | --- |
| Enable | checkbox | on/off | **on** | |
| PORT | select | `NONE` / `UART0` / `UART1` / `UART2` / `TCP` | index 2 (`UART2`) | Where the GNSS receiver is attached. On the T-TWR Plus this is already correct for the on-board receiver. |
| AT Command | text, up to 30 chars | n/a | blank | Sent to the GNSS module at init, for modules that need a mode-switch command. |
| TCP Host | text, up to 20 chars | n/a | `192.168.0.1` | Only used when PORT is `TCP` (a network-attached GNSS source). |
| TCP Port | number | 1024-65535 | 8080 | |

## RF module (GPIO wiring and ADC)

Advanced/hardware settings: the GPIO pins and analog front-end calibration behind
the transceiver configured on [Radio](radio.md). Correct out of the box for the
T-TWR Plus; you'd only touch these porting the firmware to different hardware.

| Field | Range | Default | Meaning |
| --- | --- | --- | --- |
| RX / TX GPIO | -1 to `GPIO_NUM_MAX` | 48 / 39 | Audio in/out pins between the ESP32-S3 and the RF module. |
| PD GPIO | -1 to `GPIO_NUM_MAX` | 40 | Power-down control pin. |
| PWR GPIO | -1 to `GPIO_NUM_MAX` | 38 | RF module power switch pin. |
| PTT GPIO | -1 to `GPIO_NUM_MAX` | 41 | Push-to-talk pin. |
| SQL GPIO | -1 to `GPIO_NUM_MAX` | -1 (unused; squelch read via the module's UART/AT interface instead) | Hardware squelch-detect pin, if wired. |
| SQL / PD / PWR / PTT Active level | radio, LOW/HIGH | PD active-high, PWR/PTT active-low, SQL active-low | Polarity of each control line, depending on the specific RF module's hardware design. |
| Baudrate | select | one of 13 standard rates | 9600 | AT-command UART speed to the RF module (for SA868-family modules that use serial AT commands). |
| ADC Attenuation | number | n/a | 4 (11 dB) | Input attenuation for the ESP32-S3's ADC reading the RF module's demodulated audio. |
| ADC DC Offset | number | n/a | 600 | DC bias calibration for the audio ADC input. |

## I2C bus 0 / I2C bus 1

Two independent I2C buses, each:

| Field | Type | Default | Notes |
| --- | --- | --- | --- |
| Enable | checkbox | off | |
| SDA GPIO | number | -1 (unset) | |
| SCK GPIO | number | -1 (unset) | |
| Frequency | number, Hz | 400000 (bus 0) / 100000 (bus 1) | Bus 1 defaults slower, which helps for I2C sensors that don't reliably support 400 kHz fast mode. |

Sensors on `/sensor` reference these as PORT `I2C_0` / `I2C_1`, plus per-sensor-type
ports like `BME280_I2C0` that implicitly use the corresponding bus.

## UART0 / UART1

Two general-purpose serial ports for external sensors or an external GPS, each:

| Field | Type | Default | Notes |
| --- | --- | --- | --- |
| Enable | checkbox | off | Enabling UART0 also starts `taskSerial` (see the developer task table). |
| RX / TX GPIO | number, -1 to `GPIO_NUM_MAX` | -1 (unset) | |
| RTS/DE GPIO | number, -1 to `GPIO_NUM_MAX` | -1 (unset) | Also doubles as the RS-485 driver-enable pin when used for Modbus-style half-duplex devices. |
| Baudrate | select | one of 13 standard rates | n/a | |

## Modbus

| Field | Type | Default | Notes |
| --- | --- | --- | --- |
| Enable | checkbox | off | |
| Channel | select | -1 (unset) | Which UART carries the Modbus RTU bus. |
| Address | number | 0 | Modbus slave address to query. |
| DE GPIO | number | -1 (unset) | RS-485 driver-enable pin, if not sharing the UART's RTS pin above. |

## External TNC

Presents the firmware as a serial KISS/TNC2 endpoint to an external application. This
mirrors the BLE KISS mode on [Wireless](wireless.md#bluetooth), but over wired serial.

| Field | Type | Range | Default |
| --- | --- | --- | --- |
| Enable | checkbox | on/off | off |
| Channel | select | one of the UARTs | index 0 |
| Mode | select | 4 modes | index 0 |

Enabling this starts `taskSerial` (see the developer task table).

## 1-Wire

| Field | Type | Default | Notes |
| --- | --- | --- | --- |
| Enable | checkbox | off | |
| Data GPIO | number | -1 (unset) | Single-pin bus for DS18B20-family sensors (`DS1820_1Wire` on `/sensor`). |

## Counters

Two independent GPIO event counters, for pulse-output sensors (rain gauges,
flow meters, anemometers), each:

| Field | Type | Default | Notes |
| --- | --- | --- | --- |
| Enable | checkbox | off | |
| GPIO | number | -1 (unset) | |
| Active level | radio, LOW/HIGH | LOW | Which pulse edge/level counts as an event. |

!!! danger "The Counter 1 form updates Counter 0's enable flag"
    The submit handler for the Counter 1 form sets `config.counter0_enable` instead of
    `config.counter1_enable`, a copy-paste bug. Toggling **Enable** on the Counter 1
    section actually enables or disables Counter 0, and there is currently no way to
    enable Counter 1 independently from this page. The GPIO and Active-level fields for
    Counter 1 are unaffected and do write to the correct slot.
