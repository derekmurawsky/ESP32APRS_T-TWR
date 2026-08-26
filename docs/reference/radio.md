# Radio (`/radio`)

Controls the RF module itself (frequency, tone squelch, power, volume) and the
AFSK/TNC modem parameters. This page has two independent forms (RF module and
AFSK/TNC); each has its own Apply button and its own POST target.

See also [Modules → RF module (GPIO wiring and ADC)](modules.md#rf-module-gpio-wiring-and-adc)
for the GPIO pins and ADC calibration behind this module. Those are hardware-level
settings you normally never touch on a stock T-TWR Plus.

## RF Analog Module

| Field | What it does | Range / options | Default | Internal name |
| --- | --- | --- | --- | --- |
| Enable | Turns the RF module's transmitter and receiver on or off entirely. While off, nothing transmits, no matter what any role above has enabled. | on/off | off | `rf_en` |
| Module Type | Which RF module variant is physically fitted to your board. See [Hardware](../getting-started/hardware.md) to identify yours. Changing this also changes the valid TX/RX frequency range enforced by this page. | 10 variants (SA868 VHF/UHF/350, SR-1WV/1WU/1W350, SR-2WVS/2WUS, and 2 more) | SA868 VHF | `rf_type` |
| TX Frequency | The frequency this station transmits on. | Depends on Module Type: 134-174 MHz for SA868 VHF, 400-470 MHz for SA868 UHF, 320-400 MHz for SA868 350 | 144.3900 MHz | `freq_tx` |
| RX Frequency | The frequency this station listens on. Set equal to TX Frequency for simplex operation, the normal case for APRS. | Same range as TX Frequency | 144.3900 MHz | `freq_rx` |
| TX CTCSS | A sub-audible tone transmitted alongside your signal, for accessing a repeater or tone-gated system that requires one. Rare for direct APRS use; usually left off. | 0.0 (off) or one of 38 standard CTCSS tones | 0.0 (off) | `tone_tx` |
| RX CTCSS | A tone squelch: audio only opens when this specific tone is present on the received signal, filtering out other traffic sharing the frequency without that tone. Leave off unless you specifically need this. | 0.0 (off) or one of 38 standard CTCSS tones | 0.0 (off) | `tone_rx` |
| Narrow/Wide | The channel bandwidth. Must match what your local APRS convention uses; a mismatch between this station and others on frequency causes distorted or unreadable audio in both directions. | 12.5 kHz / 25.0 kHz | 12.5 kHz | `band` |
| TX Power | The transmit power level. The SA868 family only has two fixed levels; there's no continuous power adjustment. | HIGH / LOW | LOW | `rf_power` |
| Volume | The RX audio level fed from the RF module into the software modem, not a listener volume control. Too low can cause missed packets from weak decode; too high can clip the audio and also cause decode failures. | 1-8 | 6 | `volume` |
| SQL Level | The RF module's own hardware squelch threshold. Higher opens the receiver on weaker signals, letting more noise through between packets; lower requires a stronger signal before the receiver opens at all. | 0-8 | 1 | `sql_level` |

## AFSK/TNC Configuration

| Field | What it does | Range / options | Default | Internal name |
| --- | --- | --- | --- | --- |
| Modem Type | Which AFSK modem the software TNC uses to encode and decode packets. `AFSK_1200` (1200 baud, Bell 202 tones) is standard VHF APRS. Only change this for HF packet (`AFSK_300`, Bell 103 tones) or a legacy V.23 network. | `AFSK_300` / `AFSK_1200` / `AFSK_1200v23` | `AFSK_1200` | `modem_type` |
| FX.25 Mode | Whether this station adds Reed-Solomon forward error correction (FX.25) to outgoing packets, compatible with Direwolf and UZ7HO Soundmodem. `RX` decodes FX.25 if heard but transmits plain AX.25. `RX+TX` also transmits FX.25-wrapped frames; a plain AX.25-only receiver can typically still decode these, since the AX.25 payload is intact inside the FX.25 wrapper. | `NONE` / `RX` / `RX+TX` | `RX+TX` | `fx25_mode` |
| Deemphasis Audio | Applies a de-emphasis filter to received audio before decoding, compensating for a transmitting station's pre-emphasis. Leave off unless you're seeing decode problems specifically traceable to audio equalization. | on/off | off | `audio_lpf` |
| TX Time Slot | How long, in milliseconds, the channel must be quiet before this station transmits, with some random jitter added on top each time. This is collision avoidance: it stops this station from keying up the instant it has something to send, on top of another station already transmitting. Raising it makes this station more polite on a busy channel at the cost of slightly slower response. | 200-99999 ms, step 100 | 2000 ms | `tx_timeslot` |
| Preamble | How long, in milliseconds, this station sends its AFSK preamble (sync flags) before each packet's actual data. Longer helps a marginal receiver's modem lock onto the signal in time, but costs airtime on every single packet, so don't raise this speculatively. | 100-1000 ms in 100 ms steps | 300 ms | `preamble` |

!!! note "A fourth modem type and an audio filter exist in the firmware but aren't reachable here"
    `include/main.h` defines a fourth modem, `GFSK9600` (G3RUH), but the Modem Type
    dropdown's rendering loop only offers the first three options, so it can't be
    selected from the web UI. Separately, the form handler for this page still
    accepts an `HPF` field and would set an audio high-pass filter if it received
    one, but the corresponding checkbox is commented out in the current UI, so
    there's currently no way to enable it either.

!!! note "TX/RX offset fields exist in the config but aren't exposed here"
    The `Configuration` struct has `offset_tx` and `offset_rx` fields (for a
    repeater-style transmit/receive frequency offset), and this page's POST handler
    accepts them, but there's no corresponding input in the rendered form. If your
    operation needs an actual repeater offset, as opposed to simplex, there is
    currently no way to set one through `/radio`.
