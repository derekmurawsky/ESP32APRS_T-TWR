# Digipeater (`/digi`)

Turns this station into a digipeater: something that listens on RF and repeats
packets that ask to be relayed, extending the range of trackers and other stations
that can't reach an iGate directly. For how to set one up and when it actually helps,
see the [digipeater guide](../guides/digipeater.md). This page is the field-by-field
reference, including the relay identity, timing, own-position beacon, and packet
filtering settings.

Every table below reads: what the field does in plain terms, its valid range, its
factory default, and the internal name in the firmware source (useful if you're
grepping `webservice.cpp`/`config.h`, or filing a bug).

## Identity and relay behavior

| Field | What it does | Range | Default | Internal name |
| --- | --- | --- | --- | --- |
| Digi Enable | Turns the digipeater role on or off. While off, this station never repeats anyone else's packets, no matter what else is configured below. | on/off | off | `digi_en` |
| My Call | The callsign this digipeater identifies itself as when it inserts itself into a relayed packet's path, and when it beacons its own position. Typed text is uppercased automatically. | text | `NOCALL` | `digi_mycall` |
| My SSID | The SSID (the `-N` suffix after your callsign) this digipeater uses. Pick one not already used by another role on the same callsign, so operators can tell your tracker, digipeater, and iGate apart on the air. | 0-15 | 3 | `digi_ssid` |
| Digi Delay | A pause, in milliseconds, before this digipeater retransmits a packet it just relayed. Leave at 0 unless you know of another nearby digipeater that might key up on the exact same packet at the same instant; a small stagger reduces the chance of the two colliding on the air. See [good neighbor practices](../guides/good-neighbor.md). | milliseconds | 0 | `digi_delay` |
| Time Stamp | Adds a timestamp to this digipeater's own position beacon (does not affect the packets it relays for others). | on/off | off | `digi_timestamp` |

## Packet type filter

Nine checkboxes (Message, Telemetry, Status, Weather, Object, Item, Query, Buoy,
Position) decide which kinds of packets this digipeater will relay at all. A packet
whose type isn't checked here is dropped before the relay logic even looks at its
path, so unchecking a type is a hard "never repeat this," not just a display
preference. See [Filter checkboxes and packet types](index.md#filter-checkboxes-and-packet-types)
for what each label actually means and two gaps worth knowing about (the Buoy checkbox
does nothing, and saving this form removes Mic-E position packets from what gets
relayed, with no way to check a box to bring that back).

**Factory default:** Object, Item, Message, Position, and Weather are checked (plus
Mic-E, until you save this form once). Status, Telemetry, Query, and Buoy are not. If
you expect this digipeater to relay telemetry or status packets from other stations
and it isn't happening, check this filter before looking anywhere else.

Internal name: `digiFilter` (a bitmask combining `FILTER_*` values from
`include/main.h`).

## What this digipeater actually does when relaying (not configurable)

The checkboxes above decide *whether* a packet is eligible to be relayed. What
actually happens to an eligible packet's path is fixed, standards-compliant APRS
digipeating logic, not something you configure:

- A path containing `WIDEn-N` gets N decremented. If this digipeater was the last hop
  (N reaches 0), it replaces that path entry with its own callsign-SSID so the packet
  shows it was relayed. If hops remain, it marks itself as having used that hop and
  leaves the reduced `WIDEn-(N-1)` for the next digipeater.
- `TRACEn-N` behaves the same way, except this digipeater always adds its own
  callsign as a new entry on every hop, building a full trace of every station that
  touched the packet, rather than just marking a generic alias used.
- `RELAY`, `GATE`, and `ECHO` are older, single-hop aliases: this digipeater
  substitutes its own callsign and treats them as one immediate hop.
- `RFONLY` marks the hop as used without inserting this digipeater's callsign, which
  keeps the packet on RF only.
- A packet whose path already contains this digipeater's own callsign and SSID is
  treated as already handled and is not repeated again, which stops the same packet
  looping back through this same digipeater.
- A packet from source call `NOCALL` or `MYCALL`, or one that already carries a `qA`
  or `TCP` path element (meaning it came from the internet through an iGate), is
  dropped outright. A digipeater's job is RF-to-RF relay, not re-injecting internet
  traffic onto RF; that's what an iGate's INET2RF setting is for, see
  [iGate → Gateway direction](igate.md#gateway-direction).

## Own position beacon

A digipeater doesn't have to announce its own position, but doing so lets other
operators see it on a map and understand why their packets are being relayed.

| Field | What it does | Range | Default | Internal name |
| --- | --- | --- | --- | --- |
| Beacon Enable | Turns on position beaconing for this digipeater itself (separate from whether it relays other stations' packets). | on/off | off | `digi_bcn` |
| Location | Whether the position beacon uses the fixed Latitude/Longitude/Altitude below, or the GNSS receiver. Most digipeaters are installed at a fixed site, so Fix is typical. | Fix / GPS | Fix | `digi_gps` |
| Latitude / Longitude / Altitude | The fixed position to beacon, used when Location is set to Fix. | -90 to 90 / -180 to 180 degrees, 0-10000 m | 13.7555 / 100.4930 / 0 | `digi_lat` / `digi_lon` / `digi_alt` |
| Position Interval | How often, in seconds, this digipeater beacons its own position. A fixed site rarely needs this more often than every 10-30 minutes. | seconds | 600 | `digi_interval` |
| TX Channel: RF | Sends this digipeater's own position beacon over the radio, visible to anyone listening. | on/off | on | `digi_loc2rf` |
| TX Channel: Internet | Sends this digipeater's own position beacon to APRS-IS, which is what makes it show up on aprs.fi. Requires iGate to also be enabled and connected, see [TX Channel: RF and Internet](index.md#tx-channel-rf-and-internet); checking this alone is not enough. | on/off | off | `digi_loc2inet` |
| Path | The outgoing path used only for this digipeater's own beacon (see [Path aliases](index.md#path-aliases)). Unrelated to the fixed WIDEn-N/TRACEn-N relay logic above, which applies to packets this digipeater repeats for others. | one of 17 named path aliases | index 8 (`WIDE1-1`) | `digi_path` |
| Symbol | The map icon shown for this digipeater on aprs.fi and similar clients. Conventionally a diamond or similar "infrastructure" icon, to distinguish it from a tracker. | 2-character picker | `L#` | `digi_symbol` |
| PHG | A standard Power-Height-Gain code describing this digipeater's effective coverage, so other operators can judge its range at a glance. Use the "Calculate PHG" button rather than typing one by hand. | calculated text | blank | `digi_phg` |
| Comment | Free text appended to this digipeater's position beacon. | up to 25 characters | blank | `digi_comment` |
| Status | A separate status line, sent on its own schedule rather than with every position beacon. Currently that schedule isn't exposed as its own field on this page, so it defaults to never sending. | up to 50 characters | `DIGI MODE` (text set, but not sent because the interval defaults to 0) | `digi_status` / `digi_sts_interval` |
