# Before you start

## An amateur radio licence

ESP32APRS drives a real transmitter into a real antenna on amateur bands. You need a
valid amateur radio licence and a callsign from your national authority before you key
it up. The firmware ships with the callsign `NOCALL` in every role specifically so that
an unconfigured board cannot put a plausible-looking station on the air.

You are responsible for:

- **Transmitting only within your licence privileges** — power, bands, modes.
- **Using your own callsign**, with an SSID that identifies the station type.
- **Following your national and regional band plan.** The APRS frequency differs by
  region — 144.390 MHz in North America, 144.800 MHz across most of Europe,
  145.175 MHz in Australia, 144.640 MHz in Japan. The firmware's factory default is
  **144.390 MHz**, so if you are not in North America you must change it before
  enabling transmit.
- **Identifying your station** as your licence requires.

## An APRS-IS passcode (iGate only)

If you plan to run an iGate, you need an APRS-IS passcode. It is derived from your
callsign and issued free to licensed operators — it is an anti-accident check, not a
security credential. Trackers and digipeaters that never touch the internet do not need
one.

## Hardware you need

| Item | Notes |
| --- | --- |
| LILYGO T-TWR Plus **V2.0** | The supported board. No hardware modification required. |
| USB-C cable | Data-capable, not charge-only. The board enumerates as a USB CDC serial port. |
| Antenna for your band | SMA. **Never transmit without one.** |
| 18650 Li-ion cell | Optional but recommended; the board has a holder and charger. |

The SA868 module comes in VHF, UHF and 350 MHz variants. Check which one your board has
before setting frequencies — see [Hardware](hardware.md).

!!! danger "Fit a band-pass filter for a permanent station"
    The T-TWR Plus emits significant harmonics. For a portable tracker this is usually
    tolerable; for a digipeater or iGate running unattended on a mast, put a band-pass
    filter between the radio and the antenna. Radiating harmonics outside your
    allocation is a licence violation in most jurisdictions.

## Software you need

- **[Visual Studio Code](https://code.visualstudio.com/)** with the
  **[PlatformIO IDE](https://platformio.org/install/ide?install=vscode)** extension.
  PlatformIO downloads the ESP32-S3 toolchain and every library dependency itself; you
  do not install them separately.
- **Git**, to clone this repository.

Nothing else. There is no Arduino IDE path — the project is PlatformIO-only, and its
`platformio.ini` pins an exact platform release.

## What you do not need

- No soldering or board modification.
- No external TNC — the modem is in software.
- No GPS module — the T-TWR Plus has one on board.

## Next

Read [Hardware](hardware.md) to identify your board's radio variant, then
[Flashing the firmware](flashing.md).
