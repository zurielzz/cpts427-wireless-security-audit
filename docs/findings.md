# Findings

This document records what was actually observed at each site and what those observations mean. Numbers in tables are filled in from `data/*.csv` via `scripts/summarize_results.py`. Narrative sections interpret the numbers.

---

## 1. Summary Table

| Metric | Location A (Campus) | Location B (Coffee Shop) |
|---|---|---|
| Visits | 2 | 2 |
| Distinct SSIDs observed | _fill from summary_ | _fill from summary_ |
| Open networks | _N_ | _N_ |
| OWE / Enhanced Open | _N_ | _N_ |
| WPA2-Personal | _N_ | _N_ |
| WPA2-Enterprise | _N_ | _N_ |
| WPA3 (any) | _N_ | _N_ |
| Captive portal observed | yes/no | yes/no |
| Hidden SSIDs | _N_ | _N_ |
| Bluetooth advertisers (avg per visit) | _N_ | _N_ |
| BLE advertisers with identifiable human names | _N_ | _N_ |
| Probing MACs total | _N_ | _N_ |
| Probing MACs with LAA bit (likely randomized) | _N_ (_xx%_) | _N_ (_xx%_) |

Each cell is sourced from `scripts/summarize_results.py` run against the three CSVs in `data/`.

---

## 2. Wi-Fi Inventory by Location

### 2.1 Location A (Campus)

Expected pattern based on typical WSU deployment: an `eduroam` enterprise SSID using WPA2-Enterprise with 802.1X, a general-campus SSID also using WPA2-Enterprise, a guest SSID using a captive portal on top of open authentication, and a trailing long tail of student personal hotspots. The following table reports what was actually seen after two visits:

| SSID | Security | Band(s) | PMF | Notes |
|---|---|---|---|---|
| _fill_ | _fill_ | _fill_ | _fill_ | _fill_ |

Narrative points to write up here once data is in:
- whether the institutional SSIDs advertise PMF required or only capable
- whether the guest network is OWE or open with captive portal
- whether any legacy WPA2-TKIP or WEP was observed (would be surprising in 2026)
- whether 6 GHz / WPA3 is in use at all

### 2.2 Location B (Coffee Shop)

Expected pattern based on typical SMB commercial Wi-Fi: one shared-PSK guest SSID or one open + captive portal SSID, plus nearby residential noise from apartments above or next to the shop.

| SSID | Security | Band(s) | PMF | Notes |
|---|---|---|---|---|
| _fill_ | _fill_ | _fill_ | _fill_ | _fill_ |

Narrative points to write up here:
- whether the guest network is truly open or uses a shared PSK printed on a menu card
- captive portal HTTPS posture (is the portal page itself served over HTTPS)
- whether devices left over from the landlord's old tenant are still broadcasting
- vendor diversity of residential/neighbor APs by OUI

---

## 3. Management and Probe Traffic

Aggregate counts from the passive management-frame capture window at each visit. Detailed filter definitions are in `docs/methodology.md` section 3.

| Visit | Beacons | Probe Req | Probe Resp | Auth | Assoc | Deauth/Disassoc |
|---|---|---|---|---|---|---|
| LA-V1 | _fill_ | _fill_ | _fill_ | _fill_ | _fill_ | _fill_ |
| LA-V2 | _fill_ | _fill_ | _fill_ | _fill_ | _fill_ | _fill_ |
| LB-V1 | _fill_ | _fill_ | _fill_ | _fill_ | _fill_ | _fill_ |
| LB-V2 | _fill_ | _fill_ | _fill_ | _fill_ | _fill_ | _fill_ |

### 3.1 Probe Request Privacy

This is the most concrete privacy measurement in the project. Per-visit breakdown of probing MAC addresses:

| Visit | Distinct probing MACs | With LAA bit set (likely randomized) | Pct |
|---|---|---|---|
| LA-V1 | _fill_ | _fill_ | _fill_ |
| LA-V2 | _fill_ | _fill_ | _fill_ |
| LB-V1 | _fill_ | _fill_ | _fill_ |
| LB-V2 | _fill_ | _fill_ | _fill_ |

Interpretation:

Modern iOS and Android default to randomizing MAC addresses when connecting to Wi-Fi networks. Apple's private Wi-Fi address feature is on by default, and on networks using weak or no security the device even rotates that private address over time. Android has defaulted to persistent randomization per SSID since Android 10.

In practical terms: if our observed randomized-MAC percentage is significantly below what modern OS defaults would predict (a large majority), that implies a notable fraction of devices in the environment are either older, intentionally configured with randomization off, or not mobile (laptops without the feature, IoT devices, legacy hardware).

### 3.2 Deauth/Disassoc Traffic

A baseline amount of deauthentication and disassociation is normal in any dense wireless environment. Clustered deauth frames could indicate either a misbehaving client, a neighboring AP driving clients off for load reasons, or a rogue actor. The project reports the counts and whether they look clustered or spread, but does not claim a deauth attack unless the pattern is unambiguous; passive observation alone is not enough to attribute cause.

---

## 4. Bluetooth Inventory

