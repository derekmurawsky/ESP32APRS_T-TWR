# System (`/system`)

The catch-all page: clock/NTP, factory reset and reboot, HTTP auth, the four
user-definable path aliases, power/sleep, event logging, and OLED/display filtering.
Each section below is its own form with its own Apply/Save button.

## Time

| Field | What it does | Internal name |
| --- | --- | --- |
| Time Zone | Sets this station's UTC offset, in hours. Applied immediately, and affects every timestamp this station generates (packet timestamps, logs). | `timeZone` |
| NTP Host | The NTP server this station syncs its clock from over the internet. | `ntp_host` |
| Set Time | Manually sets the station's clock. Mainly useful before any network is reachable, since NTP will otherwise correct the clock automatically once online. | n/a (sets the RTC directly) |

## Reset and reboot

| Control | What it does |
| --- | --- |
| Reboot | Restarts the ESP32 immediately (`esp_restart()`), as if you power-cycled it. Also resets in-memory telemetry sequence counters, so a client tracking telemetry sequence numbers will see them restart from zero. |
| Factory Reset | Overwrites the *in-memory* configuration with firmware defaults. **This does not save to flash by itself.** If you reboot without also saving afterward, the previous saved configuration comes back on next boot. |
| Load Config | Re-reads the saved configuration file from flash into memory, discarding any unsaved changes you made in the web UI since the last save. |

## Web Authentication

| Field | What it does | Range | Default | Internal name |
| --- | --- | --- | --- | --- |
| Username | The username required to access any page on this web UI. | text, up to 32 chars | `admin` | `http_username` |
| Password | The password required alongside Username. | text, up to 63 chars | `admin` | `http_password` |

See [First configuration](../getting-started/first-config.md). Change this before
exposing the station to a network you don't fully trust; `admin`/`admin` is a
well-known default shipped with every board.

## Path aliases

Four freeform path strings, backing the `UserDefine 1` through `4` entries available
on every role's Path selector (see [Path aliases](index.md#path-aliases)). Typing a
value here doesn't do anything by itself; it only takes effect once some role's Path
field is set to the matching `UserDefine` entry.

| Field | Range | Internal name |
| --- | --- | --- |
| PATH_1 | up to 72 characters | maps to `UserDefine 1` (`path[0]`) |
| PATH_2 | up to 72 characters | maps to `UserDefine 2` (`path[1]`) |
| PATH_3 | up to 72 characters | maps to `UserDefine 3` (`path[2]`) |
| PATH_4 | up to 72 characters | maps to `UserDefine 4` (`path[3]`) |

