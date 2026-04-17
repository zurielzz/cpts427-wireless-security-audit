# References

Annotated bibliography of sources used throughout this project. Organized by what they support in the report.

---

## 1. WLAN Security Framework

### NIST SP 800-153, *Guidelines for Securing Wireless Local Area Networks (WLANs)*
Murugiah Souppaya and Karen Scarfone, NIST, February 2012.
https://csrc.nist.gov/pubs/sp/800/153/final
PDF: https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-153.pdf

The authoritative federal WLAN configuration and monitoring framework. Used throughout `docs/hardening-recommendations.md` for the operator side. Key takeaways cited: standardized WLAN security configurations across client devices and APs, logical separation of WLANs so devices on separate SSIDs cannot communicate with each other, periodic technical security assessments at least annually, continuous monitoring as a supplement. Published 2012 but still the current final version.

### NIST SP 800-121 Rev. 2 (updated Jan 2022), *Guide to Bluetooth Security*
Padgette, Bahr, Batra, Holtmann, Smithbey, Chen, Scarfone. NIST.
https://csrc.nist.gov/pubs/sp/800/121/r2/upd1/final
PDF: https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-121r2.pdf

Organizing reference for the Bluetooth side of the project. Covers Bluetooth security modes and levels, pairing mechanisms (Simple Secure Pairing, Secure Connections with ECDH), and recommends disabling unneeded Bluetooth profiles and services to reduce attack surface. Supports the framing in `docs/findings.md` section 4 and the user recommendations 2.5 and 2.6 in `docs/hardening-recommendations.md`.

---

## 2. Opportunistic Wireless Encryption

### RFC 8110, *Opportunistic Wireless Encryption*
Harkins and Kumari, IETF, March 2017.
https://datatracker.ietf.org/doc/html/rfc8110
Also at: https://www.rfc-editor.org/rfc/rfc8110.html

The protocol specification. Key cited points: OWE is a mode of opportunistic security for IEEE 802.11 that provides encryption of the wireless medium but no authentication. OWE replaces 802.11 "Open" authentication, so OWE networks should not display a lock icon. An unauthenticated Diffie-Hellman exchange at association time produces a pairwise encryption key. OWE is susceptible to an active evil-twin attack at association time, which is one reason the project still discusses evil-twin risk on public networks.

### RFC 9672, *Transferring Opportunistic Wireless Encryption to the IEEE 802.11 Working Group*
Harkins and Kumari, IETF, December 2024.
https://datatracker.ietf.org/doc/rfc9672/

Documents that maintenance of OWE has moved from IETF to IEEE 802.11 WG. Useful for being current; not cited in the main report but acknowledged here.

### Wi-Fi Alliance, *Wi-Fi CERTIFIED Enhanced Open: Transparent Wi-Fi protections without complexity*
Dan Harkins, The Beacon Blog (Wi-Fi Alliance).
https://www.wi-fi.org/beacon/dan-harkins/wi-fi-certified-enhanced-open-transparent-wi-fi-protections-without-complexity

The commercial-facing explanation of OWE certification, written by one of the RFC 8110 authors. Explains that Enhanced Open networks show the same "select and connect" UX as open networks, with no lock icon, and no user provisioning required. Good to cite alongside the RFC when recommending OWE to operators.

---

## 3. Consumer Guidance on Public Wi-Fi (FTC)

### FTC, *Are Public Wi-Fi Networks Safe? What You Need To Know*
Federal Trade Commission Consumer Advice.
https://consumer.ftc.gov/articles/are-public-wi-fi-networks-safe-what-you-need-know

The 2026 reference point for the "HTTPS means public Wi-Fi is usually fine" framing. Direct quote from the FTC: because of the widespread use of encryption, connecting through a public Wi-Fi network is usually safe. Used in the misconception section 5.1 in `docs/findings.md` and in the discussion in `docs/final-report.md`.

### FTC, *Public Wi-Fi Networks - Security Tips*
https://consumer.ftc.gov/media/79888

The practical tips companion piece. Recommends HTTPS, avoiding reuse of usernames and passwords, logging out when done.

---

## 4. NSA Guidance on Public Wireless

### NSA Cybersecurity Information Sheet, *Securing Wireless Devices in Public Settings*
NSA, July 2021.
https://www.nsa.gov/Press-Room/Telework-and-Mobile-Security-Guidance/

The explicit counterweight to the FTC "usually fine" framing. Key points cited: malicious access points (evil twins) are a real threat, network eavesdropping on anything unencrypted is possible when a threat actor shares the network, man-in-the-middle attacks are feasible with the right capabilities. Recommendations include HTTPS use, VPN use on public networks, disabling Wi-Fi auto-connect, forgetting the network after use, disabling Bluetooth when not in use, not using personal names in device names. Used throughout the user recommendations in `docs/hardening-recommendations.md`.

