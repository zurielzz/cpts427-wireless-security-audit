# Security and Privacy Analysis of Public Wireless Spaces

**A Passive Assessment of WiFi and Bluetooth Exposure at the SPARK and OneWorld Cafe**

## Project Overview

WiFi is a normal part of life at WSU. Students connect at the SPARK, other campus buildings and coffee shops like OneWorld Cafe without thinking much about the risks. Most people see public WiFi as either safe because it has a password or dangerous because it does not, but that is too simple for how wireless security works in 2026.

The real issue has more than one layer. The FTC says public WiFi is usually safe for normal web browsing because encryption is common now, while the NSA still treats public networks as untrusted because of risks like evil twin access points, unencrypted traffic and man in the middle attacks. Both views make sense because they focus on different parts of the problem.

This project studies the public wireless networks at the SPARK and OneWorld Cafe to understand their current security and privacy posture. The goal is to explain the risks in a way that students and network operators can actually use.

## Goals

1. Create a repeatable method that students can use to study public wireless spaces with a laptop and Wireshark.

2. Compare The SPARK at WSU Pullman and OneWorld Cafe in Moscow, Idaho using guidance from NIST SP 800 153 and NIST SP 800 121 Rev. 2.

3. Show where the modern public WiFi reality is different from the old idea that public WiFi always steals passwords.

4. Give hardening recommendations that are realistic and useful instead of generic.

## Four Course Themes

### 1. Wireless Technologies and Protocols

This project observes wireless activity such as WiFi network broadcasts, authentication behavior and Bluetooth advertisements. It also compares the encryption and authentication methods used at each location, including open networks, captive portals, WPA2 Personal, WPA2 Enterprise, WPA3 and OWE when available.

### 2. Security Misconceptions

The report challenges two common ideas about public WiFi. One says public WiFi is always dangerous, while the other says HTTPS fixes everything. The reality is in the middle because HTTPS has improved safety, but metadata exposure, MAC tracking, management frame risks and weak network setups still matter.

### 3. Strengthening Security and Privacy

The recommendations are split between operator actions and user actions. Operators can improve security with stronger encryption, guest segmentation, management frame protection and monitoring, while users can protect themselves with private MAC addresses, better auto join habits, VPN use on untrusted networks and turning off Bluetooth when it is not needed.

### 4. Wireless Access Control

The report compares different access control models, including open networks, captive portals, shared passwords, enterprise logins and OWE. It explains what each model actually protects against and what it does not. Captive portals are treated as weak access control because they may look secure to users but do not encrypt the wireless connection by themselves.

## Design Decisions and Tradeoffs

### Passive Observation Over Active Testing

Active tests like deauthentication, evil twin attacks or captive portal bypasses would create stronger evidence, but they are not legal or ethical without written permission. This project uses passive observation only, which keeps the work within scope while still allowing useful security analysis.

### Two Locations Instead of Five

Studying more locations would give a wider sample, but it would also make each location less detailed. The SPARK and OneWorld Cafe give a useful comparison between a university environment and a public coffee shop without making the report too shallow.

### Counts Instead of Raw Device Identifiers

The project does not store raw MAC addresses from bystander devices. Device activity is recorded through counts, categories and limited identifiers when needed. This protects privacy and keeps the project focused on patterns instead of tracking people.

### Own Device Validation Only

Any higher level testing is done only with traffic from the researcher’s own device. This includes checking captive portal behavior, HTTPS use and private MAC address behavior. That keeps the analysis ethical because it avoids inspecting other people’s activity.

### Small Python Script Instead of a Big Tool

The summary script is intentionally simple. Its job is to read the CSV files and create summary counts for the report. It is not meant to be a full wireless auditing platform.

## Challenges Encountered and Lessons Learned

### Monitor Mode Was Unavailable

The capture hardware did not support monitor mode on macOS with the built in Broadcom BCM4388 adapter. Because of that, the captures only show Ethernet layer traffic from the joined network instead of full wireless management and control frames. This is a clear limitation of the dataset.

### MAC Randomization Makes Device Counting Harder

Apple and Android devices often use randomized MAC addresses. This means a count of unique MAC addresses does not perfectly match the number of real devices. The report handles this by treating those counts as upper bound identifier counts, not exact device counts.

### HTTPS Changed the Old Public WiFi Threat Model

The old focus on stealing plaintext passwords is weaker now because HTTPS is widely used. This project instead focuses on metadata, network configuration and access control because those are the more realistic public WiFi issues in 2026.

### Captive Portals Can Confuse Users

A captive portal can make an open network feel more secure than it really is. Users may think logging into a portal means the wireless connection is encrypted, but that is not always true. This became one of the clearest examples of the gap between user perception and real security.

### Staying in Scope Took Discipline

Wireshark can show more than the project should inspect, especially on open networks. The scope and ethics rules helped keep the work focused on passive observation and the researcher’s own traffic. That made the project safer and more defensible.

## How to Reproduce

1. Read the methodology first, especially the ethics and limitations sections.

2. Install Wireshark 4.x on a laptop. Monitor mode may not work depending on the adapter and operating system.

3. Use the CSV templates during each site visit and record only the fields described in the methodology.

4. After the visits, run the Python summary script from the repo root to regenerate the summary tables.

5. Compare the results with the hardening recommendations and only keep recommendations that are supported by the data.

## Limitations

This project is limited to passive observation. It studies two locations with repeat visits, which is enough to find patterns but not enough to represent every public WiFi environment. MAC randomization also means device counts are only estimates.

Bluetooth results are limited by what the scanning device could see from its position. Monitor mode was not available, so the captures do not include full 802.11 management and control frames. The project also does not decrypt or analyze third party traffic at any layer.
