# Modules (`/mod`)

The peripheral/bus configuration page: GNSS, both UARTs, the RF module's own GPIO
wiring and ADC calibration, both I2C buses, Modbus RS-485, the external TNC serial
port, 1-Wire, and the two GPIO event counters. Each section is its own form. Most
changes here require a hardware reboot to take effect, which the page's confirmation
alert states explicitly.

On a stock T-TWR Plus, the RF module wiring, ADC, and GNSS sections are already
correct for the board and rarely need to change. They matter mainly if you're
adapting this firmware to different hardware, or debugging why a stock board isn't
reading its sensors. **Read the UART1 warning below before touching UART settings on
a stock board:** the on-board GNSS receiver and the general-purpose UART1 port are the
same physical UART, sharing the same configuration.

## GNSS

| Field | What it does | Range | Default | Internal name |
| --- | --- | --- | --- | --- |
| Enable | Turns GNSS reading on or off. While off, no role can get a position from the receiver, even if Location is set to GPS elsewhere. | on/off | **on** | `gnss_enable` |
| PORT | Which UART or connection the GNSS receiver is read from. On the T-TWR Plus, the on-board receiver is wired to `UART1` (see the warning below); `UART2` is present in this list but does nothing on this hardware. | `NONE` / `UART0` / `UART1` / `UART2` / `TCP` | index 2 (`UART1`) | `gnss_channel` |
| AT Command | An AT command sent to the GNSS module at startup, for modules that need a mode-switch command to start outputting NMEA data. Leave blank for the T-TWR Plus's stock receiver. | text, up to 30 chars | blank | `gnss_at_command` |
| TCP Host | The address of a network-attached GNSS source. Only used when PORT is `TCP`. | text, up to 20 chars | `192.168.0.1` | `gnss_tcp_host` |
| TCP Port | The port for that network-attached GNSS source. | 1024-65535 | 8080 | `gnss_tcp_port` |

!!! danger "The on-board GNSS receiver shares its port with the general-purpose UART1 setting below"
    On a factory-default T-TWR Plus, GNSS PORT is set to `UART1`, and the
    general-purpose **UART1** section further down this page is *the same physical
    UART*: it defaults to enabled, 9600 baud, RX on GPIO 5, TX on GPIO 6, which is
    exactly the on-board GNSS receiver's wiring. If you change UART1's baud rate or
    pins here to attach a different external device, you will break the on-board
    GNSS receiver, since you'd be reconfiguring the same hardware GNSS already
    depends on. If you need a serial port for an external sensor and this station
    still needs its GPS, use **UART0** instead (see the note in that section below).

## RF module (GPIO wiring and ADC)

Advanced/hardware settings: the GPIO pins and analog front-end calibration behind
the transceiver configured on [Radio](radio.md). Correct out of the box for the
T-TWR Plus; you'd only touch these porting the firmware to different hardware.

| Field | What it does | Range | Default | Internal name |
| --- | --- | --- | --- | --- |
| RX / TX GPIO | The audio pins between the ESP32-S3 and the RF module: RX carries demodulated audio in from the radio, TX carries audio out to it. | -1 to `GPIO_NUM_MAX` | 48 / 39 | `rf_rx_gpio` / `rf_tx_gpio` |
| PD GPIO | The pin controlling the RF module's power-down state. | -1 to `GPIO_NUM_MAX` | 40 | `rf_pd_gpio` |
| PWR GPIO | The pin switching the RF module's own power on and off. | -1 to `GPIO_NUM_MAX` | 38 | `rf_pwr_gpio` |
| PTT GPIO | The push-to-talk pin that keys the transmitter. | -1 to `GPIO_NUM_MAX` | 41 | `rf_ptt_gpio` |
| SQL GPIO | An optional hardware squelch-detect pin. Not used on the T-TWR Plus, since squelch state is read over the module's UART/AT interface instead. | -1 to `GPIO_NUM_MAX` | -1 (unused) | `rf_sql_gpio` |
| SQL / PD / PWR / PTT Active level | Which logic level on each pin above means "active" (squelch open, powered down, powered on, transmitting). Depends on the specific RF module's hardware design; the T-TWR Plus's defaults already match its on-board module. | LOW/HIGH per pin | PD active-high, PWR/PTT active-low, SQL active-low | `rf_pd_active` / `rf_pwr_active` / `rf_ptt_active` / `rf_sql_active` |
| Baudrate | The AT-command UART speed to the RF module, for SA868-family modules that accept serial AT commands (as opposed to the audio path, which is separate). | one of 13 standard rates | 9600 | `rf_baudrate` |
| ADC Attenuation | The input attenuation on the ESP32-S3's ADC pin reading the RF module's demodulated audio. Affects how much of the audio's voltage range the ADC captures; the default matches the T-TWR Plus's audio output level. | number | 4 (11 dB) | `adc_atten` |
| ADC DC Offset | A DC bias correction applied to the audio ADC reading, compensating for the RF module's audio output not being perfectly centered around the ADC's reference voltage. | number | 600 | `adc_dc_offset` |

## I2C bus 0 / I2C bus 1

Two independent I2C buses for attaching sensors. Sensors on [Sensors](sensors.md)
reference these as PORT `I2C_0` / `I2C_1`, plus per-sensor-type ports like
`BME280_I2C0` that implicitly use the corresponding bus. Each bus has the same
template:

