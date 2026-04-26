## Hardware and Environment

- **Primary laptop:** MacBook, macOS 15.x (Darwin 25.4.0)
- **Wi-Fi adapter used for monitor-mode capture:** Built-in Broadcom BCM4388 (0x14E4, 0x4388); no external monitor-mode adapter used
- **Monitor mode verification:** Not available without external adapter; captures limited to managed-mode frames on associated network
- **Wireshark version:** 4.6.4
- **Bluetooth scanner app:** LightBlue (iPhone)
---

## Visit LA-V1

- **Location code:** A
- **Location description:** SPARK, WSU Pullman
- **Date:** 2026-04-25
- **Time window:** 19:26 – 19:44
- **Duration:** 18 minutes
- **Crowd level:** low (6-7 people; weekend evening)
- **Weather and RF environment notes:** Indoor campus building; weekend evening; light occupancy; dense institutional RF despite low crowd — 10 networks visible across 2.4/5/6GHz
- **Channels swept:** 2.4 GHz (ch 1, 6, 11), 5 GHz (ch 149), 6 GHz (ch 69) — via system_profiler passive scan
- **Primary capture channel:** 149 (5GHz; connected network)
- **Capture duration on primary channel:** ~18 minutes (235,688 packets)
- **Did I join any network:** WSU Guest (open network, ch149; captive portal appeared on connection over HTTP — browser showed "Not Secure"; portal not HTTPS)
- **Filename of pcap (local only):** captures/la-v1-ch149-20260425.pcapng
- **Screenshots taken:**
  - `captures/screenshots/la-v1-wireshark-overview.png` — Wireshark capture overview
  - `captures/screenshots/la-v1-bluetooth-scan-1.png` through `la-v1-bluetooth-scan-4.png` — LightBlue scan
- **Issues encountered:** Same macOS managed-mode limitation as LB visits; no 802.11 management frames visible without monitor-mode adapter
- **Observations worth flagging:** (1) Strong institutional contrast to Location B — eduroam WPA2-Enterprise (802.1X, WiFi 6) on Aruba/HPE infrastructure vs OneWorld open network on Cisco/MikroTik. (2) WSU has WiFi 6E deployed on 6GHz ch69 (802.11ax) — most advanced wireless deployment observed in this study. (3) WSU Guest uses captive portal access control vs OneWorld which is fully open with no portal — different operator security philosophies. (4) Only 74 BLE advertisers vs 175 at LB-V2 — low weekend occupancy; growth plateau confirms few people in the building. (5) 50315-WSU-Digi-Room-WA — institutional BLE room display system visible; represents campus IoT infrastructure not present at commercial locations. (6) Zuriel's MacBook Air advertising by name via BLE again — consistent cross-location finding. (7) 0 bystander personal names in BLE — consistent with low occupancy and OS-level privacy.

---

## Visit LA-V2

- **Location code:** A
- **Location description:** SPARK, WSU Pullman (same as LA-V1)
- **Date:** 2026-04-25
- **Time window:** 20:51 – 21:02
- **Duration:** 11 minutes
- **Crowd level:** low (~3-4 people; quieter than LA-V1; weekend late evening; one visible person)
- **Weather and RF environment notes:** Same indoor building; even less occupancy than LA-V1; near-empty
- **Channels swept:** 2.4 GHz (ch 6, 8), 5 GHz (ch 149), 6 GHz (ch 133) — via system_profiler passive scan
- **Primary capture channel:** 149 (5GHz; WSU Guest)
- **Capture duration on primary channel:** ~9 minutes (541 seconds; 91730 packets)
- **Did I join any network:** WSU Guest (forgot and re-connected)
- **Filename of pcap (local only):** captures/la-v2-ch149-20260425.pcapng
- **Screenshots taken:**
  - `captures/screenshots/la-v2-wireshark-overview.png` — Wireshark capture
  - `captures/screenshots/la-v2-bluetooth-scan-1.png` through `la-v2-bluetooth-scan-6.png` — LightBlue scan
- **Issues encountered:** Same macOS managed-mode limitation; no 802.11 management frames
- **Observations worth flagging:** (1) 9 networks vs 10 in LA-V1; WiFi 6E shifted ch69→ch133 — confirms dynamic channel assignment on WSU 6GHz. (2) 3 WPA2-Enterprise APs on ch149 vs 1 in LA-V1 — more enterprise coverage visible at this time. (3) Signal improved -69→-66 dBm. (4) 70 BLE advertisers vs 74 in LA-V1 — nearly identical despite even fewer people; confirms institutional BLE infrastructure provides a consistent baseline. (5) 50315-WSU-Digi-Room-WA confirmed persistent across both LA visits. (6) Holland 150 Test Kitchen — second WSU institutional BLE device identified; likely fixed kitchen/lab equipment in SPARK. (7) FS-83D0D0 — IoT device present; unknown type. (8) Instinct 2 Solar present again — same watch model across 3 visits. (9) Zuriel's MacBook Air BLE name leak confirmed across all 4 visits — consistent finding.

---

## Visit LB-V1

