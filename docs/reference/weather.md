# Weather (`/wx`)

Configures the APRS weather (WX) role: station identity, position, and which of 23
named weather quantities are published, each sourced from one of the 10 physical
sensor slots configured on [Sensors](sensors.md).

## Identity and position

| Field | What it does | Range | Default | Internal name |
| --- | --- | --- | --- | --- |
| Enable | Turns the weather role on or off. While off, this station never sends a weather report, regardless of what's configured below or on [Sensors](sensors.md). | on/off | off | `wx_en` |
| Station Callsign | The callsign this weather station beacons under. Typed text is uppercased automatically. | text, up to 7 chars | `NOCALL` | `wx_mycall` |
| Station SSID | The SSID (the `-N` suffix after your callsign) this weather station uses. | 0-15 | 13 | `wx_ssid` |
| Object Name | If set (3 or more characters), the weather report is sent as a named APRS Object or Item instead of under your callsign-SSID, the same way as on the [tracker](tracker.md#object-name-and-time-stamp): Time Stamp on sends an Object, Time Stamp off sends an Item. | text, 3-9 chars | blank (beacons as your callsign) | `wx_object` |
| PATH | The outgoing path for this weather report. See [Path aliases](index.md#path-aliases). | one of 17 named path aliases | index 8 (`WIDE1-1`) | `wx_path` |
| Text Comment | Free text appended to the weather report. | up to 50 characters | `WX MODE` | `wx_comment` |
| Time Stamp | Adds a timestamp to the report; also controls Object vs. Item when Object Name is set, per above. | on/off | off | `wx_timestamp` |
| Location | Whether the weather report's position comes from the fixed Latitude/Longitude/Altitude below, or the GNSS receiver. | Fix / GPS | Fix | `wx_gps` |
| Latitude / Longitude / Altitude | The fixed position to report, used when Location is set to Fix. | -90 to 90 / -180 to 180 degrees, 0-10000 m | 13.7555 / 100.4930 / 0 | `wx_lat` / `wx_lon` / `wx_alt` |
| Interval | How often, in seconds, this station sends a weather report. | 0-3600 | 600 | `wx_interval` |
| TX Channel: RF | Sends the weather report over the radio. | on/off | **on** | `wx_2rf` |
| TX Channel: Internet | Sends the weather report to APRS-IS, which is what makes it show up on aprs.fi. Requires iGate to also be enabled and connected; see [TX Channel: RF and Internet](index.md#tx-channel-rf-and-internet). Unlike the tracker and digipeater, this one is **on by default**, so a freshly enabled weather station with a working iGate reaches the internet immediately without any extra step. | on/off | **on** | `wx_2inet` |

!!! warning "An invalid SSID resets to 3, not to the weather station's own default of 13"
    If you type an SSID above 15 and save, the firmware silently replaces it with
    `3`, not with this page's factory default of `13`. This fallback value is shared
    code reused across every role's SSID field, so it isn't specific to weather.

## Weather quantities

23 named quantities, each with its own **Enable** switch, a **Sensor Channel** select
(`NONE` or `SENSOR#1` through `SENSOR#10`, referring to the physical slots on
[Sensors](sensors.md)), and an averaging mode (instant reading vs. averaged). All 23
are disabled and unwired (`NONE`) by default; none are populated by
`defaultConfig()`, so a freshly enabled weather role reports nothing until you wire at
least one quantity to a sensor slot here.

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
wired to on [Sensors](sensors.md).
