# Digipeater (`/digi`)

Relay identity, timing, own-position beacon, and packet-type filtering for the
digipeater role. For how the WIDEn-N/TRACEn-N relay logic itself works, see the
[digipeater guide](../guides/digipeater.md). That logic isn't configurable; only the
fields below are.

## Identity and relay behavior

| Field | Type | Range | Default | Notes |
| --- | --- | --- | --- | --- |
| Digi Enable | checkbox | on/off | off | Master enable. |
| My Call | text | uppercased automatically | `NOCALL` | |
| My SSID | select | 0-15 | 3 | Values above 15 are silently reset to 3. |
| Digi Delay | number, ms | n/a | 0 | Pause before retransmitting a relayed packet. See [good neighbor practices](../guides/good-neighbor.md). |
| Time Stamp | checkbox | on/off | off | Include a timestamp on this digipeater's own position beacon. |

## Packet type filter

Checkboxes for Message, Telemetry, Status, Weather, Object, Item, Query, Buoy, and
Position each OR one `FILTER_*` bit into `digiFilter`. **Only packets whose type
matches one of the checked bits are digipeated at all.** This filter is checked
*before* the WIDEn-N relay logic runs, so an unchecked type is dropped outright, not
just hidden from a display.

**Default: Object, Item, Message, MIC-E, Position, and Weather are checked. Status,
Telemetry, Query, and Buoy packets are *not* relayed by a factory-default
digipeater.** If you expect this digipeater to relay telemetry or status packets from
other stations and it isn't, check this filter first.

## Own position beacon

| Field | Type | Range | Default | Notes |
| --- | --- | --- | --- | --- |
| Beacon Enable | checkbox | on/off | off | Whether the digipeater announces its own position at all. |
| Location | radio | Fix / GPS | Fix | |
| Latitude / Longitude / Altitude | number | -90 to 90 / -180 to 180 degrees, 0-10000 m | 13.7555 / 100.4930 / 0 | |
| Position Interval | number, seconds | n/a | 600 | |
| TX Channel | checkboxes | RF / Internet | n/a | `digi_loc2rf` (default on) / `digi_loc2inet` (default off) |
| Path | select | one of 17 named path aliases | index 8 | Path used for the digipeater's *own* beacon. Unrelated to the fixed WIDEn-N relay logic for packets it repeats. |
| Symbol | 2-char picker | `L#` | Conventionally a diamond or similar "infrastructure" icon. |
| PHG | text, calculated | blank | Power-Height-Gain code; use the "Calculate PHG" button rather than typing one by hand. |
| Comment | text, up to 25 chars | blank | |
| Status | text, up to 50 chars | `DIGI MODE` | Sent at a separate interval from position, currently not exposed as its own field on this page (defaults to 0, meaning off). |
