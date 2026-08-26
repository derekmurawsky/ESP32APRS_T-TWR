# Tracker (`/tracker`)

Position beaconing for the tracker role: reporting where this station is, either from
a fixed location or from the GNSS receiver. For a task-oriented walkthrough, see the
[tracker guide](../guides/tracker.md). This page is the field-by-field reference.

## Identity

| Field | What it does | Range | Default | Internal name |
| --- | --- | --- | --- | --- |
| Tracker Enable | Turns the tracker role on or off. While off, this station never sends a position beacon, no matter what else is configured below. | on/off | off | `trk_en` |
| My Call | The callsign this tracker beacons under. Typed text is uppercased automatically. | text | `NOCALL` | `trk_mycall` |
| My SSID | The SSID (the `-N` suffix after your callsign) this tracker uses; conventionally `-9` for a mobile station. Pick one not already used by another role on the same callsign. | 0-15 | 7 | `trk_ssid` |
| Object Name | If set (3 or more characters), the tracker beacons as a named APRS Object or Item instead of under your plain callsign-SSID. See [Object Name and Time Stamp](#object-name-and-time-stamp) below for exactly which one, and why it matters. | text, 3-9 chars | blank (beacons as your callsign) | `trk_item` |
| Time Stamp | With Object Name blank, adds a timestamp to an otherwise normal position report. With Object Name set, this checkbox decides whether the beacon is sent as an Object or an Item; see below. | on/off | off | `trk_timestamp` |

!!! warning "An invalid SSID resets to 13, not to the tracker's own default of 7"
    If you type an SSID above 15 and save, the firmware silently replaces it with
    `13`, not with the tracker's factory default of `7`. This fallback value (`13`) is
    shared code reused across every role's SSID field, so it doesn't mean anything
    specific to tracking; it's just whatever the firmware falls back to when the
    number you typed doesn't fit. If your tracker's SSID unexpectedly becomes 13 after
    an edit, this is why.

### Object Name and Time Stamp

Setting Object Name changes what kind of APRS packet the tracker sends, and the Time
Stamp checkbox controls which of two kinds:

- **Object Name set, Time Stamp on:** sends an APRS **Object** report. Objects are
  meant to be periodically re-announced to stay "alive" on other stations' maps, which
  is why this format carries a timestamp.
- **Object Name set, Time Stamp off:** sends an APRS **Item** report instead. Items
  are meant for things that don't need re-announcing, so there's no timestamp.
- **Object Name blank:** Time Stamp just adds or removes a timestamp on an otherwise
  normal position report under your own callsign-SSID. It does not change the packet
  type in this case.

None of this is explained in the UI: the same Time Stamp checkbox means something
different depending on whether Object Name is set.

## Position

| Field | What it does | Range | Default | Internal name |
| --- | --- | --- | --- | --- |
| Location | Whether the position beacon uses the fixed Latitude/Longitude/Altitude below, or the GNSS receiver. | Fix / GPS | Fix | `trk_gps` |
| Latitude / Longitude / Altitude | The fixed position to beacon, used when Location is set to Fix. | -90 to 90 / -180 to 180 degrees, 0-10000 m | 13.7555 / 100.4930 / 0 | `trk_lat` / `trk_lon` / `trk_alt` |
| Position Interval | How often, in seconds, the tracker beacons when SmartBeaconing (below) is off. Ignored while SmartBeaconing is on. | seconds | 600 | `trk_interval` |
| TX Channel: RF | Sends this tracker's position beacon over the radio, visible to anyone listening. | on/off | on | `trk_loc2rf` |
| TX Channel: Internet | Sends this tracker's position beacon to APRS-IS, which is what makes it show up on aprs.fi. Requires iGate to also be enabled and connected; see [TX Channel: RF and Internet](index.md#tx-channel-rf-and-internet). Checking this alone is not enough. | on/off | off | `trk_loc2inet` |
| Path | The outgoing path for this tracker's beacon. See [Path aliases](index.md#path-aliases). | one of 17 named path aliases | index 2 (`DST-TRACE 2`) | `trk_path` |
| Comment | Free text appended to the position beacon. | up to 25 characters | blank | `trk_comment` |
| Status | A separate status line, sent at its own Status Interval (`trkSTSInv`) rather than with every position beacon. That interval defaults to `0`, meaning it never sends on its own. | up to 50 characters | blank | `trk_status` |

## SmartBeaconing

| Field | What it does | Range | Default | Internal name |
| --- | --- | --- | --- | --- |
| Smart Beacon | Turns on speed-adaptive beaconing. While on, Position Interval above is ignored and the fields below control timing instead. | on/off | **on** | `trk_smartbeacon` |
| Compress | Uses APRS's compressed position format: a shorter packet encoding the same latitude/longitude precision. Leave on unless you specifically need compatibility with a very old decoder that can't parse compressed positions. | on/off | on | `trk_compress` |
| Altitude | Includes altitude in the position report. Only meaningful with GNSS position and a 3D fix; a fixed-position beacon uses the Altitude field above regardless. | on/off | on | `trk_altitude` |
| Course/Speed | Includes heading and speed in the report. Only meaningful with GNSS position; there's no heading or speed to report from a fixed location. | on/off | on | `trk_cst` |
| High speed | The speed, in km/h, at or above which the tracker uses its fastest beacon rate (below). | km/h | 120 | `hspeed` |
| Fast rate | The beacon period, in seconds, once speed reaches High speed. This is the *shortest* interval SmartBeaconing will use, despite the field being named "max." | seconds | 30 | `maxInterval` |
| Low speed | The speed, in km/h, at or below which the tracker uses its slowest beacon rate (below). Typically low enough to mean "stopped." | km/h | 5 | `lspeed` |
| Slow rate | The beacon period, in seconds, once speed drops to Low speed or below. This is the *longest* interval SmartBeaconing will use, despite the field being named "min." | seconds | 600 | `slowInterval` |
| Min turn time | The minimum gap, in seconds, allowed between two beacons triggered by turning a corner. Prevents a series of quick turns from flooding the channel with beacons. | seconds | 5 | `minInterval` |
| Turn angle | The heading change, in degrees, that's sharp enough to trigger an extra beacon between the scheduled ones, so a turn shows up promptly on other stations' maps instead of only at the next scheduled interval. | degrees | 25 | `minAngle` |

Between Low speed and High speed, the beacon interval scales down smoothly from the
slow rate toward the fast rate as speed increases. See the
[tracker guide's SmartBeaconing section](../guides/tracker.md#5-set-the-beacon-rate)
for a worked example of how these interact.

## Symbols

| Field | What it does | Default | Internal name |
| --- | --- | --- | --- |
| Symbol | The map icon used for this tracker's beacon. Only actually sent while SmartBeaconing is **off**; see below. | `/[` | `trk_symbol` |
| Move Symbol | The icon used instead of Symbol whenever SmartBeaconing is on and current speed is at or above Low speed. | `/>` | `trk_symmove` |
| Stop Symbol | The icon used instead of Symbol whenever SmartBeaconing is on and current speed is below Low speed. | `\>` | `trk_symstop` |

!!! warning "With SmartBeaconing on, the plain Symbol field is never sent"
    The tracker automatically switches between Move Symbol and Stop Symbol based on
    current speed, every time it beacons. This isn't stated anywhere in the UI. If you
    set a custom icon on the plain Symbol field and it doesn't seem to take effect,
    check whether SmartBeaconing is on, and if so, edit Move Symbol and Stop Symbol
    instead.
