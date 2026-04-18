# Hardening Recommendations

Every recommendation below is traceable either to a specific observation in `docs/findings.md`, a specific authoritative source, or both. Generic "use strong passwords" items are left out on purpose.

---

## 1. For Network Operators

### 1.1 Use OWE (Enhanced Open) instead of plain open for guest networks

RFC 8110 specifies Opportunistic Wireless Encryption. The Wi-Fi Alliance productizes it as Wi-Fi CERTIFIED Enhanced Open. Unlike WPA2/WPA3-Personal, it does not require a password. Unlike plain Open, it does encrypt the wireless medium using a per-session Diffie-Hellman exchange. For a coffee shop or library guest network, OWE gives users per-session encryption without asking them to type anything.

When rolling this out, operators typically deploy OWE Transition Mode so older clients can still join; this is the standard workaround described in the Wi-Fi Alliance's Enhanced Open guidance. After adoption is high enough the legacy open BSS can be turned off.

### 1.2 Prefer WPA3-Personal / WPA3-Enterprise over WPA2 where the client base supports it

WPA3 uses Simultaneous Authentication of Equals (SAE) instead of the WPA2-Personal pre-shared key exchange, which removes the offline dictionary attack path against captured 4-way handshake material. For enterprise deployments, WPA3-Enterprise mandates management frame protection. If the client base includes devices that cannot do WPA3, use WPA3 Transition Mode instead of staying on plain WPA2.

### 1.3 Turn on Protected Management Frames (PMF) everywhere it is supported

PMF (802.11w) protects management frames (deauthentication and disassociation in particular) from spoofing. Without PMF, an attacker can trivially knock clients off a network. WPA3 requires PMF; WPA2 supports PMF as an optional feature. If the network configuration UI calls it "Protected Management Frames" or "802.11w" and lets you choose "disabled / capable / required," move it to "required" on any SSID whose clients all support it, and to "capable" otherwise.

### 1.4 Separate guest traffic from everything else

NIST SP 800-153 is direct that devices on logically separate WLANs should not be able to communicate with each other. In practice that means the guest SSID is on its own VLAN, the VLAN has no route to anything internal, and client isolation (sometimes called station separation or AP isolation) is enabled so customers on the guest network cannot even reach each other at L2. This is the single highest-ROI change a coffee-shop-tier operator can make.

### 1.5 Run WLAN monitoring, not just configuration

NIST SP 800-153 pairs configuration guidance with continuous-monitoring guidance for a reason. For a small operator "monitoring" can be as simple as enabling logging on the AP or router and reviewing it monthly; for larger operators CISA's enterprise wireless guidance on wireless intrusion detection systems (WIDS) and wireless intrusion prevention systems (WIPS) is the right reference.

### 1.6 Fix the captive portal framing

If the site is going to use a captive portal, serve the portal page over HTTPS, do not accept credentials on an HTTP version of the page, and do not imply in the portal language that logging in "secures" the connection. The wireless medium is secured by OWE or WPA3, not by the portal.

### 1.7 Retire hidden SSIDs as a security measure

Hiding an SSID does not add meaningful security and does cause compatibility issues with some clients. The NSA home-network guidance is explicit on this: change the default SSID to something unique, but do not hide it. If an SSID needs to be hidden, that is a signal the access-control model is wrong.

### 1.8 Audit what the AP advertises, not just what the UI shows

Beacon frames contain a lot of information elements beyond the SSID and encryption type: supported rates, capabilities, vendor-specific IEs, and sometimes identifying strings. A periodic Wireshark capture of a single beacon on the operator's own network, looking at what information elements are actually being broadcast, catches things like firmware leaks in vendor IEs that do not show up in the admin panel.

---

## 2. For End Users

### 2.1 Let private / randomized MAC addressing stay on

