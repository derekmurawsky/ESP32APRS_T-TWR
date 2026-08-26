# Weather (`/wx`)

Configures the APRS weather (WX) role: station identity, position, and which of 23
named weather quantities are published, each sourced from one of the 10 physical
sensor slots configured on [Sensors](sensors.md).

## Identity and position

| Field | Type | Range | Default | Notes |
| --- | --- | --- | --- | --- |
| Enable | checkbox | on/off | off | Master enable. |
| Station Callsign | text, ≤7 chars | uppercased automatically | `NOCALL` | |
| Station SSID | select | 0-15 | 13 | |
| Object Name | text, 3-9 chars | blank = disabled | blank | |
| PATH | select | one of 17 named path aliases | index 8 | |
| Text Comment | text, up to 50 chars | blank | `WX MODE` | |
| Time Stamp | checkbox | on/off | off | |
| Location | radio | Fix / GPS | Fix | |
| Latitude / Longitude / Altitude | number | -90 to 90 / -180 to 180 degrees, 0-10000 m | 13.7555 / 100.4930 / 0 | |
| Interval | number, seconds | 0-3600 | 600 | |
| TX Channel | checkboxes | RF / Internet | `wx_2rf` on / `wx_2inet` on by default | Both directions on by default, unlike the tracker/digi/igate beacons. |

## Weather quantities

23 named quantities, each with its own **Enable** switch and a **Sensor Channel**
select (`NONE` or `SENSOR#1` through `SENSOR#10`, referring to the physical slots on
[Sensors](sensors.md)) and an averaging mode (instant reading vs. averaged):

| # | Quantity |
| --- | --- |
| 1 | Wind Course |
| 2 | Wind Speed |
| 3 | Wind Gust |
| 4 | Temperature |
| 5 | Rain (1 hr) |
| 6 | Rain (24 hr) |
| 7 | Rain (since midnight) |
| 8 | Humidity |
| 9 | Barometric pressure |
| 10 | Luminosity |
| 11 | Snow |
| 12 | Soil Temperature |
| 13 | Soil Humidity |
| 14 | Water Temperature |
| 15 | Water TDS |
| 16 | Water Level |
| 17 | PM 2.5 |
| 18 | PM 10 |
| 19 | CO2 |
| 20 | CH2O (formaldehyde) |
| 21 | TVOC |
| 22 | UV |
| 23 | Sound |

None of these has a hard-coded unit on this page. The unit shown in the outgoing APRS
weather report comes from whatever you set as the **Unit** for the sensor slot it's
wired to on [Sensors](sensors.md). All 23 are disabled and unwired (`NONE`) by default;
none are populated by `defaultConfig()`.