- **Location code:** B
- **Location description:** One World Cafe, Moscow, Idaho
- **Date:** 2026-04-25
- **Time window:** 16:45 – 16:57
- **Duration:** 12 minutes
- **Crowd level:** high
- **Weather and RF environment notes:** Indoor cafe; microwave appliances nearby; heavy laptop and phone use by patrons; lots of social activity; dense RF environment
- **Channels swept:** 2.4 GHz (ch 1, 3, 11), 5 GHz (ch 36, 44, 108, 149, 153) — via system_profiler passive scan; no dedicated channel hopping (no external adapter)
- **Primary capture channel:** 36 (5 GHz; OneWorld guest network channel)
- **Capture duration on primary channel:** ~12 minutes (575 packets)
- **Did I join any network:** oneworldcafe-guest
- **Filename of pcap (local only):** captures/lb-v1-ch36-20260425.pcapng
- **Screenshots taken:**
  - `captures/screenshots/lb-v1-bluetooth-scan-1.png` through `lb-v1-bluetooth-scan-4.png` — BLE scanner device list from phone
- **Issues encountered:** airport CLI tool removed in macOS 15; used system_profiler SPAirPortDataType instead; SSIDs of non-connected networks redacted by macOS 15 privacy feature; no external monitor-mode adapter so Wireshark capture limited to managed-mode on joined network; all 802.11 management frame filters returned 0 (macOS Broadcom driver strips 802.11 headers before handing frames to Wireshark)
- **Observations worth flagging:** (1) OneWorld guest (oneworldcafe-guest) is completely open — Security: None, no WPA, no OWE — on Cisco/Meraki hardware that is capable of WPA3/OWE. (2) No client isolation: ARP and NBNS traffic from other subnet clients (192.168.153.206, .211, .144, .162, .212) visible in capture — devices on this network can see each other. (3) MDNS device name leakage: "Zuriel's MacBook Air" broadcast via _airplay._tcp and _raop._tcp to all subnet members — personal device name exposed on open network. (4) HTTPS confirmed working: TLSv1.3 traffic to port 443 observed. (5) Infrastructure: Cisco/Meraki AP (OUI b8:69:f4) fronting a MikroTik RouterBoard router at 192.168.153.1. (6) Own device MAC confirmed rotating private address (1a:79:67:40:a9:9e, LAA bit set). (7) Bluetooth: ~60 BLE advertisers observed; 0 bystander devices with personal names; Govee smart lights (H612F) persistent — likely cafe fixtures; Sony WH-1000XM4 and Garmin Instinct 2 Solar identified by model name only.

---

## Visit LB-V2

- **Location code:** B
- **Location description:** One World Cafe, Moscow, Idaho (same as LB-V1)
- **Date:** 2026-04-25
- **Time window:** 17:30 – 18:39
- **Duration:** 69 minutes
- **Crowd level:** medium (slightly lower than LB-V1; live music event in progress — fewer patrons actively on devices)
- **Weather and RF environment notes:** Same indoor cafe; live music event reduced device activity vs LB-V1; back-to-back with LB-V1 ~40 min later
- **Channels swept:** 2.4 GHz (ch 1, 11), 5 GHz (ch 36, 44, 149, 153) — via system_profiler passive scan
- **Primary capture channel:** 36 (5 GHz; oneworldcafe-guest)
- **Capture duration on primary channel:** ~55 minutes (73,637 packets)
- **Did I join any network:** oneworldcafe-guest
- **Filename of pcap (local only):** captures/lb-v2-ch36-20260425.pcapng
- **Screenshots taken:**
  - `captures/screenshots/lb-v2-bluetooth-scan-1.png` through `lb-v2-bluetooth-scan-5.png` — LightBlue scan
  - `captures/screenshots/lb-v2-wireshark-arp-no-isolation.png` — Wireshark ARP traffic showing no client isolation
  - `captures/screenshots/lb-v2-wireshark-mdns-leak.png` — Wireshark mDNS showing device name leak
- **Issues encountered:** Same as LB-V1 — macOS strips 802.11 headers; no management frame visibility without monitor-mode adapter
- **Observations worth flagging:** (1) Network count dropped 9→8 vs LB-V1; ch3 and ch108 open networks no longer visible; 3 networks now competing on 2.4 GHz ch11 — channel congestion increased. (2) Guest AP signal improved -64→-59 dBm; open security posture unchanged. (3) 175 BLE advertisers detected in first 34 seconds of scanning per LightBlue log — high count reflects BLE MAC address rotation creating apparent new devices; demonstrates privacy rotation working but complicates device counting. (4) Govee_H612F_4206 persistent across both LB visits — confirmed cafe fixture. (5) Instinct 2 Solar visible again — same individual likely present entire afternoon. (6) Zuriel's MacBook Air advertising by name via BLE — device name leaking over Bluetooth in addition to MDNS leak observed in Wi-Fi capture; two separate layer-2 name exposure vectors on this open network. (7) Live music event: fewer personal devices active, Sony headphones and Apple Pencil from LB-V1 not present — different patron composition.

---