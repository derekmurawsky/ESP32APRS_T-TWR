# Walkthrough: set up an iGate

An iGate bridges packets between RF and APRS-IS, the internet backbone that feeds
aprs.fi and similar sites. This is the role with the most potential to cause trouble
for other operators if misconfigured — read
[good neighbor practices](good-neighbor.md) before enabling `inet2rf`.

**You need:** a licensed callsign, an SSID for this role, and internet connectivity
(via `/wireless` — see [First configuration](../getting-started/first-config.md)). No
manual APRS-IS passcode is needed; it's calculated automatically from your callsign.

## 1. Confirm the radio and network are up

- `/radio` — RF Type and a legal frequency, `RF Enable` on if you want the RF side of
  the gateway to work at all.
- `/wireless` — the board must actually be online for the internet side to connect;
  check it has joined a network or is reachable through its AP with a working uplink.

## 2. Set identity and connect to APRS-IS

Go to **`/igate`**.

- **My Call** — your callsign; **My SSID** — conventionally `-10` for an iGate, but any
  unused value on your callsign works.
- **APRS-IS Host / Port** — the default points at a public APRS-IS server
  (`aprs.dprns.com:14580`); any standard APRS-IS server works, including
  `rotate.aprs2.net:14580` for a geographically-routed public server.
- **Passcode** — you don't enter one. The firmware calculates the correct APRS-IS
  passcode from **My Call** automatically using the standard algorithm, and logs in
  with `user <call> pass <code>`. If login to APRS-IS fails, double-check the callsign
  field for typos rather than looking for a passcode field — there isn't one.

## 3. Choose gateway direction

Two independent switches control which way traffic flows:

- **RF2INET** — packets heard on RF are gated to APRS-IS. This is the safe, almost
  always-wanted direction: it costs nothing on RF and helps everyone's coverage.
- **INET2RF** — packets from APRS-IS are transmitted on RF. This one **keys your
  transmitter** based on internet traffic you don't control the volume or timing of.
  Only enable it if you understand the responsibility — see
  [good neighbor practices](good-neighbor.md).

The firmware already includes loop protection so you don't have to reason about it
yourself:

- A packet already carrying an `RFONLY`, `TCPIP`, `qA*`, or `NOGATE` path element is
  never gated RF→internet — those markers mean "this already came from the internet"
  or "don't gate this."
- A packet gated internet→RF is stamped with `TCPIP*` and your callsign so it will not
  be picked up and gated back to the internet by this or any other well-behaved iGate,
  preventing a ping-pong loop.

## 4. Set an APRS-IS filter (do this before enabling INET2RF)

**APRS-IS Filter** takes a
[javAPRSFilter](http://www.aprs-is.net/javAPRSFilter.aspx) expression, e.g. `m/10` (the
default — everything within 10 km of your position) or `r/lat/lon/dist` for a fixed
radius elsewhere. This limits what your iGate even *receives* from APRS-IS — critical
if INET2RF is on, since it bounds what your radio can be asked to transmit. Without a
filter, an iGate would try to gate the entire APRS-IS firehose to RF.

## 5. Position and identity beacon (optional)

- **Beacon Enable**, position source (fixed or GNSS), **Position Interval** — same
  pattern as the tracker and digipeater guides. A fixed iGate typically beacons every
  10–30 minutes.
- **PHG** — use **Calculate PHG** to generate a standard Power-Height-Gain code from
  your transmitter power, antenna height and gain, so other operators can judge your
  effective coverage at a glance.
- **Object name** — leave blank for a normal callsign-based iGate. Setting it makes the
  iGate identify as a named object instead (and changes the APRS-IS login identity to
  match) — useful mainly for a multi-SSID station under one license.

## 6. Enable and apply

Check **iGate Enable**, click **Apply**, reboot from `/system` if needed.

## 7. Verify

- **`/dashboard`** — should show APRS-IS connection status once logged in.
- **RF2INET**: key up a test packet on RF (e.g. from a nearby tracker) and confirm it
  appears on [aprs.fi](https://aprs.fi/) within moments.
- **INET2RF** (if enabled): send a message to a station via aprs.fi and confirm your
  radio actually transmits it — but do this deliberately and sparingly, since every
  test here is a real transmission.

## Common issues

| Symptom | Likely cause |
| --- | --- |
| Never connects to APRS-IS | No internet uplink (check `/wireless`), wrong host/port, or a firewall blocking outbound port 14580 |
| Connects but nothing gates RF→INET | `RF2INET` not checked, or the station simply isn't hearing any RF traffic — check `/lastHeard` |
| Radio transmits constantly once INET2RF is on | Filter too broad or unset — tighten the APRS-IS filter before re-enabling |
| A packet you gated to RF gets re-gated back to the internet somewhere else | Should not happen if the receiving iGate is well-behaved — the `TCPIP*` marker this firmware adds is the standard signal to not re-gate |
