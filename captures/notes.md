# Capture Notes

Per-capture log. One section per visit. Keep pcap files **local only** (listed in `.gitignore`). Only redacted screenshots and aggregate notes go in this public repo.

---

## Hardware and Environment

- **Primary laptop:** _model, OS and version_
- **Wi-Fi adapter used for monitor-mode capture:** _vendor, model, chipset, driver version_
- **Monitor mode verification:** _command output confirming monitor mode works, e.g. `iw dev` showing type monitor, or an airmon-ng-style tool_
- **Wireshark version:** _4.x build_
- **Bluetooth scanner app:** _nRF Connect / LightBlue / OS built-in, version_

---

## Visit LA-V1

- **Location code:** A
- **Location description:** _e.g. Terrell Library main floor, east side table_
- **Date:** _YYYY-MM-DD_
- **Time window:** _HH:MM-HH:MM_
- **Duration:** _minutes_
- **Crowd level:** low / medium / high
- **Weather and RF environment notes:** _any microwaves, construction, heavy cellular use, etc._
- **Channels swept:** _e.g. 2.4 GHz 1/6/11, 5 GHz 36/149_
- **Primary capture channel:** _e.g. 6 (busiest 2.4 GHz)_
- **Capture duration on primary channel:** _e.g. 8 min_
- **Did I join any network:** _none / SSID name_
- **Filename of pcap (local only):** _e.g. captures/la-v1-ch6-20260418.pcapng_
- **Screenshots taken:**
  - `captures/screenshots/la-v1-ssid-list.png` — OS-level view of visible SSIDs (redact BSSIDs before committing)
  - `captures/screenshots/la-v1-beacon-dissection.png` — Wireshark dissection of a single beacon showing RSN IE
  - `captures/screenshots/la-v1-probe-req-counts.png` — Statistics > Conversations > Wi-Fi view
- **Issues encountered:** _e.g. adapter dropped out of monitor mode once; restarted tshark_
- **Observations worth flagging:** _free text, anything that stood out_

---

## Visit LA-V2

- **Location code:** A
- **Location description:**
- **Date:**
- **Time window:**
- **Duration:**
- **Crowd level:**
- **Weather and RF environment notes:**
- **Channels swept:**
- **Primary capture channel:**
- **Capture duration on primary channel:**
- **Did I join any network:**
- **Filename of pcap (local only):**
- **Screenshots taken:**
- **Issues encountered:**
- **Observations worth flagging:**

---

## Visit LB-V1

- **Location code:** B
- **Location description:**
- **Date:**
- **Time window:**
- **Duration:**
- **Crowd level:**
- **Weather and RF environment notes:**
- **Channels swept:**
- **Primary capture channel:**
- **Capture duration on primary channel:**
- **Did I join any network:**
- **Filename of pcap (local only):**
- **Screenshots taken:**
- **Issues encountered:**
- **Observations worth flagging:**

---

## Visit LB-V2

- **Location code:** B
- **Location description:**
- **Date:**
- **Time window:**
- **Duration:**
- **Crowd level:**
- **Weather and RF environment notes:**
- **Channels swept:**
- **Primary capture channel:**
- **Capture duration on primary channel:**
- **Did I join any network:**
- **Filename of pcap (local only):**
- **Screenshots taken:**
- **Issues encountered:**
- **Observations worth flagging:**

---

## Screenshot Redaction Checklist

Before committing any screenshot to the repo, check that:

1. No full BSSIDs of third-party APs are readable. Blur the last three octets or the whole BSSID column.
2. No full MAC addresses of bystander devices are readable.
3. No captive portal screenshots show any personally identifying information from other users.
4. No Bluetooth scanner screenshots show any human-readable device name containing a person's name, unless that person is me.
5. No raw pcap or .pcapng files are being committed (see `.gitignore`).

If in doubt, leave it out and describe the screenshot in text instead.
