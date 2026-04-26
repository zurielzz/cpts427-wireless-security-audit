# Final Technical Report

## Security and Privacy Analysis of Public Wireless Spaces

### A Passive Assessment of WiFi and Bluetooth Exposure at WSU Pullman

**Zuriel Hernandez**  
CPTS 427 Cyber Security of Wireless Systems  
Spring 2026

## Abstract

Public wireless networks are still common in places like universities and coffee shops, but many users misunderstand what the real risks are. Modern encryption protects most app and website traffic, but public networks can still expose metadata, use weak access control, allow device tracking and create room for impersonation or bad configuration. This project studies two public wireless spaces: SPARK at WSU Pullman and OneWorld Cafe in Moscow, Idaho. It reviews visible WiFi and Bluetooth activity, checks authentication and encryption, looks for privacy exposure in broadcast traffic and only tests protections using my own device traffic. The findings show that public wireless risk in 2026 is less about stolen passwords and more about metadata exposure, weak network controls and the gap between how networks are built and how users think they are protected.

## 1. Introduction

WiFi is a normal part of life at WSU. Students connect to wifi at the SPARK, other campus buildings and coffee shops like OneWorld Cafe without thinking much about the risks. Most people see public WiFi as safe because it has a password and it gives them a sense of security that no one can see what they are up to. 

The FTC says public WiFi is usually safe for normal web browsing because encryption is widely used, while the NSA still treats public networks as untrusted because of risks like evil twin access points, unencrypted traffic and man in the middle attacks. Both views make sense because they focus on different parts of the problem.

This project studies the public wireless networks at SPARK and OneWorld Cafe to understand their current security and privacy posture. The goal is to explain the risks in a way that students and network operators can actually use.

## 2. Background

### 2.1 WiFi Security Models

Modern WiFi security ranges from open networks with no encryption to stronger enterprise networks with per user credentials. WPA2 Personal uses a shared password, WPA2 Enterprise uses 802.1X login and WPA3 improves authentication with newer protections.

OWE is important for public wireless because it encrypts each user session even when the network does not require a password. This makes it a better option for guest networks than leaving the wireless medium fully open. NIST SP 800 153 is used as the main guide for WLAN configuration and monitoring recommendations in this project.

### 2.2 Bluetooth Security

Bluetooth is a separate wireless security area from WiFi. It uses its own pairing, discovery and advertising behavior. BLE advertisements can sometimes expose device names or allow tracking if the device keeps using the same advertising address.

### 2.3 MAC Randomization

A normal WiFi MAC address can identify a device across different networks. That creates a privacy problem because someone observing wireless traffic could track where a device appears over time.

Apple and Android now use private or randomized MAC addresses to reduce this risk. These protections help, but they do not work on every device and they do not stop other leaks such as Bluetooth names or mDNS device names.

### 2.4 Why HTTPS Changes the Story

The old public WiFi fear was that someone nearby could easily sniff passwords. That threat is weaker now because most websites and apps use HTTPS. The FTC has updated its public WiFi guidance to reflect that normal web browsing is usually much safer than it used to be.

HTTPS still does not solve everything. It does not fully hide what services a device contacts, whether a device is present on a network, Bluetooth advertisements, MAC address behavior or risks from impersonated access points. Those remaining issues are the focus of this project.

## 3. Methodology

Both locations were visited twice on April 25, 2026. The visits lasted between 11 and 69 minutes. All observation was passive, with no active attacks, no decryption of third party traffic and no storage of bystander MAC addresses.

WiFi scanning was done with `system_profiler SPAirPortDataType` on a MacBook using a built in Broadcom BCM4388 adapter. Since macOS 15 removed the `airport` tool, `system_profiler` was used as the main scan method. The adapter only worked in managed mode, so Wireshark captures were limited to Ethernet layer traffic from the joined network.

Because monitor mode was not available, full 802.11 management frame headers did not appear in Wireshark. This means management frame counts are zero because of the capture setup, not because the networks had no activity.

Bluetooth scanning was done with the LightBlue app on an iPhone. Higher level checks, such as captive portal behavior, HTTPS behavior, private MAC confirmation and mDNS leakage, were only tested using my own device as a normal network user.

The project data is stored in three CSV files for visit metadata, WiFi inventory and Bluetooth inventory. A small Python script aggregates those files into the summary tables used in the report.

## 4. Wireless Inventory Results

### 4.1 WiFi Inventory Cross Location Comparison

macOS 15 hides many SSID names for networks that are not joined. Because of that, named SSIDs are limited to joined networks or networks that still showed their name. Security and band information were still visible for the observed rows.

SPARK showed a stronger campus setup. It included WSU Guest, eduroam and one unnamed 6 GHz network. Across two visits, SPARK showed 10 and 9 networks, 7 open network rows, 3 WPA2 Personal rows, 7 WPA2 Enterprise rows, a captive portal on WSU Guest and PMF required on eduroam.

