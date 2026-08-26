# Operational endpoints

Routes that don't hold configuration — monitoring, file management, and utility pages.
Listed here for completeness since the issue this reference answers asked for every
web route to be documented, not just the ones with settings.

| Route | Purpose |
| --- | --- |
| `/` | Landing page — login gate and main dashboard shell. |
| `/dashboard` | Live view of recent RX/TX packet activity. |
| `/lastHeard` | Table of most recently heard stations. |
| `/sidebarInfo`, `/sysinfo` | Live status fragments (uptime, battery voltage, WiFi/GNSS/BLE state) polled by the UI to populate the sidebar and status bar. |
| `/realtime` | GNSS/audio live data via WebSocket, used by `/gnss` and `/tnc2` below. |
| `/gnss` | Live GNSS monitor — position, speed, course, HDOP, satellite count, and a raw NMEA terminal. Read-only; GNSS *configuration* (enable, port, AT command, TCP host/port) lives on [Modules](modules.md#gnss). |
| `/tnc2` | Live RX audio level (VU meter) and a raw packet terminal over WebSocket. Despite the name, this is a monitor, not a KISS/TNC2 send console — the send-a-test-packet controls exist in the code but are currently disabled. |
| `/symbol` | The APRS symbol picker popup used by every role's Symbol field — a clickable icon grid, not a standalone settings page. |
| `/about` | Firmware version and credits. |
| `/storage` | LittleFS file browser: total/used space, file listing with download and delete links. Visiting this page briefly disables the ADC/DAC modem front-end to avoid contention with flash access. |
| `/download`, `/delete` | Fetch or remove one file from LittleFS (linked from `/storage`, not typically visited directly). |
| `/format` | **Erases the entire LittleFS filesystem**, including the saved configuration — this is a destructive, unconfirmed action once submitted. |
| `/default` | Resets the in-memory configuration to firmware defaults (same as System → Factory Reset) without a confirmation page. |
| `/logout` | Clears the HTTP basic auth session by returning `401`, forcing the browser to re-prompt for credentials. |
| `/style.css`, `/jquery-3.7.1.js` | Static assets served from firmware flash, not from an external CDN — the UI works with no internet access. |
