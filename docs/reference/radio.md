# Radio (`/radio`)

Controls the RF module itself (frequency, tone squelch, power, volume) and the
AFSK/TNC modem parameters. This page has two independent forms (RF module and
AFSK/TNC); each has its own Apply button and its own POST target.

See also [Modules → RF module (GPIO wiring and ADC)](modules.md#rf-module-gpio-wiring-and-adc)
for the GPIO pins and ADC calibration behind this module. Those are hardware-level
settings you normally never touch on a stock T-TWR Plus.

## RF Analog Module

| Field | Type | Range / options | Default | Notes |
| --- | --- | --- | --- | --- |
| Enable | checkbox | on/off | off | Master transmit/receive enable for the RF module. Nothing transmits while this is off, regardless of what any role has enabled. |
| Module Type | select | 10 variants (SA868 VHF/UHF/350, SR-1WV/1WU/1W350, SR-2WVS/2WUS, and 2 more) | SA868 VHF | See [Hardware](../getting-started/hardware.md) to identify yours. Changing this also changes the valid TX/RX frequency range, enforced live in the page's JavaScript. |
| TX Frequency | number | Depends on Module Type: 134-174 MHz for SA868 VHF, 400-470 MHz for SA868 UHF, 320-400 MHz for SA868 350 | 144.3900 MHz | 4 decimal places, 0.0001 MHz (100 Hz) step. |
| RX Frequency | number | Same range as TX Frequency | 144.3900 MHz | Equal to TX Frequency for simplex operation (the normal APRS case). |
| TX CTCSS | select | 0.0 (off) or one of 38 standard CTCSS tones | 0.0 (off) | Sub-audible tone transmitted, for accessing a repeater or tone-gated system. Rare for APRS; usually left off. |
| RX CTCSS | select | 0.0 (off) or one of 38 standard CTCSS tones | 0.0 (off) | Tone squelch, only opening audio when this tone is present. Leave off unless you specifically need to reject other traffic sharing the frequency. |
| Narrow/Wide | select | 12.5 kHz / 25.0 kHz | 12.5 kHz | Channel bandwidth. Must match what your local APRS convention uses; mismatched bandwidth causes distorted or unreadable audio in both directions. |
| TX Power | select | HIGH / LOW | LOW | The SA868 family's only two power levels; there's no continuous power control. |
| Volume | range slider | 1-8 | 6 | RX audio output level fed to the modem, not a listener volume. It affects decode quality: too low can miss packets, too high can clip. |
| SQL Level | range slider | 0-8 | 1 | Hardware squelch threshold on the RF module. Higher opens on weaker signals (more noise let through); lower requires a stronger signal to open. |

## AFSK/TNC Configuration

| Field | Type | Range / options | Default | Notes |
| --- | --- | --- | --- | --- |
| Modem Type | select | `AFSK_300` / `AFSK_1200` / `AFSK_1200v23` | `AFSK_1200` | 1200 Bd Bell 202 is standard VHF APRS. Only change this for HF packet (`AFSK_300`, Bell 103) or a legacy V.23 network. A fourth firmware-level modem, `GFSK9600` (G3RUH), exists in `include/main.h`, but the dropdown loop only offers the first three options, so it isn't selectable from the web UI. |
| FX.25 Mode | select | `NONE` / `RX` / `RX+TX` | `RX+TX` | FX.25 adds Reed-Solomon forward error correction on top of AX.25, compatible with Direwolf and UZ7HO Soundmodem. `RX` decodes FX.25 if heard but transmits plain AX.25. `RX+TX` also transmits FX.25-wrapped frames, which a plain AX.25-only receiver can typically still decode, since the AX.25 payload is intact inside the FX.25 wrapper. |
| Deemphasis Audio | checkbox | on/off | off | Applies a low-pass de-emphasis filter (1 Hz to 2.5 kHz) to received audio. |
| TX Time Slot | number | 200-99999 ms, step 100 | 2000 ms | Transmit slot/dwell timing used by the TX scheduler across roles sharing the radio. |
| Preamble | select | 100-1000 ms in 100 ms steps | 300 ms | AFSK preamble (flag bytes) length sent before each packet. Longer helps marginal receivers sync but costs airtime, so don't raise this speculatively. |

!!! note "Audio HPF exists in the backend but not on the page"
    The form handler for this page still accepts an `HPF` field and would set
    `config.audio_hpf` if it received one, but the corresponding checkbox is commented
    out in the current UI. There is no way to enable the audio high-pass filter from
    the web UI at the time of writing.

!!! note "TX/RX offset fields exist in config but aren't exposed here"
    `config.offset_tx` and `config.offset_rx` (repeater shift, in the `Configuration`
    struct) are accepted by this page's POST handler but have no corresponding input
    field in the rendered form. There's currently no way to set a repeater offset from
    the web UI. If your operation needs an actual transmit/receive offset (as opposed
    to simplex), it isn't reachable through `/radio` today.
