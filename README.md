# Security and Privacy Analysis of Public Wireless Spaces

**A Passive Assessment of Wi-Fi and Bluetooth Exposure at WSU Pullman**

CPTS 427 Cyber Security of Wireless Systems
Zuriel Hernandez (11810991)
Spring 2026

---

## Project Overview

Public Wi-Fi is everywhere at WSU. Students connect at Terrell Library, the CUB, and coffee shops around Pullman without thinking twice. That habit is reasonable in 2026 because most web traffic is encrypted, but "reasonable" is not the same as "risk free." Wireless networks still leak metadata, still vary wildly in configuration quality, and still support tracking through device identifiers like MAC addresses. Bluetooth is its own parallel story.

This project performs a passive observational assessment of wireless security and privacy in two public spaces on or near campus. It inventories visible Wi-Fi and Bluetooth technologies, evaluates access control and encryption posture, analyzes management and broadcast traffic for privacy exposure, and validates end-user protections using only the researcher's own device traffic. The result is a findings report and a set of hardening recommendations split into an operator side and a user side.

This is not a penetration test. No credential interception, no deauthentication, no rogue access point deployment, no password cracking, no captive portal bypass, no decryption of bystander traffic. Scope and ethics are documented in `docs/methodology.md`.

## Goals

1. Produce a repeatable inventory methodology for public wireless spaces that any student can run with a laptop and Wireshark.
2. Compare two real Pullman locations against the configuration and monitoring guidance in NIST SP 800-153 and the Bluetooth guidance in NIST SP 800-121 Rev. 2.
3. Show where the 2026 reality of public Wi-Fi (mostly HTTPS mostly fine) diverges from the older "public Wi-Fi will steal your password" narrative, and where it does not.
4. Deliver hardening recommendations that are actually implementable rather than generic bullet points.

## Four Course Themes

### 1. Wireless Technologies and Protocols
The study directly observes 802.11 management traffic (beacons, probes, authentication, association) and Bluetooth advertisement behavior. It compares deployed encryption and authentication modes across locations: Open, Captive Portal, WPA2-Personal, WPA2-Enterprise, WPA3, and OWE (Enhanced Open) where present. See `docs/findings.md` for per-location protocol breakdowns.

### 2. Security Misconceptions
The report deliberately contrasts two popular but outdated framings. One says public Wi-Fi is categorically dangerous. The other says HTTPS solves everything. The actual 2026 picture sits between them. HTTPS has genuinely moved the goalposts per FTC consumer guidance, but wireless metadata, MAC tracking, management frame injection risks, and weak operator configs are real residual exposures NSA still warns about. `docs/findings.md` section 5 walks through five specific misconception-versus-reality pairs grounded in observed data.

### 3. Strengthening Security and Privacy
Hardening recommendations in `docs/hardening-recommendations.md` are split into operator actions (WPA3, OWE transition, management frame protection, guest segmentation, monitoring) and user actions (private MAC addressing, auto-join hygiene, VPN usage on untrusted networks, disabling Bluetooth when unused). Every recommendation is traceable to a specific observed finding or a specific authoritative source.

### 4. Wireless Access Control
The report evaluates access control posture across all observed networks: open with no captive portal, open with captive portal, shared PSK, per-user enterprise credentials, and OWE. The discussion covers what each model actually controls against and what it doesn't. Captive portals in particular get treated as access control theater rather than access control, which is consistent with how Apple's private Wi-Fi address feature behaves differently against weak-security networks.

## Repository Layout

```
cpts427-wireless-security-audit/
├── README.md                       # this file
├── docs/
│   ├── methodology.md              # scope, ethics, tools, procedure
│   ├── findings.md                 # per-location results and analysis
│   ├── hardening-recommendations.md
│   └── final-report.md             # consolidated write-up
├── data/
│   ├── wifi_inventory.csv          # per-SSID observations
│   ├── bluetooth_inventory.csv     # per-device observations
│   └── visit_metadata.csv          # visit-level metadata
├── captures/
│   ├── screenshots/                # Wireshark screenshots, redacted
│   └── notes.md                    # per-capture notes
├── scripts/
│   ├── summarize_results.py        # reads CSVs, produces summary counts
│   └── requirements.txt
├── presentation/
│   └── interview-notes.md          # elevator pitch and walkthrough prep
└── references/
    └── sources.md                  # annotated bibliography
```

## Design Decisions and Trade-offs

