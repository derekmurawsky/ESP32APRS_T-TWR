# Tracker (`/tracker`)

Position beaconing for the tracker role. For a task-oriented walkthrough of setting
this up, see the [tracker guide](../guides/tracker.md). This page is the exhaustive
field reference.

## Identity

| Field | Type | Range | Default | Notes |
| --- | --- | --- | --- | --- |
| Tracker Enable | checkbox | on/off | off | Master enable for this role. |
| My Call | text | uppercased automatically | `NOCALL` | |
| My SSID | select | 0-15 | 7 | Values above 15 are silently reset to 13. |
| Object Name | text, 3-9 chars | blank = disabled | blank | Beacon as a named object instead of under your callsign-SSID. |
| Time Stamp | checkbox | on/off | off | Include a timestamp in the position report. |

## Position

| Field | Type | Range | Default | Notes |
| --- | --- | --- | --- | --- |
| Location | radio | Fix / GPS | Fix | Whether position comes from the fixed lat/lon/alt below or the GNSS receiver. |
| Latitude | number | -90 to 90 degrees | 13.7555 | |
| Longitude | number | -180 to 180 degrees | 100.4930 | |
| Altitude | number | 0-10000 m | 0 | |
| Position Interval | number | seconds | 600 | Only used when SmartBeaconing (below) is off. |
| TX Channel | checkboxes | RF / Internet | n/a | `trk_loc2rf`/`trk_loc2inet`, which channel(s) the tracker's own beacon goes out on. |
| Path | select | one of 17 named path aliases | index 2 | See [Reference conventions → Path aliases](index.md#conventions-used-on-every-page). |
| Comment | text, up to 25 chars | n/a | `TRACKER MODE` | |
| Status | text, up to 50 chars | n/a | blank | Sent at the separate Status interval (`trkSTSInv`), not with every position beacon. |

## SmartBeaconing

| Field | Type | Range | Default | Notes |
| --- | --- | --- | --- | --- |
| Smart Beacon | checkbox | on/off | **on** | When on, Position Interval above is ignored and the fields below control timing instead. |
| Compress | checkbox | on/off | on | Compressed position format. |
| Altitude | checkbox | on/off | on | Include altitude (requires GNSS position with a 3D fix). |
| Course/Speed | checkbox | on/off | on (`trk_cst`) | Include heading and speed in the report. |
| High speed (`hspeed`) | number, km/h | n/a | 120 | Speed at or above which the fast rate applies. |
| Fast rate (`maxInterval`) | number, seconds | n/a | 30 | Beacon period at or above High speed. |
| Low speed (`lspeed`) | number, km/h | n/a | 5 | Speed at or below which the slow rate applies. |
| Slow rate (`slowInterval`) | number, seconds | n/a | 600 | Beacon period at or below Low speed. |
| Min turn time (`minInterval`) | number, seconds | n/a | 5 | Minimum gap between corner-pegging beacons. |
| Turn angle (`minAngle`) | number, degrees | n/a | 25 | Heading change that triggers a corner-pegging beacon. |

See the [tracker guide's SmartBeaconing section](../guides/tracker.md#5-set-the-beacon-rate)
for how these interact.

## Symbols

| Field | Type | Default | Notes |
| --- | --- | --- | --- |
| Symbol (table + code) | 2-char picker | `/[` | Used when SmartBeaconing is **off**. |
| Move Symbol | 2-char picker | `/>` | Used instead of Symbol whenever SmartBeaconing is on and speed is at or above Low speed. |
| Stop Symbol | 2-char picker | `\>` | Used instead of Symbol whenever SmartBeaconing is on and speed is below Low speed. |

With SmartBeaconing enabled, the plain **Symbol** field above is never actually sent.
The tracker automatically switches between **Move Symbol** and **Stop Symbol** based on
current speed each time it beacons. This isn't stated anywhere in the UI, so if you set
a custom icon and it doesn't seem to take effect, check whether you edited the right
one of the three.
