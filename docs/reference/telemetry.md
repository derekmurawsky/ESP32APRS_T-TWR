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

## Identity and timing

| Field | Type | Range | Default | Notes |
| --- | --- | --- | --- | --- |
| Enable | checkbox | on/off | off | |
| My Call | text | uppercased automatically | `NOCALL` | |
| My SSID | select | 0-15 | 0 | |
| Path | select | one of 17 named path aliases | index 0 (`OFF`) | |
| Comment | text, up to 25 chars | blank | `SYSTEM STATUS` | |
| Data Interval | number, seconds | n/a | 600 | How often telemetry *data* frames are sent. |
| Info Interval | number, seconds | n/a | 3600 | How often the PARM/UNIT/EQNS *metadata* frames are resent. These are the frames that let a client label your telemetry, and should repeat periodically since APRS clients that missed the first one otherwise show raw channel numbers. |
| TX Channel | checkboxes | RF / Internet | both on by default | |

## Analog channels (0-4)

Five channels, each with a **Data Channel** setting for which physical sensor slot
(0-10, see [Sensors](sensors.md)) feeds this telemetry channel, a **PARM** label (up to
10 chars) sent in the metadata frame, a **UNIT** (up to 8 chars) also sent in the
metadata frame, and an **EQNS** (a, b, c) linear/quadratic calibration applied before
sending: `a*v^2 + b*v + c`. Leave `a=0, b=1, c=0` to send the raw sensor value
unmodified.

Factory-default labels (before any sensor is actually wired up) are packet counters:
`RF->INET`, `INET->RF`, `Repeater`, `AllCount`, `AllDrop`, each in `Pkts`.

## Digital bits (5-12)

Eight status bits, packaged as APRS telemetry bits rather than numeric channels,
labeled by default `IGATE`, `DIGI`, `WX`, `SAT`, `INET`, `VPN`, `4G`, `FX25` (in
`En`/`ON` units). Each has an **Active** toggle in `tlm0_BITS_Active` (all 8 active by
default) selecting whether that bit is included in the outgoing bit field at all.
