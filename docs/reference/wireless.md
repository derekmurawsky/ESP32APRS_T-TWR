# Wireless (`/wireless`)

WiFi access point, WiFi client (station) profiles, and Bluetooth: three independent
forms. See [First configuration](../getting-started/first-config.md) for the practical
walkthrough of joining the station to a network.

## WiFi Access Point

Controls the station's own WiFi network, the one you connect to directly to reach the
web UI before it has any other network configured.

| Field | What it does | Default | Internal name |
| --- | --- | --- | --- |
| Enable | Turns the station's own access point on or off. Disabling this without a working WiFi Client profile below can lock you out of the web UI entirely, since you'd have no way to reach it. | **on** | part of `wifi_mode` |
| SSID | The network name broadcast by this station's access point. | `ESP32APRS_TWR` | `wifi_ap_ssid` |
| Password | The password for this station's access point. | `aprsthnetwork` | `wifi_ap_pass` |

!!! warning "Change the default AP password"
    `aprsthnetwork` is the factory default for every board running this firmware.
    Anyone who knows this default can join this station's AP and reach its web UI,
    where they could see your callsign, change your RF settings, or read your
    APRS-IS credentials if you've set up an iGate.

## WiFi Client

Five independent station profiles (slots 0-4), letting this station join up to five
different WiFi networks, trying each in order until one connects. Having the station
join your normal home or field network, in addition to running its own AP, means you
can reach it from your regular WiFi instead of having to switch your phone or laptop
onto the station's isolated AP every time.

Each slot has the same template:

| Field | What it does | Default | Internal name |
| --- | --- | --- | --- |
| Enable | Turns this station profile on or off. Only slot 0 is enabled by default. | slot 0 on, slots 1-4 off | `wifi_sta[n].enable` |
| SSID | The network name this profile tries to join. | slot 0: `APRSTH` | `wifi_sta[n].wifi_ssid` |
| Password | The password for that network. | slot 0: `aprsthnetwork` | `wifi_sta[n].wifi_pass` |

Plus one field shared by all five profiles:

| Field | What it does | Range | Default | Internal name |
| --- | --- | --- | --- | --- |
| WiFi TX Power | The station's WiFi transmit power. Lower reduces WiFi range and radio self-heating; there's rarely a reason to change this on a station that already has adequate WiFi range to reach its network. | ESP-IDF `wifi_power_t` steps | 44 (about 11 dBm) | `wifi_power` |

## Bluetooth

Presents the firmware as a Bluetooth Low Energy KISS/TNC2 endpoint, for connecting a
phone app like [APRSdroid](https://na7q.com/aprsdroid-osm/) directly to this station
over Bluetooth instead of (or in addition to) WiFi.

| Field | What it does | Range | Default | Internal name |
| --- | --- | --- | --- | --- |
| BT Master | Turns Bluetooth on or off. | on/off | off | `bt_master` |
| Device Name | The name this station advertises over Bluetooth, shown when a phone or client scans for devices. | text | `ESP32APRS_TWR` | `bt_name` |
| Service UUID | The BLE GATT service UUID a client connects to. | text | Nordic UART-style GATT UUID | `bt_uuid` |
| RX Characteristic UUID | The BLE characteristic this station receives data on. | text | n/a | `bt_uuid_rx` |
| TX Characteristic UUID | The BLE characteristic this station sends data on. | text | n/a | `bt_uuid_tx` |
| Mode | Which protocol the Bluetooth connection speaks. `KISS` is what APRSdroid and similar apps expect for a KISS TNC connection; `TNC2RAW` sends human-readable TNC2-format text instead. | `None` / `TNC2RAW` / `KISS` | `TNC2RAW` | `bt_mode` |
| PIN | The numeric PIN required to pair with this station over Bluetooth. | number | 123456 | `bt_pin` |

The default UUIDs already match what APRSdroid's KISS/TNC2 BLE mode expects, so you
typically don't need to change Service/RX/TX UUID unless you're building a custom BLE
client against this firmware.
