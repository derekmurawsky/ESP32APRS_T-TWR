# ESP32APRS for the LILYGO T-TWR Plus

ESP32APRS turns a **LILYGO T-TWR Plus V2.0** into a self-contained APRS station. The
board already carries an ESP32-S3, an SA868 VHF/UHF transceiver, a GNSS receiver, an
OLED display and a rotary encoder, so no hardware modification is required — the
firmware supplies the modem, the protocol stack and a web configuration interface.

!!! warning "You need an amateur radio licence"
    This firmware keys a transmitter on amateur bands. Operating it requires a valid
    amateur radio licence and a callsign issued by your national authority, and you are
    responsible for staying inside your licence privileges and local band plan.

## What it can do

The station runs several APRS roles **at the same time**, each with its own callsign,
SSID and path:

| Role | What it does |
| --- | --- |
| **Tracker** | Beacons your position from GNSS or a fixed location, with smart beaconing |
| **Digipeater** | Repeats received packets back onto RF according to the WIDEn-N path |
| **iGate** | Bridges packets between RF and the APRS-IS internet network, both directions |
| **Weather** | Publishes readings from attached sensors as APRS weather reports |
| **Telemetry** | Publishes two independent telemetry streams with parameters and equations |
| **KISS TNC** | Presents a KISS/TNC2 interface over Bluetooth LE or serial for host software |

Underneath sits a software modem (1200 Bd AFSK Bell 202, 300 Bd Bell 103, 1200 Bd
V.23), an AX.25 coder/decoder and FX.25 forward error correction compatible with
Direwolf and UZ7HO Soundmodem.

## Where to start

Documentation is being built out against
[issue #4](https://github.com/derekmurawsky/ESP32APRS_T-TWR/issues/4). Sections appear
in the navigation as they land:

- **Getting started** — what you need, flashing the board, and reaching the web UI
- **Guides** — end-to-end walkthroughs for tracker, digipeater and iGate
- **Configuration reference** — every setting on every web page, with units and defaults
- **Developer** — architecture, task model, RX/TX pipelines and build instructions

## Building this site locally

```bash
python -m venv .venv && .venv/Scripts/activate
pip install -r docs/requirements.txt
mkdocs serve
```

Then open <http://127.0.0.1:8000>. On macOS or Linux use `source .venv/bin/activate`
instead. `mkdocs build --strict` produces the static site in `site/` and fails on
broken internal links.

## Credits

ESP32APRS was created by **HS5TQA/Atten**
([github.com/nakhonthai](https://github.com/nakhonthai)). The multi-modem implementation
derives from [vp-digi](https://github.com/sq8vps/vp-digi) by SQ8VPS. This repository is
a fork tracking fixes and documentation.