!!! danger "PATH_3 writes to PATH_2's slot"
    The submit handler for this form has a copy-paste bug: the code path for `path3`
    writes into `config.path[1]` (PATH_2's slot) instead of `config.path[2]`. In
    practice this means editing **PATH_3** on this page actually overwrites whatever
    is in **PATH_2**, and there is currently no way to set PATH_3 to anything other
    than what PATH_2 was last set to. If `UserDefine 3` on a role's Path selector isn't
    behaving as expected, this is why. Set the value via PATH_2 instead, or treat
    PATH_3 as unavailable until this is fixed upstream.

## Power and sleep

Controls the ESP32's own power-saving behavior: reducing CPU speed, light sleep, or
deep sleep between activity, plus an optional GPIO for switching external peripheral
power on and off.

| Field | What it does | Range | Default | Internal name |
| --- | --- | --- | --- | --- |
| Enable | Turns power-saving behavior on or off. While off, the station runs at full speed continuously and never sleeps. | on/off | off | `pwr_en` |
| GPIO | An optional pin this station drives to switch external peripheral power on and off in step with its own sleep cycle (for example, cutting power to an external sensor or module while asleep). `-1` means no pin is used. | -1 to 50 | -1 (disabled) | `pwr_gpio` |
| Active level | Which logic level on the GPIO above corresponds to power being *on*. | LOW/HIGH | HIGH | `pwr_active` |
| Sleep Interval | How long, in seconds, the station stays asleep per cycle before waking to check activity again. | 0-9999 | 600 | `pwr_sleep_interval` |
| Standby Delay | How long, in seconds, the station must be idle (no web UI activity, no pending transmissions) before it's eligible to sleep at all. Also reused elsewhere in the firmware as a general "was the web UI touched recently" timer that most page handlers reset on every request, so actively browsing the web UI keeps the station awake. | 0-9999 | 300 | `pwr_stanby_delay` |
| Mode | Which power-saving strategy to use once idle: **A** reduces CPU clock speed and switches off the GPIO above; **B** uses the ESP32's light sleep, which also suspends WiFi and the GPIO above, waking on a timer or an external interrupt; **C** uses deep sleep, which powers down almost everything and requires a full reboot to wake, again on a timer or external interrupt. | `A` / `B` / `C` | `A` | `pwr_mode` |
| Event Activate (Mode C only) | Checkboxes for Telemetry, Status, Tracker, iGate, Digi, Query, and WiFi. See the warning below: as currently wired, these save correctly but have no effect on when deep sleep actually triggers. | checkboxes | none | `pwr_sleep_activate` |

!!! danger "Event Activate checkboxes are saved but never actually checked"
    These checkboxes write to `config.pwr_sleep_activate`, which is read back
    correctly to redraw the page and is saved to the configuration file, but nothing
    in the firmware's sleep logic ever reads that value. The actual deep-sleep
    decision (in `main.cpp`) checks a different, separate variable that starts at zero
    and is never set to anything else, meaning that check always passes. In practice
    this means Mode C will enter deep sleep whenever the station has been idle past
    Standby Delay with no pending transmissions, regardless of which Event Activate
    boxes are checked or unchecked. If you were relying on one of these checkboxes to
    keep the station awake for a specific kind of activity, it currently doesn't.

## Logging

Checkboxes selecting which subsystems write to the internal log buffer: Status,
Weather, Tracker, iGate, Digi. This controls the firmware's own diagnostic logging,
not what gets transmitted; it has no effect on APRS traffic. Off by default for all,
since logging costs flash wear and RAM for the buffer, so only enable what you're
actively debugging.

## OLED / Display

Controls what shows on the on-board OLED screen. This is purely a local display
setting; nothing here affects what gets transmitted, relayed, or gated.

| Field | What it does | Range | Default | Internal name |
| --- | --- | --- | --- | --- |
| OLED Enable | Turns the OLED screen on or off entirely. | on/off | on | `oled_enable` |
| Flip Display | Rotates the display 180 degrees, for boards mounted upside down. | on/off | off | `disp_flip` |
| TX popup | Shows a popup on the screen for outgoing packets. | on/off | on | `tx_display` |
| RX popup | Shows a popup on the screen for incoming packets. | on/off | on | `rx_display` |
| Brightness | The OLED's backlight/contrast level. | 0-255, step 25 | 250 | `disp_brightness` |
| Popup Delay | How long, in seconds, a TX/RX popup stays visible before the screen returns to its normal view. | 0-15 sec | 3 | `dispDelay` |
| OLED Timeout | How long, in seconds, with no activity before the screen blanks to save power. `0` disables the timeout, keeping the screen on indefinitely. | 0-600 sec, step 30 | 60 | `oled_timeout` |
| Show RF | Shows packets heard on RF in the display's activity feed. | on/off | on | `dispRF` |
| Show Internet | Shows packets received from APRS-IS in the display's activity feed. | on/off | off | `dispINET` |
| Distant filter | Hides packets from stations further than this many kilometers from your position, so the display only shows locally relevant traffic. `0` disables the distance filter, showing everything regardless of distance. | 0-9999 km | 0 | `filterDistant` |
| Packet type filter | Same nine checkboxes as elsewhere; see [Filter checkboxes and packet types](index.md#filter-checkboxes-and-packet-types) for what each means, and the same two verified gaps (Buoy has no effect, and saving this form removes Mic-E position packets from the display with no way to bring them back). This filter only controls what's *shown* on the OLED; it doesn't affect what's relayed or gated. | checkboxes | all checked except Telemetry | `dispFilter` |