Apple devices default to a private Wi-Fi address, which is a per-network MAC address separate from the factory MAC. On weak or open networks Apple defaults to the rotating variant. Android has defaulted to randomized MAC addresses since Android 10. There is basically no reason a user should turn this off on a public network; the only legitimate reason to turn it off at all is on a home or enterprise network that uses MAC-based filtering or accounting.

### 2.2 Disable Wi-Fi auto-join for random networks

The NSA's public-settings guidance explicitly lists disabling Wi-Fi auto-connect as a recommendation. Auto-join makes a device silently associate with any SSID it has ever joined, which is both a privacy leak (the probe requests for "Home," "Starbucks WiFi," and "Airport-Free-WiFi" tell anyone listening a lot about the user) and an evil-twin risk.

### 2.3 Use HTTPS aggressively and treat HTTP warnings as stop signs

Most modern browsers have an HTTPS-first or HTTPS-only mode. Turn it on. If a page falls back to plain HTTP on a public network, treat that as a red flag rather than a minor inconvenience.

### 2.4 Use a reputable VPN on untrusted networks

Both NSA and FTC guidance mention VPN use on public Wi-Fi. A VPN hides the wireless metadata that HTTPS does not hide (which hosts are being contacted, what SNI values are being sent) from anyone sharing the radio medium. It is not a panacea; it moves the trust boundary to the VPN provider. But on a truly open coffee shop network with no OWE, a VPN genuinely helps.

### 2.5 Disable Bluetooth when not actively using it

NSA guidance on securing wireless devices in public settings directly lists this. NIST SP 800-121 Rev. 2 frames Bluetooth as a distinct security domain that deserves its own defensive posture. The action is low cost: flip the toggle when leaving the house, flip it back when pairing headphones.

### 2.6 Rename Bluetooth devices to remove identifiers

Default Bluetooth device names on phones, laptops, and headphones often contain the owner's first name. A BLE advertisement containing "Zuriel's iPhone" is a direct identity leak to anyone with a $5 BLE scanner. Renaming the device to something generic removes the leak with zero functional cost.

### 2.7 On a public network, avoid actions that fall outside HTTPS protection

Specifically: do not install apps over an untrusted network unless the store uses TLS pinning (which the major stores do), do not accept certificate warnings that "look normal," and do not use services that still default to plain IMAP/SMTP/FTP on untrusted networks.

### 2.8 Forget the network when leaving

NSA guidance recommends telling the device to forget the public network after using it, and deleting other unused networks from the device. This prevents the device from silently re-associating with a same-named SSID in some future location.

---

## 3. Priority Matrix

Not every recommendation is equally urgent. This matrix ranks them by impact against effort.

| Recommendation | Audience | Impact | Effort |
|---|---|---|---|
| Enable OWE on guest networks | Operator | High | Medium |
| Enable PMF = required | Operator | High | Low |
| Guest VLAN + client isolation | Operator | High | Low |
| Move to WPA3 where supported | Operator | High | Medium |
| Retire hidden SSIDs as security | Operator | Low | Low |
| Keep private MAC addressing on | User | Medium | Zero |
| Disable Wi-Fi auto-join | User | Medium | Low |
| Disable Bluetooth when unused | User | Medium | Zero |
| Rename Bluetooth devices | User | Low | Zero |
| Use VPN on truly open networks | User | Medium | Low |

Zero-effort user items are the highest ROI in the entire table and are where public messaging should focus.

---

## 4. What This Section Does Not Recommend

For the interview, a few things worth being able to defend *against*:

- **"Never use public Wi-Fi."** Overbroad. Contradicts FTC consumer guidance. Usable public Wi-Fi is a real public good.
- **"Use a VPN always, everywhere, for everything."** VPNs move the trust boundary; they do not eliminate it. On an HTTPS site on a WPA3-Enterprise campus network, a consumer VPN adds nothing and sometimes breaks things.
- **"Hide your SSID."** Not a security control; see 1.7.
- **"Use MAC filtering."** Trivially bypassed by spoofing the MAC. Also broken by everyone's randomized MACs now.
