# References

Annotated bibliography. 

## 1. WLAN Security Framework

### NIST SP 800 153, Guidelines for Securing Wireless Local Area Networks

Murugiah Souppaya and Karen Scarfone, NIST, February 2012.  
https://csrc.nist.gov/pubs/sp/800/153/final  
PDF: https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-153.pdf

This is the main federal guide for WLAN security configuration and monitoring. I use it to support the operator recommendations, especially around secure WLAN settings, separating guest networks from internal networks, annual security assessments and continuous monitoring. Even though it was published in 2012, it is still the current final NIST version.

### NIST SP 800 121 Rev. 2, Guide to Bluetooth Security

Padgette, Bahr, Batra, Holtmann, Smithbey, Chen and Scarfone, NIST, updated January 2022.  
https://csrc.nist.gov/pubs/sp/800/121/r2/upd1/final  
PDF: https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-121r2.pdf

This source supports the Bluetooth part of the project. It explains Bluetooth security modes, pairing methods and why unused Bluetooth services should be disabled. I use it when discussing BLE exposure, device advertisements and Bluetooth related user recommendations.

## 2. Opportunistic Wireless Encryption

### RFC 8110, Opportunistic Wireless Encryption

Harkins and Kumari, IETF, March 2017.  
https://datatracker.ietf.org/doc/html/rfc8110  
Also at: https://www.rfc-editor.org/rfc/rfc8110.html

This is the main technical specification for OWE. It explains how OWE encrypts the wireless medium without requiring a password or user login. I use it to explain why OWE is a better option for public guest networks than leaving them fully open.

### RFC 9672, Transferring Opportunistic Wireless Encryption to the IEEE 802.11 Working Group

Harkins and Kumari, IETF, December 2024.  
https://datatracker.ietf.org/doc/rfc9672/

This source shows that OWE maintenance has moved from the IETF to the IEEE 802.11 Working Group. It is useful for keeping the project current, but it is not a major source in the main report.

### WiFi Alliance, WiFi CERTIFIED Enhanced Open: Transparent WiFi Protections Without Complexity

Dan Harkins, The Beacon Blog.  
https://www.wi-fi.org/beacon/dan-harkins/wi-fi-certified-enhanced-open-transparent-wi-fi-protections-without-complexity

This source explains OWE from a deployment and user experience perspective. It shows that Enhanced Open keeps the simple public WiFi experience while adding encryption in the background. I use it alongside RFC 8110 when recommending OWE to operators.

## 3. Consumer Guidance on Public WiFi

### FTC, Are Public WiFi Networks Safe? What You Need To Know

Federal Trade Commission Consumer Advice.  
https://consumer.ftc.gov/articles/are-public-wi-fi-networks-safe-what-you-need-know

This source supports the point that public WiFi is not as dangerous for normal browsing as it used to be. The FTC explains that widespread encryption makes public WiFi usually safe for typical web use. I use this in the misconception section and discussion.

### FTC, Public WiFi Networks Security Tips

Federal Trade Commission Consumer Advice.  
https://consumer.ftc.gov/media/79888

This source gives practical advice for using public WiFi safely. It supports recommendations like using HTTPS, avoiding password reuse and logging out when finished.

## 4. NSA Guidance on Public Wireless

### NSA Cybersecurity Information Sheet, Securing Wireless Devices in Public Settings

NSA, July 2021.  
https://www.nsa.gov/Press-Room/Telework-and-Mobile-Security-Guidance/

This source gives the stricter security view of public wireless networks. It warns about evil twin access points, eavesdropping on unencrypted traffic and man in the middle attacks. I use it to balance the FTC guidance and to support user recommendations like using a VPN, disabling auto connect, forgetting public networks and turning off Bluetooth when it is not needed.

### NSA, Best Practices for Keeping Your Home Network Secure

NSA.  
https://www.nsa.gov/portals/75/documents/what-we-do/cybersecurity/professional-resources/csi-best-practices-for-keeping-home-network-secure.pdf

This source supports broader wireless security advice for home and small networks. I use it for points such as changing default SSIDs and not relying on hidden SSIDs as a real security control.

### NSA, Mobile Device Best Practices

NSA, September 2021.  
https://media.defense.gov/2021/Sep/16/2002855921/-1/-1/0/MOBILE_DEVICE_BEST_PRACTICES_FINAL_V3%20-%20COPY.PDF

This source supports mobile device safety recommendations. It is used for guidance on disabling WiFi and Bluetooth when they are not needed and being careful on public networks.

## 5. MAC Randomization and Private WiFi Addresses

### Apple, Use Private WiFi Addresses on Apple Devices

Apple Support article HT102509.  
https://support.apple.com/en-us/102509

This is the main Apple source for private WiFi addresses. It explains how Apple devices use different MAC addresses for different networks and how rotating private addresses work on weak or open networks. I use it to support the MAC randomization and tracking discussion.

### Apple Platform Security, Privacy Features When Connecting to Wireless Networks

Apple Platform Security.  
https://support.apple.com/guide/security/privacy-features-connecting-wireless-networks-secb9cb3140c/web

This source gives deeper technical detail on Apple wireless privacy features. It covers WiFi scan randomization and sequence number randomization. I use it to support the discussion of passive tracking protection.

### Android Open Source Project, MAC Randomization Behavior

Android Open Source Project.  
https://source.android.com/docs/core/connect/wifi-mac-randomization-behavior

This source explains how Android handles randomized MAC addresses. It says Android 10 and later use randomized MAC addresses by default for WiFi connections. I use it to support the probe request privacy discussion and the locally administered address bit check.

### Android Open Source Project, Implement MAC Randomization

Android Open Source Project.  
https://source.android.com/docs/core/connect/wifi-mac-randomization

This companion source gives more implementation detail on Android MAC randomization. It is useful for technical depth and for defending the project methodology during an interview.

## 6. Wireshark and 802.11 Capture

### Wireshark Wiki, CaptureSetup WLAN

Wireshark Wiki.  
https://wiki.wireshark.org/CaptureSetup/WLAN

This source explains why monitor mode matters for 802.11 captures. It supports the methodology limitation in this project because my MacBook adapter captured managed mode traffic, which strips wireless headers before Wireshark can analyze them.

### Wireshark Wiki, WiFi WLAN IEEE 802.11

Wireshark Wiki.  
https://wiki.wireshark.org/Wi-Fi

This source provides general background on Wireshark 802.11 packet analysis. It supports the wireless capture and protocol analysis parts of the report.

### Wireshark Display Filter Reference, IEEE 802.11 Wireless LAN

Wireshark Documentation.  
https://www.wireshark.org/docs/dfref/w/wlan.html

This source lists the `wlan.*` display filters used in the capture procedure. It supports the methodology section and explains which filters were intended for management frame analysis.

### Wireshark Display Filter Reference, IEEE 802.11 Wireless LAN Management Frame

Wireshark Documentation.  
https://www.wireshark.org/docs/dfref/w/wlan_mgt.html

This source lists management frame fields such as SSID and RSN information. It supports the planned management frame analysis and helps explain what could not be captured because of the managed mode limitation.

## 7. Supporting Context

### IEEE 802.11 Working Group

https://www.ieee802.org/11/

This is the standards group behind IEEE 802.11 wireless networking. I use it as background context for the wireless standards discussed in the project.

### CISA Guidance on Wireless Security and WIDS or WIPS

Various CISA publications on enterprise wireless monitoring.

This source category supports the recommendation that organizations should monitor wireless networks instead of only checking configurations once. It is used as general context for operator security practices.