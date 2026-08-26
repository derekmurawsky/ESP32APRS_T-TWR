# iGate (`/igate`)

Bridges packets between RF and APRS-IS, the internet backbone that feeds aprs.fi and
similar sites. This is also the role every other page's "Internet" TX Channel checkbox
depends on; see [TX Channel: RF and Internet](index.md#tx-channel-rf-and-internet) if
you landed here trying to figure out why another role's beacon isn't showing up
online. For a task-oriented walkthrough, see the [iGate guide](../guides/igate.md).

## Identity and connection

| Field | What it does | Range | Default | Internal name |
| --- | --- | --- | --- | --- |
| iGate Enable | Turns the iGate role on or off, including the APRS-IS connection every other role's Internet checkbox relies on. While off, nothing on this station can reach APRS-IS. | on/off | off | `igate_en` |
| My Call | The callsign this iGate logs into APRS-IS as, and beacons under (unless Object Name below is set). Typed text is uppercased automatically. | text | `NOCALL` | `aprs_mycall` |
| My SSID | The SSID (the `-N` suffix after your callsign) this iGate uses; conventionally `-10`. | 0-15 | 1 | `aprs_ssid` |
| Object Name | If set (3 or more characters), this iGate logs into APRS-IS *as that name* instead of as your callsign, and beacons as an Object or Item instead of under your callsign-SSID. See [Object Name changes your APRS-IS login](#object-name-changes-your-aprs-is-login) below. | text, 3-9 chars | blank (logs in and beacons as your callsign) | `igate_object` |
| APRS-IS Host | The APRS-IS server this iGate connects to. Any standard server works, including `rotate.aprs2.net` for a geographically-routed public server. | text, hostname | `aprs.dprns.com` | `aprs_host` |
| APRS-IS Port | The TCP port for that server. | number | 14580 | `aprs_port` |
| APRS-IS Filter | A [javAPRSFilter](http://www.aprs-is.net/javAPRSFilter.aspx) expression bounding what this iGate *receives* from APRS-IS. `m/10` means everything within 10 km of this station's position. This matters even if you never enable INET2RF, since a tighter filter means less data for the ESP32 to parse. | text, up to 30 chars | `m/10` | `aprs_filter` |

!!! warning "An invalid SSID resets to 13, not to the iGate's own default of 1"
    If you type an SSID above 15 and save, the firmware silently replaces it with
    `13`, not with the iGate's factory default of `1`. This fallback value is shared
    code reused across every role's SSID field, so it isn't specific to iGate.

### Object Name changes your APRS-IS login

Setting Object Name doesn't just change how this station beacons; it changes what
identity it logs into APRS-IS as. Normally the firmware calculates an APRS-IS
passcode from **My Call** and logs in as that callsign. With Object Name set, it
instead calculates the passcode from the object name itself and logs in as that name.
There's no separate passcode field either way; see the
[iGate guide](../guides/igate.md#2-set-identity-and-connect-to-aprs-is) for why. The
practical effect: if login to APRS-IS is failing right after setting an Object Name,
check the object name field for typos, not My Call.

The Time Stamp checkbox at the bottom of this page has the same effect on Object Name
as it does on the [tracker](tracker.md#object-name-and-time-stamp): with Object Name
set, Time Stamp on sends an APRS Object (periodically re-announced), Time Stamp off
sends an Item (not re-announced) instead.

## Gateway direction

| Field | What it does | Default | Internal name |
| --- | --- | --- | --- |
| RF2INET | Gates packets this station hears on RF to APRS-IS, so anyone browsing aprs.fi can see stations you can hear on radio. Loop-protected: a packet already marked `RFONLY`, `TCPIP`, `qA*`, or `NOGATE` is never gated this direction, since those markers mean it either already came from the internet or was explicitly told not to be gated. | **on** | `rf2inet` |
| INET2RF | Transmits packets from APRS-IS on RF, meaning internet traffic you don't control the volume or timing of will key up this station's transmitter. Bounded by the APRS-IS Filter above and by the INET2RF packet-type filter below. Packets sent this direction are stamped `TCPIP*` and this station's callsign, so a well-behaved iGate elsewhere won't gate them straight back to the internet and create a loop. | **off** | `inet2rf` |

RF2INET and INET2RF are a different thing from the RF/Internet **TX Channel**
checkboxes used on the tracker, digipeater, weather, and telemetry pages. Those
control whether *this station's own beacon* reaches APRS-IS at all. RF2INET/INET2RF
control whether this iGate relays *other stations'* traffic between RF and APRS-IS.
Both matter, but they're independent: you can gate other stations without ever
beaconing your own position, or beacon your own position with both gateway
directions turned off.

## Per-direction packet type filters

Two independent sets of the same nine checkboxes as elsewhere (Message, Telemetry,
Status, Weather, Object, Item, Query, Buoy, Position), one for RF2INET and one for
INET2RF. See [Filter checkboxes and packet types](index.md#filter-checkboxes-and-packet-types)
for what each label means, plus two verified gaps that apply here too: the Buoy
checkbox has no effect, and saving either of these forms permanently excludes Mic-E
position packets, since neither has a checkbox for that bit.

| Direction | Default |
| --- | --- |
| RF2INET filter | All types. Every packet type this station hears on RF is eligible to gate to the internet. |
| INET2RF filter | Object, Item, Message, Position, and Weather only. **Status, Telemetry, Query, and Buoy packets from APRS-IS are never transmitted on RF**, even with INET2RF enabled, until you change this filter. |

The asymmetric defaults are deliberate. Gating everything RF to internet costs
nothing on RF, while gating internet to RF costs airtime, so the internet-to-RF
direction ships more conservative.

## Own position beacon

| Field | What it does | Range | Default | Internal name |
| --- | --- | --- | --- | --- |
| Beacon Enable | Turns on position beaconing for this iGate itself, separate from whatever it's gating for other stations. | on/off | off | `igate_bcn` |
| Location | Whether the position beacon uses the fixed Latitude/Longitude/Altitude below, or the GNSS receiver. | Fix / GPS | Fix | `igate_gps` |
| Latitude / Longitude / Altitude | The fixed position to beacon, used when Location is set to Fix. | -90 to 90 / -180 to 180 degrees, 0-10000 m | 13.7555 / 100.4930 / 0 | `igate_lat` / `igate_lon` / `igate_alt` |
| Position Interval | How often, in seconds, this iGate beacons its own position. | seconds | 600 | `igate_interval` |
| TX Channel: RF | Sends this iGate's own position beacon over the radio. | on/off | off | `igate_loc2rf` |
| TX Channel: Internet | Sends this iGate's own position beacon to APRS-IS. Since this page's iGate connection is what every other role's Internet checkbox depends on, checking this here always works once iGate Enable is on and connected; see [TX Channel: RF and Internet](index.md#tx-channel-rf-and-internet). | on/off | **on** | `igate_loc2inet` |
| Path | The outgoing path for this iGate's own beacon. See [Path aliases](index.md#path-aliases). | one of 17 named path aliases | index 8 (`WIDE1-1`) | `igate_path` |
| Symbol | The map icon shown for this iGate. | 2-character picker | `Lz` | `igate_symbol` |
| PHG | A standard Power-Height-Gain code describing this station's effective coverage. Use the "Calculate PHG" button rather than typing one by hand. | calculated text | blank | `igate_phg` |
| Comment | Free text appended to this iGate's position beacon. | up to 25 characters | blank | `igate_comment` |
| Status | A separate status line, sent at its own Status Interval rather than with every position beacon. | up to 50 characters | `IGATE MODE` | `igate_status` / `igate_sts_interval` (default 1800s, or 30 minutes) |
| Time Stamp | See [Object Name changes your APRS-IS login](#object-name-changes-your-aprs-is-login) above; this checkbox's effect depends on whether Object Name is set. | on/off | off | `igate_timestamp` |
