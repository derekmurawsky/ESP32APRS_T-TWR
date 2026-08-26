# Sensors (`/sensor`)

Configures the **10 physical sensor slots** (`SENSOR_NUMBER = 10`) that feed both the
[Weather](weather.md) role's 23 named quantities and [Telemetry](telemetry.md)'s 5
analog channels. This page also shows a live readout of each enabled slot at the top.

Each of the 10 slots (SENSOR#1 through SENSOR#10) has the same template:

| Field | Type | Range | Notes |
| --- | --- | --- | --- |
| Enable | checkbox | on/off | All 10 slots disabled by default. |
| Type | select | one of 29 quantity types (`NONE`, `CO2`, `CH2O`, `TVOC`, `PM2.5`, `PM10`, `TEMPERATURE`, `HUMIDITY`, `PRESSURE`, `WIND_SPD`, `WIND_DIR`, `RAIN`, `LUMINOSITY`, `SOIL_TEMP`, `SOIL_HUM`, `WATER_TEMP`, `WATER_TDS`, `WATER_LEVEL`, `WATER_FLOW`, `VOLTAGE`, `CURRENT`, `POWER`, `ENERGY`, `FREQ`, `PF`, `SAT_NUM`, `SAT_HDOP`, `BATTERY_VOLT`, `BATTERY_PERCENT`) | Selecting a type auto-fills a sensible **Name** and **Unit** below via JavaScript; you can still override both by hand. |
| Name | text, up to 15 chars | free text | Shown as the APRS/telemetry parameter label. |
| Unit | text, up to 10 chars | free text | Shown as the parameter's unit. |
| PORT | select | one of 26 physical sources: `UART0_CSV`, `UART1_CSV`, `ADC`, `I2C_0`, `I2C_1`, `COUNTER_0`, `COUNTER_1`, `LOGIC`, `M701_Modbus`, `M702_Modbus`, `BME280_I2C0`/`I2C1`, `BMP280_I2C0`/`I2C1`, `SI7021_I2C0`/`I2C1`, `CCS811_I2C0`/`I2C1`, `GNSS_NUM`, `GNSS_HDOP`, `SHTxx_I2C0`/`I2C1`, `SYS_BAT`, `PZEM`, `MODBUS_16Bit`/`32Bit`, `DS1820_1Wire` | Which physical bus/device this slot reads from. The buses themselves (I2C pins, UART pins, Modbus address, 1-Wire pin, counter GPIOs) are wired up on [Modules](modules.md), not here. |
| Addr/Reg/GPIO | number | 0-6500 | Meaning depends on Port: an I2C address, a Modbus register, or a GPIO number. Selecting certain port types auto-fills a sensible default (for example 0x76/118 for a BME/BMP280 on I2C0, 0x5A/90 for an SHT-style sensor, 1 for PZEM, or 1000 for a Modbus register). |
| Sample | number, seconds | 0-9999 | How often this slot is read. |
| Average | number, seconds | 0-999 | Averaging window applied to the raw readings; `0` disables averaging (instant value). |
| EQNS (a, b, c) | number | -999 to 999, 5 decimal places | Calibration applied to the raw reading: `a*v^2 + b*v + c`. Defaults to `a=0, b=1, c=0` (unmodified). |

## Connecting a sensor end to end

There's no single page that configures a sensor top to bottom. It spans three pages.

1. **[Modules](modules.md)**: enable and wire the physical bus (I2C0/I2C1 pins and
   frequency, UART pins and baud rate, Modbus address, 1-Wire pin, or a counter GPIO).
2. **This page (`/sensor`)**: pick one of the 10 slots, set its Type/Port/Address to
   match what you wired, and its Sample/Average timing.
3. **[Weather](weather.md)** or **[Telemetry](telemetry.md)**: point a named weather
   quantity or a telemetry channel at the slot number you configured here.