**Passive observation over active testing.** Active tests (deauth, evil twin, captive portal bypass) would produce more dramatic findings but are not legal to run on networks the researcher does not own or have written authorization for. Passive observation stays entirely within 47 USC § 605 and WSU acceptable use. The trade-off is that some threats (like evil twin susceptibility) have to be discussed in terms of configuration predictors rather than demonstrated exploitation.

**Two locations instead of five.** Wider coverage would produce a more representative sample but less depth per site. Two locations with repeat visits gives enough data to distinguish real patterns from one-off noise without padding the report with shallow observations. The two locations are chosen to contrast an institutional network environment against a commercial one.

**Counts and aggregates instead of raw identifiers for third-party devices.** The project never stores raw MAC addresses of bystander devices. Bluetooth and Wi-Fi device observations are recorded as counts, categories, and truncated or hashed identifiers where an identifier is needed at all. This is an ethics decision, not a technical one, and it is why `data/bluetooth_inventory.csv` uses category columns instead of a device_id column.

**Own-device validation only for higher-layer analysis.** Anything above the management frame layer (captive portal presence, HTTPS verification, private MAC address behavior) is checked only on the researcher's own device, on traffic the researcher generated. This is the only way to look at application behavior without intercepting strangers' traffic.

**Small Python summary script, not a big tool.** The `summarize_results.py` script is deliberately short. It exists to make the data reproducible and to generate the summary tables in the final report automatically from the CSVs, not to be a general-purpose wireless auditing platform. The rubric rewards correct and robust implementation matched to scope, not feature count.

## Challenges Encountered and Lessons Learned

**Monitor mode is hardware-dependent.** Wireshark's own documentation is direct about this. In monitor mode the adapter reports all frames on a channel including management and control frames, but getting monitor mode working depends on driver and chipset support, and on Windows it is very limited. This shaped the tool choice and the decision to document the hardware used.

**MAC randomization complicates "count unique devices."** Apple devices rotate or fix their Wi-Fi address per SSID, and Android defaults to persistent randomization per SSID since Android 10. That means a raw count of unique MACs in probe requests does not equal a unique count of devices. The analysis accounts for this by reporting observed MACs as upper-bound distinct-identifier counts, not device counts.

**HTTPS everywhere makes the old "sniff plaintext creds" angle weak.** Early drafts of the proposal leaned hard on credential capture. That framing fits 2010 better than 2026. FTC consumer guidance now says connecting through a public Wi-Fi network is usually safe because most sites use encryption. The project was rescoped around metadata, configuration, and access control, which is where the real 2026 findings live.

**Captive portals confuse the security model.** A captive portal on an otherwise open network looks like access control to users but does not encrypt the wireless medium. Users often assume the portal login means the network is secure. This turned into one of the strongest misconception-versus-reality findings.

**Staying within scope is harder than expected.** Wireshark will happily show decryptable neighbor traffic on open networks. Ethics and the project scope statement forbid acting on that. Documenting self-imposed limits in the methodology up front made it easier to not drift into grey-area territory later.

## How to Reproduce

1. Read `docs/methodology.md` first, including the ethics and limitations section.
2. Install Wireshark 4.x on a laptop with a wireless adapter that supports monitor mode (the methodology file lists tested hardware).
3. Copy the CSV templates in `data/` and fill them in during each site visit, following the column definitions in `docs/methodology.md`.
4. After visits, run `python3 scripts/summarize_results.py` from the repo root to regenerate the summary tables referenced in `docs/findings.md`.
5. Review `docs/hardening-recommendations.md` alongside your own findings to see which recommendations the data actually supports.

## Limitations

Scope is passive observation only. Two locations with repeat visits is enough for patterns but not a statistically representative sample of "Pullman public Wi-Fi." MAC randomization means unique-device counts are upper bounds. Bluetooth observation is limited to what the scanning device can see from its position. The project does not attempt decryption of third-party traffic at any layer.

## References

See `references/sources.md` for the full annotated bibliography. Core sources include NIST SP 800-153 (WLAN guidelines), NIST SP 800-121 Rev. 2 (Bluetooth guide), RFC 8110 (Opportunistic Wireless Encryption), FTC consumer guidance on public Wi-Fi, NSA guidance on securing wireless devices in public settings, Apple's private Wi-Fi address documentation, Android's MAC randomization behavior documentation, and Wireshark's 802.11 capture documentation.
