# iGate (`/igate`)

APRS-IS connection, gateway direction, filtering, and the iGate's own position beacon.
For a task-oriented walkthrough, including why there's no passcode field, see the
[iGate guide](../guides/igate.md).

## Identity and connection

| Field | Type | Range | Default | Notes |
| --- | --- | --- | --- | --- |
| iGate Enable | checkbox | on/off | off | Master enable. |
| My Call | text | uppercased automatically | `NOCALL` | Also determines the auto-calculated APRS-IS passcode. See the guide. |
| My SSID | select | 0-15 | 1 | |
| Object Name | text, 3-9 chars | blank = disabled | blank | Gate as a named object; changes the APRS-IS login identity to match. |
| APRS-IS Host | text | hostname | `aprs.dprns.com` | Any standard APRS-IS server works. |
| APRS-IS Port | number | n/a | 14580 | Standard APRS-IS full-feed port. |
| APRS-IS Filter | text, up to 30 chars | [javAPRSFilter](http://www.aprs-is.net/javAPRSFilter.aspx) syntax | `m/10` | Bounds what this iGate *receives* from APRS-IS. Critical if INET2RF is on. |

## Gateway direction

| Field | Type | Default | Notes |
| --- | --- | --- | --- |
| RF2INET | checkbox | **on** | Gate RF-heard packets to APRS-IS. Loop-protected: packets already marked `RFONLY`, `TCPIP`, `qA*`, or `NOGATE` are never gated this direction. |
| INET2RF | checkbox | **off** | Transmit APRS-IS traffic on RF. Bounded by the APRS-IS Filter above and by the INET2RF packet-type filter below. Packets gated this direction are stamped `TCPIP*` so a well-behaved iGate won't gate them back. |

## Per-direction packet type filters

Two independent sets of the same nine checkboxes (Message, Telemetry, Status, Weather,
Object, Item, Query, Buoy, Position): one for RF2INET, one for INET2RF.

| Direction | Default |
| --- | --- |
| RF2INET filter | **all types** (`0xFFF`). Everything heard on RF is eligible to gate to the internet. |
| INET2RF filter | Object, Item, Message, MIC-E, Position, Weather only. **Status, Telemetry, Query, and Buoy packets from APRS-IS are never transmitted on RF by default**, even with INET2RF enabled. |

The asymmetric defaults are deliberate. Gating everything RF to internet costs nothing
on RF, while gating internet to RF costs airtime, so the internet-to-RF direction ships
more conservative.

## Own position beacon

| Field | Type | Range | Default | Notes |
| --- | --- | --- | --- | --- |
| Beacon Enable | checkbox | on/off | off | |
| Location | radio | Fix / GPS | Fix | |
| Latitude / Longitude / Altitude | number | -90 to 90 / -180 to 180 degrees, 0-10000 m | 13.7555 / 100.4930 / 0 | |
| Position Interval | number, seconds | n/a | 600 | |
| TX Channel | checkboxes | RF / Internet | `igate_loc2rf` off / `igate_loc2inet` on by default | |
| Path | select | one of 17 named path aliases | index 8 | |
| Symbol | 2-char picker | `Lz` | |
| PHG | text, calculated | blank | Use "Calculate PHG" rather than typing one. See the guide. |
| Comment | text, up to 25 chars | blank | |
| Status | text, up to 50 chars | `IGATE MODE` | Sent at Status Interval (default 1800s, or 30 minutes), separately from the position beacon. |
| Time Stamp | checkbox | on/off | off | |
