# Flashing the firmware

The project builds with **PlatformIO** only — there is no Arduino IDE `.ino` sketch
path. `platformio.ini` pins an exact toolchain release, so PlatformIO reproduces the
same build for everyone instead of whatever ESP32 core happens to be installed locally.

## 1. Clone and open the project

```bash
git clone https://github.com/derekmurawsky/ESP32APRS_T-TWR.git
code ESP32APRS_T-TWR
```

Opening the folder in VS Code with the PlatformIO extension installed triggers an
automatic project load — watch the PlatformIO status bar at the bottom of the window
for "PlatformIO: Home" to appear, which means it has recognized `platformio.ini`.

## 2. Let PlatformIO fetch dependencies

The first build downloads:

- the pinned `pioarduino` ESP32 platform release,
- every library in `lib_deps` (Adafruit SSD1306, TinyGPSPlus, ArduinoJson, NimBLE,
  the WireGuard client, sensor libraries, and more).

This can take several minutes on a fresh clone and needs internet access. Subsequent
builds are cached and fast.

## 3. Connect the board

Plug the T-TWR Plus into USB-C with a **data-capable** cable. It enumerates as a USB
CDC serial port. On Windows, confirm it shows up in Device Manager under "Ports"; on
Linux it typically appears as `/dev/ttyACM0` (you may need to be in the `dialout`
group).

## 4. Build and upload

The only build environment is `esp32s3-twrplus`, defined in `platformio.ini`. In VS
Code, use the PlatformIO sidebar (the alien-head icon) → **esp32s3-twrplus** → **Upload**,
or from the terminal:

```bash
pio run -e esp32s3-twrplus -t upload
```

`upload_protocol = esptool` in `platformio.ini` means PlatformIO uses `esptool.py`
directly — you do not need to hold a boot button; the CDC bridge on the T-TWR Plus
handles reset-to-bootloader itself.

## 5. Watch it boot

Open a serial monitor at **115200 baud**:

```bash
pio device monitor
```

`monitor_filters = esp32_exception_decoder` in `platformio.ini` means any crash
backtrace printed to the console is automatically symbolicated back to file/line — keep
the monitor open when diagnosing a reboot.

On first boot with no saved configuration, the firmware writes its built-in defaults to
LittleFS and starts. You should see the OLED display come up and log lines describing
WiFi and RF initialization.

## Rebuilding after a firmware update

`git pull` and re-run the upload step. PlatformIO only recompiles what changed. If a
library version changes in `platformio.ini`, PlatformIO fetches the new version
automatically on the next build.

## Next

[First configuration](first-config.md) — reach the web UI and get the station talking.
