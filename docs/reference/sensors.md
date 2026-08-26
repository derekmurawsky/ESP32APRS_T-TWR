# Sensors (`/sensor`)

Configures the **10 physical sensor slots** (`SENSOR_NUMBER = 10`) that feed both the
[Weather](weather.md) role's 23 named quantities and [Telemetry](telemetry.md)'s 5
analog channels. A sensor slot isn't useful on its own; it only does something once a
weather quantity or telemetry channel is pointed at it. This page also shows a live
readout of each enabled slot at the top, which is the fastest way to check that a
sensor is actually being read before wiring it into weather or telemetry.

Each of the 10 slots (SENSOR#1 through SENSOR#10) has the same template:

| Field | What it does | Range | Internal name |
| --- | --- | --- | --- |
| Enable | Turns this sensor slot on or off. A disabled slot is never read, even if Weather or Telemetry has a quantity pointed at it. | on/off | `sensor[n].enable` |
| Type | What kind of quantity this slot measures (temperature, humidity, CO2, and so on, from a list of 29). Selecting a type auto-fills a sensible Name and Unit below; you can still override both by hand afterward. | one of 29 quantity types | `sensor[n].type` |
| Name | The label shown for this reading in APRS/telemetry output. | up to 15 characters | `sensor[n].parm` |
| Unit | The unit shown alongside the reading (`°C`, `%RH`, and so on). This is also where [Weather](weather.md) gets the unit it displays for whichever named quantity you wire to this slot. | up to 10 characters | `sensor[n].unit` |
| PORT | Which physical bus or device this slot actually reads from (one of 26 sources: `UART0_CSV`, `UART1_CSV`, `ADC`, `I2C_0`/`I2C_1`, `COUNTER_0`/`COUNTER_1`, `LOGIC`, Modbus and I2C sensor-specific ports, `GNSS_NUM`/`GNSS_HDOP`, `SYS_BAT`, `PZEM`, or `DS1820_1Wire`). The buses themselves (I2C pins, UART pins, Modbus address, 1-Wire pin, counter GPIOs) are wired up on [Modules](modules.md), not here; this field only picks which already-wired bus this slot reads. | one of 26 physical sources | `sensor[n].port` |
| Addr/Reg/GPIO | The specific address, register, or pin on the bus chosen above: an I2C address, a Modbus register, or a GPIO number depending on Port. Selecting certain port types auto-fills a sensible default (for example 0x76 for a BME/BMP280 on I2C0, 0x5A for an SHT-style sensor). | 0-6500 | `sensor[n].address` |
| Sample | How often, in seconds, this slot takes a raw reading. | 0-9999 | `sensor[n].samplerate` |
| Average | The window, in seconds, over which raw readings are rolled into a running average before being reported. `0` disables averaging, so every reported value is the most recent raw reading. | 0-999 | `sensor[n].averagerate` |
| EQNS (a, b, c) | A calibration applied to the raw reading before it's reported: `a*v^2 + b*v + c`. Use this to convert a raw sensor value (like a voltage) into a real-world unit, or to correct a sensor that reads consistently high or low. Defaults to `a=0, b=1, c=0`, which reports the raw value unmodified. | -999 to 999, 5 decimal places | `sensor[n].eqns` |

## Connecting a sensor end to end

There's no single page that configures a sensor top to bottom; it spans three pages,
in this order:

1. **[Modules](modules.md)**: enable and wire the physical bus (I2C0/I2C1 pins and
   frequency, UART pins and baud rate, Modbus address, 1-Wire pin, or a counter GPIO).
2. **This page (`/sensor`)**: pick one of the 10 slots, set its Type/Port/Address to
   match what you wired in step 1, and its Sample/Average timing.
3. **[Weather](weather.md)** or **[Telemetry](telemetry.md)**: point a named weather
   quantity or a telemetry channel at the slot number you configured in step 2.

If a sensor isn't showing up in a weather report or telemetry channel, check the steps
in this order: is the bus enabled on Modules, is the slot enabled here with a live
reading in the monitor at the top of this page, and only then is Weather or Telemetry
actually pointed at that slot number.