OneWorld Cafe showed a weaker public guest setup. Across two visits, it showed 9 and 8 networks, 7 open network rows, 10 WPA2 Personal rows from nearby networks, no WPA2 Enterprise, no confirmed WPA3, no OWE and no captive portal. The main guest network was fully open.

### 4.2 Bluetooth Inventory Summary

SPARK had an average of 71 BLE advertisers per visit and 142 total advertisers across both visits. No bystander personal names were observed. My own device name appeared at both visits, and fixed infrastructure devices such as a WSU room display, Test Kitchen device and IoT sensor were visible.

OneWorld Cafe had an average of 117 BLE advertisers per visit and 233 total advertisers across both visits. No bystander personal names were observed there either. My own device name appeared again, and persistent devices such as Govee LED lights and Sony headphones were visible.

## 5. Traffic and Privacy Analysis

The main privacy measurement was supposed to be the number of probing MAC addresses with the locally administered bit set compared to the total number of probing MAC addresses. A high ratio would suggest many modern devices are using MAC randomization. A low ratio would suggest more older devices, laptops without the feature or IoT devices.

This part was limited because the MacBook adapter could not capture full wireless management frames. The project could still confirm some privacy behavior through my own device and through Bluetooth observations, but it could not fully measure probe request behavior across the environment.

A secondary measurement was deauthentication and disassociation traffic. Some of this traffic is normal, but clustered bursts can be a warning sign for interference or evil twin activity. Since monitor mode was not available, this report does not claim any deauthentication attack.

## 6. Access Control Assessment

The observed networks fit into five access control levels. The weakest is a fully open network with no authentication and no wireless encryption. The strongest is WPA2 or WPA3 Enterprise with 802.1X, individual credentials and encrypted wireless traffic.

WSU eduroam was the strongest network observed because it used WPA2 Enterprise, 802.1X and PMF required. WSU Guest was weaker because it used an open wireless medium with a captive portal. OneWorld Cafe had the weakest main guest network because it was fully open, had no captive portal and had no authentication.

A key point is that a password free OWE network can be better for public privacy than a shared password guest network. OWE gives each client its own encrypted session, while a shared password network still puts everyone with the password into the same basic trust model.

## 7. Discussion

### 7.1 What Is Actually Risky in 2026

The biggest risk is metadata exposure. A device can leak information through probe requests, device names, Bluetooth advertisements and other background traffic even when the website content itself is encrypted.

Open networks still create impersonation risk. Evil twin access points are still realistic, especially when users auto join a network name they have seen before. Weak operator configuration also matters, including captive portals that look secure, guest networks without isolation and shared passwords posted in public.

### 7.2 What Is Less Risky Than People Think

Normal HTTPS browsing is much safer than the old public WiFi warnings made it sound. Reading websites or using common apps on a coffee shop network is usually not the same level of risk as sending plaintext passwords.

Campus networks like eduroam are also much stronger than many people realize. A WPA2 Enterprise setup with PMF and per user credentials is stronger than most home networks for everyday users.

### 7.3 What Still Remains Exposed

Plain HTTP is still a problem when it appears, especially on old services or poorly configured captive portals. Devices that do not randomize MAC addresses are still trackable. Bluetooth devices can also leak names or stay visible over time.

Operator maintenance is another issue. A network can have capable hardware but still be weak if the firmware is not updated or the security settings are never reviewed.

## 8. Hardening Recommendations

### Operators

Operators should enable OWE on guest SSIDs where possible. They should also require PMF, isolate guest traffic on a separate VLAN, enable client isolation and move toward WPA3 when supported by most users.

Operators should not rely on hidden SSIDs as a security control. They should also make sure captive portals use HTTPS and do not give users a false sense of security.

### Users

Users should keep private or randomized MAC addressing turned on. They should disable auto join for random networks, use HTTPS first mode in the browser and use a VPN on truly open networks.

Users should also turn off Bluetooth when they are not using it. Renaming devices to remove personal identifiers helps reduce name leakage in public spaces.

## 9. Limitations

This project used passive observation only. It cannot prove an evil twin attack because no active testing was done. Two locations with two visits each are enough to show patterns, but not enough to represent every public WiFi environment in Pullman or Moscow.

MAC randomization means distinct MAC counts are only upper bound estimates of distinct devices. Some 6 GHz or WPA3 activity may also be undercounted depending on adapter support. Bluetooth results are limited to what a phone based BLE scanner could see from my position.

The biggest technical limitation was the MacBook adapter running in managed mode. Because of that, full 802.11 management frame analysis is missing from the report. A dedicated monitor mode adapter would improve this part of the study.

## 10. Conclusion

Public WiFi in Pullman and Moscow in 2026 is mostly fine for normal HTTPS browsing. That is a real change from the older threat model many people learned. The remaining risks are more about tracking, metadata, device names, weak guest networks, captive portals and poor configuration.

The best fixes are simple. Users can leave MAC randomization on, disable Bluetooth when unused, rename devices and turn off auto join. Operators can enable OWE, require PMF, isolate guest traffic and review their guest network settings. Most of these improvements do not require new technology, just better configuration.