| Visit | Audio | Wearable | Phone | Laptop | Peripheral | Unknown | Identifiable names |
|---|---|---|---|---|---|---|---|
| LA-V1 | _fill_ | _fill_ | _fill_ | _fill_ | _fill_ | _fill_ | _fill_ |
| LA-V2 | _fill_ | _fill_ | _fill_ | _fill_ | _fill_ | _fill_ | _fill_ |
| LB-V1 | _fill_ | _fill_ | _fill_ | _fill_ | _fill_ | _fill_ | _fill_ |
| LB-V2 | _fill_ | _fill_ | _fill_ | _fill_ | _fill_ | _fill_ | _fill_ |

Bluetooth context: NIST SP 800-121 Rev. 2 treats Bluetooth as a distinct security domain precisely because it is designed for short-range personal area networking with its own security modes and pairing mechanisms. NSA guidance on securing wireless devices in public settings is explicit that leaving Bluetooth on in public increases exposure and that users should disable it when it is not being actively used.

Takeaways to develop from the data:
- How many Bluetooth advertisers are persistently visible across a 20 minute window, which is a proxy for ambient passive-tracking risk.
- How many advertisements include human-identifiable names. This is a direct privacy leak created by user defaults on AirPods, headphones, and personal laptops, and it is entirely avoidable by renaming devices.

---

## 5. Security Misconception Versus Reality

This section is one of the strongest places in the report for the "Security Misconceptions" course theme. Each entry below pairs a common belief with what the observations and current guidance actually support.

### 5.1 "Public Wi-Fi will steal your password"

Outdated framing. Federal Trade Commission consumer guidance from its Consumer Advice site directly states that because of the widespread use of encryption, connecting through a public Wi-Fi network is usually safe. The old "hop on the coffee shop Wi-Fi and someone snoops your login" scenario assumed application traffic was plaintext. In 2026 the vast majority of sites and apps use HTTPS, and session login pages are encrypted end to end.

### 5.2 "HTTPS solves everything"

Also wrong, just from the opposite direction. NSA guidance on securing wireless devices in public settings still treats public Wi-Fi as high risk, specifically calling out malicious access points (evil twins), network eavesdropping on anything that is not encrypted, and man-in-the-middle attacks when threat actors share the network. HTTPS protects the content of the connection between the browser and the server. It does not hide which servers are being contacted from anyone sharing the radio medium, does not protect against captive portal manipulation, and does not prevent an attacker with the right access from impersonating an access point.

### 5.3 "A password on the Wi-Fi means it's secure"

Partial truth. A shared PSK network is not protected from other users on the same network who also know the PSK. A WPA2-Personal guest network at a coffee shop where the password is on a chalkboard provides encryption of the wireless medium against passers-by outside the shop, but it does not separate customers from each other. OWE (RFC 8110, marketed by the Wi-Fi Alliance as Enhanced Open) addresses this specific gap by providing per-session encryption even without authentication, which is why OWE is the right answer for truly open guest networks.

### 5.4 "Captive portal login = access control"

Mostly theatre. A captive portal is an HTTP redirect layer. It does not encrypt the wireless medium, does not prevent a second device on the same open network from seeing the researcher's device on the L2 segment, and does not provide the kind of per-session isolation OWE does. Captive portals have a real role for terms-of-service acknowledgement and for session accounting, but framing them as a security mechanism overstates what they do. Apple's private Wi-Fi address documentation implicitly acknowledges this by defaulting to the rotating private address on weak or open networks.

### 5.5 "My MAC address is private"

Only if the device is configured right. Apple and Google both now default to randomized MAC addressing, but the defaults have not always been on, the feature can be turned off per-SSID, and non-mobile devices (many laptops, most IoT, any device older than a handful of years) do not randomize. Any device that still emits its factory MAC in probe requests or in an association exchange is individually trackable across networks and across time. The project's probing-MAC analysis quantifies how much of this is still happening at the two sites.

---

## 6. Access Control Posture

Observed authentication and access control models across both sites, ranked from weakest to strongest:

1. **Open, no portal.** Zero authentication, zero wireless-medium encryption. Visible residential and some SMB networks fall here.
2. **Open + captive portal.** Authentication theatre at the web layer. Wireless medium still unencrypted. Common at the coffee shop guest SSID.
3. **WPA2-Personal shared PSK.** Encryption of the wireless medium for anyone who knows the PSK; no user isolation among people who share the PSK.
4. **OWE / Enhanced Open (WPA3).** Encryption of the wireless medium with per-session keys, no authentication. This is the right baseline for truly public guest networks; RFC 8110 specifies the Diffie-Hellman exchange that makes it work, and the Wi-Fi Alliance's Enhanced Open certification productizes it.
5. **WPA2-Enterprise / WPA3-Enterprise.** Per-user or per-device credentials via 802.1X. This is what `eduroam` uses and what campus SSIDs should look like.

Location A is expected to land mostly in category 5 with category 2 for the guest SSID. Location B is expected to land in category 2 or 3. Fill this section in against the actual `data/wifi_inventory.csv` after visits.

---

## 7. Cross-Cutting Observations

To be populated after visits. Candidate items:

- rate of 5 GHz vs 2.4 GHz use at each site (older 2.4 GHz-only clients are a predictor for legacy security postures)
- OUI distribution in residential noise around the coffee shop site (does one ISP dominate?)
- whether PMF is advertised at all on any SSID (PMF protects against deauth/disassoc injection)
- whether legacy encryption (WEP, WPA2-TKIP) appears anywhere (would be genuinely surprising)
- whether any enterprise SSIDs are announcing weaker EAP methods in their RSN IE