| Field | What it does | Default | Internal name |
| --- | --- | --- | --- |
| Enable | Turns this I2C bus on or off. | off | `i2c_enable` / `i2c1_enable` |
| SDA GPIO | The data pin for this bus. | -1 (unset) | `i2c_sda_pin` / `i2c1_sda_pin` |
| SCK GPIO | The clock pin for this bus. | -1 (unset) | `i2c_sck_pin` / `i2c1_sck_pin` |
| Frequency | The I2C clock speed. Bus 1 defaults slower, which helps with I2C sensors that don't reliably support 400 kHz fast mode. | 400000 Hz (bus 0) / 100000 Hz (bus 1) | `i2c_freq` / `i2c1_freq` |

## UART0 / UART1

Two general-purpose serial ports, most commonly used for an external sensor or GPS
that isn't the on-board GNSS receiver. Each has the same template:

| Field | What it does | Default | Internal name |
| --- | --- | --- | --- |
| Enable | Turns this UART on or off. | UART0 off, **UART1 on** | `uart0_enable` / `uart1_enable` |
| RX / TX GPIO | The receive and transmit pins for this UART. | UART0: GPIO 44/43 (the same pins as this board's USB/debug serial console); UART1: GPIO 5/6 (the on-board GNSS receiver's wiring) | `uart0_rx_gpio`/`uart0_tx_gpio`, `uart1_rx_gpio`/`uart1_tx_gpio` |
| RTS/DE GPIO | An optional flow-control pin, which doubles as the RS-485 driver-enable pin when this UART is used for a Modbus-style half-duplex device. | -1 (unset) | `uart0_rts_gpio` / `uart1_rts_gpio` |
| Baudrate | The serial speed for whatever's attached to this UART. | UART0: 115200; UART1: 9600 | `uart0_baudrate` / `uart1_baudrate` |

!!! warning "UART0 shares pins with the debug/flashing console, and UART1 is GNSS by default"
    UART0's default pins (GPIO 43/44) are the same pins used for this board's
    USB-to-serial console during normal operation and firmware flashing. UART0 is
    disabled by default specifically to avoid a conflict there; enabling it is safe as
    long as you're not also relying on the serial monitor at the same time. UART1, as
    covered in the GNSS warning above, *is* the on-board GNSS receiver by default. If
    you need a free general-purpose serial port on a stock board, UART0 is the safer
    choice of the two, since nothing else on a stock board depends on it.

## Modbus

| Field | What it does | Default | Internal name |
| --- | --- | --- | --- |
| Enable | Turns Modbus RTU polling on or off. | off | `modbus_enable` |
| Channel | Which UART (0 or 1) carries the Modbus RTU bus. See the UART warning above before pointing this at UART1 on a stock board. | -1 (unset) | `modbus_channel` |
| Address | The Modbus slave address this station queries. | 0 | `modbus_address` |
| DE GPIO | An RS-485 driver-enable pin, if your Modbus adapter needs one separate from the UART's own RTS pin above. | -1 (unset) | `modbus_de_gpio` |

## External TNC

Presents the firmware as a serial KISS/TNC2 endpoint to an external application (a
laptop running APRS software, for example), the wired-serial equivalent of the BLE
KISS mode on [Wireless](wireless.md#bluetooth).

| Field | What it does | Range | Default | Internal name |
| --- | --- | --- | --- | --- |
| Enable | Turns the external TNC serial endpoint on or off. Enabling this starts a dedicated background task to service the connection. | on/off | off | `ext_tnc_enable` |
| Channel | Which UART (0 or 1) the external TNC endpoint uses. See the UART warning above before pointing this at UART1 on a stock board. | one of the UARTs | index 0 | `ext_tnc_channel` |
| Mode | Which serial protocol this endpoint speaks. | 4 modes | index 0 | `ext_tnc_mode` |

## 1-Wire

| Field | What it does | Default | Internal name |
| --- | --- | --- | --- |
| Enable | Turns the 1-Wire bus on or off. | off | `onewire_enable` |
| Data GPIO | The single data pin for this bus, used by DS18B20-family temperature sensors (`DS1820_1Wire` on [Sensors](sensors.md)). | -1 (unset) | `onewire_gpio` |

## Counters

Two independent GPIO event counters, for pulse-output sensors like rain gauges, flow
meters, or anemometers, where each pulse represents a fixed unit (a tip of the rain
gauge bucket, a rotation of the flow meter). Each has the same template:

| Field | What it does | Default | Internal name |
| --- | --- | --- | --- |
| Enable | Turns this counter on or off. | off | `counter0_enable` / `counter1_enable` |
| GPIO | The pin this counter watches for pulses. | -1 (unset) | `counter0_gpio` / `counter1_gpio` |
| Active level | Which pulse edge or level counts as an event, matching how your sensor's output is wired (a switch that pulls to ground vs. one that pulls high). | LOW/HIGH | LOW | `counter0_active` / `counter1_active` |

!!! danger "The Counter 1 form updates Counter 0's enable flag"
    The submit handler for the Counter 1 form sets `config.counter0_enable` instead of
    `config.counter1_enable`, a copy-paste bug. Toggling **Enable** on the Counter 1
    section actually enables or disables Counter 0, and there is currently no way to
    enable Counter 1 independently from this page. The GPIO and Active-level fields for
    Counter 1 are unaffected and do write to the correct slot.