### NSA, *Best Practices for Keeping Your Home Network Secure*
https://www.nsa.gov/portals/75/documents/what-we-do/cybersecurity/professional-resources/csi-best-practices-for-keeping-home-network-secure.pdf

Broader home/consumer guidance. Referenced for the "change the default SSID, do not hide the SSID" point, which is cited in operator recommendation 1.7.

### NSA, *Mobile Device Best Practices*
https://media.defense.gov/2021/Sep/16/2002855921/-1/-1/0/MOBILE_DEVICE_BEST_PRACTICES_FINAL_V3%20-%20COPY.PDF

Referenced for disabling Wi-Fi and Bluetooth when unneeded and for caution around public Wi-Fi use on mobile devices.

---

## 5. MAC Randomization / Private Wi-Fi Addresses

### Apple, *Use private Wi-Fi addresses on Apple devices*
Apple Support article HT102509.
https://support.apple.com/en-us/102509

The current canonical Apple documentation on the private Wi-Fi address feature. Key points cited: a device's MAC address is used by network operators and observers to relate network activity and location over time, which enables tracking. Private Wi-Fi Address addresses this by giving each network its own per-device MAC. Settings are Off, Fixed (default on WPA2 or stronger), and Rotating (default on networks with weak or no security; rotates every 2 weeks). iOS 18 and later forget the private address if the user makes the device forget the network (with a 24-hour grace window).

### Apple Platform Security, *Privacy features when connecting to wireless networks*
https://support.apple.com/guide/security/privacy-features-connecting-wireless-networks-secb9cb3140c/web

Platform security documentation covering Wi-Fi scan randomization (separate from associated-connection randomization) and sequence-number randomization introduced in iOS 16.1 and later.

### Android Open Source Project, *MAC randomization behavior*
https://source.android.com/docs/core/connect/wifi-mac-randomization-behavior

Android's current MAC randomization documentation. Key points: devices running Android 10 or higher use a randomized MAC address by default for Wi-Fi connections. The framework randomizes the address by setting the locally administered bit to 1 and the unicast bit to 0, then randomizing the other 46 bits. Two modes: persistent (generated per network profile, stable until factory reset) and non-persistent (used in specific scenarios starting with Android 12). The locally administered bit is what the project checks in probing-MAC counts to estimate the randomized percentage.

### Android Open Source Project, *Implement MAC randomization*
https://source.android.com/docs/core/connect/wifi-mac-randomization

Companion implementation doc. Useful for technical depth in interviews.

---

## 6. Wireshark and 802.11 Capture

### Wireshark Wiki, *CaptureSetup/WLAN*
https://wiki.wireshark.org/CaptureSetup/WLAN

Wireshark's own documentation on 802.11 capture. Key points cited in `docs/methodology.md`: hardware filtering by channel cannot be disabled on normal adapters; capturing in monitor mode is required to see all frames and is adapter/driver/libpcap dependent; Windows has very limited monitor mode support; in non-monitor mode the adapter may translate traffic to fake Ethernet headers and discard management and control frames.

### Wireshark Wiki, *Wi-Fi (WLAN, IEEE 802.11)*
https://wiki.wireshark.org/Wi-Fi

General Wireshark reference on 802.11 dissection.

### Wireshark, *Display Filter Reference: IEEE 802.11 wireless LAN*
https://www.wireshark.org/docs/dfref/w/wlan.html

The canonical reference for the `wlan.*` display filter fields used in the capture procedure.

### Wireshark, *Display Filter Reference: IEEE 802.11 wireless LAN management frame*
https://www.wireshark.org/docs/dfref/w/wlan_mgt.html

Companion reference for management-frame-specific fields (SSID IEs, RSN IEs, etc.).

---

## 7. Supporting Context

### IEEE 802.11 Working Group
https://www.ieee802.org/11/

Organizational reference for the underlying standard. No specific clause cited; used as a backstop reference.

### CISA guidance on wireless security and WIDS/WIPS
Various CISA publications on enterprise wireless monitoring.

Referenced loosely in operator recommendation 1.5 on running WLAN monitoring rather than only configuration.

---

## 8. Source Trust Ranking

For the interview, a quick defense of why these sources were picked:

- **Tier 1 (authoritative, primary):** NIST Special Publications (800-153, 800-121 Rev. 2), IETF RFCs (8110, 9672), FTC Consumer Advice, NSA Cybersecurity Information Sheets, vendor documentation from Apple and Google (AOSP).
- **Tier 2 (reference):** Wireshark documentation and wiki, Wi-Fi Alliance certification pages.
- **Tier 3 (not cited as authority):** secondary coverage from outlets like SecurityWeek, Breaking Defense, Malwarebytes. Useful for finding primary sources; not cited as the basis of any claim in the report.

Everything load-bearing in the report comes from Tier 1 or Tier 2.
