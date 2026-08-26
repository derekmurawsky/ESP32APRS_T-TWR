# First configuration

## Connect to the station's WiFi

Out of the box the firmware starts in **AP+STA** mode (`WIFI_AP_STA_FIX`): it always
runs its own access point, and it also tries to join a WiFi network you configure
later. On a factory-default board there is no station network configured yet, so just
join the access point:

| Setting | Default |
| --- | --- |
| SSID | `ESP32APRS_TWR` |
| Password | `aprsthnetwork` |
| Station IP | `192.168.4.1` |

Connect a phone or laptop to that network, then browse to **`http://192.168.4.1`**.

## Log in

The web UI is protected by HTTP basic authentication:

| Setting | Default |
| --- | --- |
| Username | `admin` |
| Password | `admin` |

!!! warning "Change the default password"
    The web UI controls your callsign, RF transmit settings, and (if you enable an
    iGate) your APRS-IS passcode. Change `admin`/`admin` on the `/system` page before
    exposing the station to any network you don't fully trust — including the default
    AP, since its password is also a well-known default.

## Join your own WiFi (optional but recommended)

If you want the station reachable from your normal home/field network instead of its
own isolated AP, go to `/wireless` and add your network's SSID and password to one of
the five station-mode slots. The board will then also try to associate with your
network while still running its own AP, so you don't lock yourself out if the
credentials are wrong.

## Set your callsign and basic identity

Every role (tracker, digipeater, iGate, weather, telemetry) has its **own** callsign
and SSID field, because you can run several roles simultaneously and APRS expects each
to identify distinctly (e.g. `N0CALL-9` for a tracker vs `N0CALL-2` for a digipeater).
There is no single global "my callsign" field — set it separately on each role's page
(`/tracker`, `/digi`, `/igate`, `/wx`) as you enable that role.

## Set your RF frequency and module type

On `/radio`:

1. Set **RF Type** to match the SA868/SR module actually fitted to your board (see
   [Hardware](hardware.md)).
2. Set **TX/RX Frequency** to your region's APRS frequency. The factory default,
   **144.390 MHz**, is the North American APRS frequency — everywhere else you must
   change this before transmitting. The page enforces the valid range for whichever RF
   Type you selected, so an out-of-band frequency simply won't be accepted.
3. Leave the module disabled (`RF Enable` off) until you've confirmed your frequency —
   the firmware will happily key up as soon as a role tries to transmit.

## Save and reboot

Each page has its own **Apply** button; most settings take effect after a reboot from
`/system`. The OLED display and serial monitor both confirm which roles are active on
boot.

## What's next

You now have a station reachable over WiFi with an identity and a legal frequency, but
every role (tracker, digipeater, iGate) is still **disabled** — `defaultConfig()` ships
with `trk_en`, `digi_en`, `igate_en` all `false` so a freshly flashed board never
transmits by accident. Pick a walkthrough:

- [Set up a tracker](../guides/tracker.md)
- [Set up a digipeater](../guides/digipeater.md)
- [Set up an iGate](../guides/igate.md)
