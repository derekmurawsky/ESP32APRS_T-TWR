# System (`/system`)

The catch-all page: clock/NTP, factory reset and reboot, HTTP auth, the four
user-definable path aliases, power/sleep, event logging, and OLED/display filtering.
Each section below is its own form with its own Apply/Save button.

## Time

| Field | Type | Notes |
| --- | --- | --- |
| Time Zone | select | UTC offset in hours, applied immediately via `configTime()`. |
| NTP Host | text | Default `ntp.dprns.com`. |
| Set Time | text (datetime) | Manually sets the RTC; mainly useful with no network reachable yet. |

## Reset and reboot

| Control | Effect |
| --- | --- |
| Reboot | `esp_restart()`. Also resets in-memory telemetry sequence counters. |
| Factory Reset | Calls `defaultConfig()`, overwriting the in-memory configuration with firmware defaults. **Does not itself commit to flash.** Combine with a save if you want the reset to survive a reboot. |
| Load Config | Reloads `/default.cfg` from LittleFS into the in-memory configuration, discarding any unsaved in-memory changes. |

## Web Authentication

| Field | Type | Range | Default |
| --- | --- | --- | --- |
| Username | text | up to 32 chars | `admin` |
| Password | password | up to 63 chars | `admin` |

See [First configuration](../getting-started/first-config.md). Change this before
exposing the station to a network you don't fully trust.

## Path aliases

Four freeform path strings backing the `UserDefine 1` through `4` entries available on
every role's Path selector (see
[Reference conventions](index.md#conventions-used-on-every-page)):

| Field | Maxlength | Maps to |
| --- | --- | --- |
| PATH_1 | 72 | `UserDefine 1` |
| PATH_2 | 72 | `UserDefine 2` |
| PATH_3 | 72 | `UserDefine 3` |
| PATH_4 | 72 | `UserDefine 4` |

!!! danger "PATH_3 writes to PATH_2's slot"
    The submit handler for this form has a copy-paste bug: the code path for `path3`
    writes into `config.path[1]` (PATH_2's slot) instead of `config.path[2]`. In
    practice this means editing **PATH_3** on this page actually overwrites whatever
    is in **PATH_2**, and there is currently no way to set PATH_3 to anything other
    than what PATH_2 was last set to. If `UserDefine 3` on a role's Path selector isn't
    behaving as expected, this is why. Set the value via PATH_2 instead, or treat
    PATH_3 as unavailable until this is fixed upstream.

## Power and sleep

| Field | Type | Range | Default | Notes |
| --- | --- | --- | --- | --- |
| Enable | checkbox | on/off | off | Master enable for the sleep/power-saving feature. |
| Active level | radio | LOW/HIGH | HIGH (`rf_pwr_active`) | Polarity of the power-control GPIO. |
| GPIO | number | -1 to 50 | 38 | Power-control pin; -1 disables. |
| Sleep Interval | number, seconds | 0-9999 | 600 | How long the device sleeps per cycle. |
| Standby Delay | number, seconds | 0-9999 | 300 | Idle time before entering standby. Also used elsewhere as a general "was the web UI touched recently" timer (`StandByTick`) that most page handlers reset on every request. |
| Mode | select | `A` / `B` / `C` | n/a | **A** = Reduce Speed (RF power off), **B** = Light Sleep (WiFi + RF power off), **C** = Deep Sleep (everything off). |
| Event Activate (Mode C only) | checkboxes | Telemetry / Status / Tracker / iGate / Digi / Query / WiFi | none | Which activity types are allowed to wake the device from deep sleep. |

## Logging

Checkboxes selecting which subsystems write to the internal log buffer: Status,
Weather, Tracker, iGate, Digi. Off by default for all. Logging isn't free (it costs
flash wear and RAM for the buffer), so only enable what you're actively debugging.

## OLED / Display

| Field | Type | Range | Default | Notes |
| --- | --- | --- | --- | --- |
| OLED Enable | checkbox | on/off | on | |
| Flip Display | checkbox | on/off | off | Rotates the OLED 180 degrees for boards mounted upside down. |
| TX popup | checkbox | on/off | on | Show a popup for outgoing packets. |
| RX popup | checkbox | on/off | on | Show a popup for incoming packets. |
| Brightness | select | 0-255, step 25 | 250 | |
| Popup Delay | select | 0-15 sec | 3 | How long a TX/RX popup stays on screen. |
| OLED Timeout | select | 0-600 sec, step 30 | 60 | Screen blanks after this long with no activity; `0` disables timeout. |
| Show RF | checkbox | on/off | on (`dispRF`) | Show packets heard on RF. |
| Show Internet | checkbox | on/off | off (`dispINET`) | Show packets from APRS-IS. |
| Distant filter | number, km | 0-9999 | 0 | Hide packets further than this from your position; `0` disables the distance filter. |
| Packet type filter | checkboxes | Message/Telemetry/Status/Weather/Object/Item/Query/Buoy/Position | all checked except Telemetry | Same `FILTER_*` bits as elsewhere, restricted here to what's *shown* on the OLED. This does not affect what's relayed or gated, only what's displayed. |
