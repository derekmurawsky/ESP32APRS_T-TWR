# Telemetry (`/tlm`)

Configures APRS telemetry: five analog channels sourced from physical sensor slots,
plus eight digital status bits, sent as standard APRS telemetry frames with
self-describing PARM/UNIT/EQNS metadata packets.

!!! warning "Only telemetry channel 0 is reachable from the web UI"
    The `Configuration` struct has a complete second channel (`tlm1_*`: enable,
    directions, SSID, path, intervals, PARM/UNIT/EQNS arrays, comment) declared in
    `include/config.h`, but nothing in `webservice.cpp` or `main.cpp` ever reads or
    writes it. It's dead configuration. There is currently no way to enable a second
    telemetry stream from this firmware, despite the struct suggesting one exists. The
    fields below are all channel 0.

!!! warning "The Tracker page's Object Name silently changes telemetry's identity too"
    The metadata messages this role sends (the PARM/UNIT/EQNS/BITS frames that let a
    client label your telemetry channels) address themselves using the [tracker
    page's](tracker.md) Object Name field (`trk_item`) if it's set, instead of this
    page's own My Call/My SSID. There is no Object Name field on this page; this
    dependency is invisible unless you already know to look for it. If your telemetry
    metadata is showing up addressed to something other than your telemetry
    callsign-SSID, check whether an Object Name is set on the Tracker page.

## Identity and timing

| Field | What it does | Range | Default | Internal name |
| --- | --- | --- | --- | --- |
| Enable | Turns telemetry channel 0 on or off. | on/off | off | `tlm0_en` |
| My Call | The callsign telemetry data frames are sent under (see the warning above for when this gets overridden). Typed text is uppercased automatically. | text | `NOCALL` | `tlm0_mycall` |
| My SSID | The SSID (the `-N` suffix after your callsign) this telemetry channel uses. | 0-15 | 0 | `tlm0_ssid` |
| Path | The outgoing path for telemetry frames. See [Path aliases](index.md#path-aliases). | one of 17 named path aliases | index 0 (`OFF`) | `tlm0_path` |
| Comment | Free text sent with the telemetry data. | up to 25 characters | `SYSTEM STATUS` | `tlm0_comment` |
| Data Interval | How often, in seconds, telemetry *data* frames (the actual channel readings) are sent. | seconds | 600 | `tlm0_data_interval` |
| Info Interval | How often, in seconds, the PARM/UNIT/EQNS *metadata* frames are resent. These are the frames that let a receiving client label your telemetry channels with real names and units instead of showing raw channel numbers; they need to repeat periodically since a client that missed the first one otherwise never learns the labels. | seconds | 3600 | `tlm0_info_interval` |
| TX Channel: RF | Sends telemetry frames over the radio. | on/off | **on** | `tlm0_2rf` |
| TX Channel: Internet | Sends telemetry frames to APRS-IS. Requires iGate to also be enabled and connected; see [TX Channel: RF and Internet](index.md#tx-channel-rf-and-internet). | on/off | **on** | `tlm0_2inet` |

!!! warning "An invalid SSID resets to 3, not to telemetry's own default of 0"
    If you type an SSID above 15 and save, the firmware silently replaces it with
    `3`, not with this page's factory default of `0`. This fallback value is shared
    code reused across every role's SSID field, so it isn't specific to telemetry.

## Analog channels (0-4)

Five channels, each reporting a numeric reading from a physical sensor:

| Field | What it does | Range | Internal name |
| --- | --- | --- | --- |
| Data Channel | Which physical sensor slot (see [Sensors](sensors.md)) feeds this telemetry channel's reading. | 0-10 | `tml0_data_channel` |
| PARM | The channel's label, sent in the metadata frame so a receiving client can show a real name instead of "Channel 1." | up to 10 characters | `tlm0_PARM` |
| UNIT | The channel's unit, also sent in the metadata frame. | up to 8 characters | `tlm0_UNIT` |
| EQNS (a, b, c) | A calibration applied to the raw sensor reading before sending: `a*v^2 + b*v + c`. Leave `a=0, b=1, c=0` to send the raw value unmodified. | -999 to 999, 5 decimal places | `tlm0_EQNS` |

Factory-default labels (before any sensor is wired up) are packet counters:
`RF->INET`, `INET->RF`, `Repeater`, `AllCount`, `AllDrop`, each in `Pkts`, which
report on this station's own traffic rather than an external sensor.

## Digital bits (5-12)

Eight status bits, packaged as APRS telemetry bits rather than numeric channels,
reporting this station's own internal state: `IGATE`, `DIGI`, `WX`, `SAT`, `INET`,
`VPN`, `4G`, `FX25` (in `En`/`ON` units), each showing whether that role or
subsystem is currently active. Each has an **Active** toggle in `tlm0_BITS_Active`
selecting whether that bit is included in the outgoing bit field at all; all 8 are
active by default.
