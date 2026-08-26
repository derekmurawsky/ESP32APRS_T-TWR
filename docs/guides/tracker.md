# Walkthrough: set up a tracker

This walks through turning on the tracker role so the station beacons its position —
either fixed, or moving from GNSS with SmartBeaconing.

**You need:** a licensed callsign, an SSID for this role (tracker conventionally uses
`-9` for a mobile station), and either a fixed lat/lon or the board's built-in GNSS
receiver with a sky view.

## 1. Confirm the radio is set up

Before enabling any role, `/radio` should already have the correct **RF Type** for
your board and a **TX/RX Frequency** legal in your region — see
[First configuration](../getting-started/first-config.md) if you haven't done this yet.
The tracker will not transmit until `RF Enable` is on here.

## 2. Choose fixed position or GNSS

Go to **`/tracker`**.

### Fixed position

Leave GNSS position off and enter:

- **Latitude / Longitude** — decimal degrees.
- **Altitude** — meters, optional.

This is correct for a base station or a repeater site that never moves — you get a
static, accurate position without waiting on a GPS fix.

### GNSS position

If your station is mobile, enable GNSS position on this page. The GNSS receiver itself
must also be enabled and given a fix — check `/mod` for the GNSS **Enable** and **Port**
settings. On the T-TWR Plus the receiver is on-board, so unless you've rewired it the
default port is correct; just confirm **Enable** is checked.

Give the receiver a clear view of the sky before you rely on it — indoors it can take
several minutes for the first fix, or never acquire at all.

## 3. Set identity

- **My Call** — your callsign, uppercased automatically.
- **My SSID** — 0–15. Conventionally `9` for a mobile tracker, but any value not in use
  by another role on the same callsign works.
- **Object name** — leave blank unless you specifically want to beacon as a named
  object rather than under your own callsign-SSID (useful for a second, unattended
  tracker under the same license).

## 4. Pick a symbol

Use the symbol picker (linked from `/tracker`, backed by `/symbol`) to choose the icon
shown on aprs.fi and other clients — a car, a person, a bicycle, whatever matches how
the station is actually carried. This is cosmetic but makes the station recognizable at
a glance to other operators.

## 5. Set the beacon rate

You have two choices here, and they interact:

### Fixed interval

If **Smart Beacon** is off, the tracker beacons every **Position Interval** seconds,
regardless of speed. Simple, but wastes airtime when stationary and under-reports a
fast-moving station.

### SmartBeaconing (recommended when mobile)

With **Smart Beacon** on, the beacon rate adapts to speed and turns using these fields
(all in seconds unless noted; speed thresholds are km/h):

| Field | Default | Meaning |
| --- | --- | --- |
| High speed | 120 km/h | Speed at or above which the fast rate applies |
| Fast rate (`maxInterval`) | 30 s | Beacon period once you're at or above High speed |
| Low speed | 5 km/h | Speed at or below which the slow rate applies |
| Slow rate (`slowInterval`) | 600 s | Beacon period once you're at or below Low speed |
| Min turn time (`minInterval`) | 5 s | Shortest gap allowed between beacons triggered by a turn |
| Turn angle (`minAngle`) | 25° | Heading change that triggers an extra beacon between scheduled ones |

Between the low and high speed thresholds, the interval scales proportionally — faster
means more frequent beacons, down to the fast rate floor. A turn sharper than the turn
angle forces an extra beacon (corner-pegging) so your track doesn't cut corners on the
map, as long as at least the min turn time has passed since the last one.

The field names on the page (`maxInterval`/`minInterval`) don't map intuitively onto
"fast" and "slow" — the table above gives the plain-English meaning of each.

### Extra fields worth setting

- **Compress** — use compressed position format (shorter packets, same precision).
  Leave on unless you need compatibility with very old decoders.
- **Altitude** — include altitude in the position report.
- **Course/Speed** — include heading and speed (only meaningful with GNSS position).
- **Comment** — up to 25 characters appended to your beacon, e.g. `"73 de N0CALL"`.

## 6. Enable and apply

Check **Tracker Enable**, click **Apply**, then reboot from `/system` if the page
doesn't do it for you.

## 7. Verify

- **OLED display** — should show outgoing TX activity when a beacon is sent.
- **`/dashboard`** — shows recent transmitted packets.
- **aprs.fi** — search your callsign-SSID. If you have `trk_loc2inet` (position to
  internet) enabled and a working iGate somewhere hears you, your track should appear
  within a few minutes of the first beacon.

If nothing appears on aprs.fi but the OLED shows TX activity, the packet is going out
over RF but nobody is gating it to the internet — that's expected unless you or someone
nearby runs an iGate that can hear you. See [good neighbor practices](good-neighbor.md)
before assuming a problem.

## Common issues

| Symptom | Likely cause |
| --- | --- |
| No TX activity at all | Tracker not actually enabled, or `RF Enable` off on `/radio` |
| GNSS position stuck at 0,0 | No fix yet — check antenna placement and wait, or verify GNSS is enabled on `/mod` |
| Beaconing far too often | Smart Beacon off with a short fixed interval, or High speed set too low |
| Symbol shows as a generic dot | Symbol not set, or set to a code your client doesn't recognize |
