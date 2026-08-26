# Wireless (`/wireless`)

WiFi access point, WiFi client (station) profiles, and Bluetooth: three independent
forms. See [First configuration](../getting-started/first-config.md) for the practical
walkthrough of joining the station to a network.

## WiFi Access Point

| Field | Type | Default | Notes |
| --- | --- | --- | --- |
| Enable | checkbox | **on** | The board always ships reachable via its own AP. |
| SSID | text | `ESP32APRS_TWR` | |
| Password | text | `aprsthnetwork` | Change this. It's a well-known default shipped with every board. |

Enabling or disabling this sets or clears the `WIFI_AP_FIX` bit in `wifi_mode`, which
is a bitmask, so AP and Client can both be on at once (the factory-default
`WIFI_AP_STA_FIX` mode).

## WiFi Client

Five independent station profiles (slots 0-4), each:

| Field | Type | Notes |
| --- | --- | --- |
| Enable | checkbox | Only slot 0 is enabled by default. |
| SSID | text | Slot 0 defaults to `APRSTH`. |
| Password | text | Slot 0 defaults to `aprsthnetwork`. |

Plus one shared field:

| Field | Type | Range | Default | Notes |
| --- | --- | --- | --- | --- |
| WiFi TX Power | select | ESP-IDF `wifi_power_t` steps | 44 (about 11 dBm) | Applied via `WiFi.setTxPower()`. Lower reduces range and self-heating; there's rarely a reason to change this on a station that already has adequate WiFi range. |

Enabling any client profile sets `WIFI_STA_FIX` in `wifi_mode`. The firmware tries each
enabled profile in order and joins whichever it can reach.

## Bluetooth

| Field | Type | Range | Default | Notes |
| --- | --- | --- | --- | --- |
| BT Master | checkbox | on/off | off | |
| Device Name | text | n/a | `ESP32APRS_TWR` | Advertised BLE name. |
| Service UUID | text | n/a | Nordic UART-style GATT UUID | |
| RX Characteristic UUID | text | n/a | n/a | |
| TX Characteristic UUID | text | n/a | n/a | |
| Mode | select | `None` / `TNC2RAW` / `KISS` | `TNC2RAW` (index 1) | Which protocol the BLE UART speaks. `KISS` is what [APRSdroid](https://na7q.com/aprsdroid-osm/) and similar apps expect for a KISS TNC connection. |
| PIN | number | n/a | 123456 | BLE pairing PIN. |

The default UUIDs are GATT-compatible with APRSdroid's KISS/TNC2 BLE mode out of the
box, so you typically don't need to change them unless you're building a custom BLE
client against this firmware.
