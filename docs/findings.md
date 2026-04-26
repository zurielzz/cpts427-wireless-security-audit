# Findings

## 1. Summary

The SPARK and OneWorld Cafe showed very different public wireless setups. The SPARK had a stronger institutional setup with eduroam, WPA2 Enterprise and PMF required, while OneWorld Cafe used a fully open guest network with no WPA, no OWE and no captive portal.

The main finding is that public wireless risk today is not mainly about stolen passwords. The bigger issues are open network design, exposed metadata, weak access control, device name leaks and the gap between what users think is secure and what the network actually protects.

## 2. WiFi Inventory by Location

### 2.1 Location A: The SPARK, WSU Pullman

WSU matched what I expected from a campus network. It had eduroam with WPA2 Enterprise, per user login and PMF required, which made it the strongest security setup in this study. The SPARK also showed WiFi 6E on 6 GHz, which made it the most advanced wireless deployment I observed.

WSU Guest was weaker because it used an open network with a captive portal. The portal appeared over HTTP instead of HTTPS, so a user accepting terms or entering information would be doing that over an unencrypted page. That is an operator side issue because the portal should be served through HTTPS.

The 6 GHz network showed that WSU has newer WiFi 6E infrastructure. macOS did not report the security mode, so I could not confirm whether it was WPA3 or OWE. Based on the rest of WSU’s setup, it is likely using a stronger modern security option, but that cannot be proven from the scan alone.

### 2.2 Location B: OneWorld Cafe, Moscow Idaho

OneWorld Cafe had the weakest access control model in the study. Its guest network was completely open with no WPA, no OWE and no captive portal. Any device in range could join the network and the wireless medium was not protected.

The capture also showed ARP and NBNS traffic from other devices on the same subnet. This means client isolation was not enabled and devices on the network could see each other at layer 2. That creates unnecessary exposure because guests should not be visible to other guests on a public network.

The network also leaked device names through mDNS. My MacBook broadcast “Zuriel’s MacBook Air” through AirPlay and RAOP services to the whole subnet. This matters because MAC randomization can hide a hardware address, but it does not stop a device from leaking its name through other services.

The hardware appeared to be Cisco or Meraki, which can support stronger options like WPA3 and OWE. That means the weak setup was most likely a configuration choice, not a hardware limitation.

## 3. Management and Probe Traffic

The management frame results were limited by the capture hardware. macOS 15 with the built in Broadcom BCM4388 adapter only allowed managed mode, so Wireshark did not receive full 802.11 headers. Because of that, filters for beacons, probe requests, authentication, association and deauthentication frames all returned zero.

This does not mean the networks had no wireless traffic. Ethernet layer captures showed active traffic, especially at the SPARK and during the second OneWorld visit. The zero counts are a capture limitation, not a sign that the environment was quiet.

### 3.1 Probe Request Privacy

Probe request MAC analysis could not be completed because monitor mode was unavailable. Without monitor mode, Wireshark could not see the probe request frames needed for that part of the analysis.

As a partial substitute, I confirmed that my own device used a randomized MAC address on the OneWorld guest network. The private WiFi setting showed “Rotating,” which is the strongest mode for weak or open networks. This supports the idea that modern devices use MAC privacy features by default.

Bluetooth results showed a similar pattern. At OneWorld Cafe, LightBlue saw far more BLE advertisers than the number of people in the room. This likely happened because phones rotate BLE addresses, which makes one physical device appear as multiple temporary identifiers.

### 3.2 Deauthentication and Disassociation Traffic

A small amount of deauthentication and disassociation traffic can be normal in busy wireless environments. Since this project could not capture full 802.11 management frames, it does not claim that any deauthentication attack occurred. Passive observation alone would not be enough to prove that unless the pattern was very clear.

## 4. Bluetooth Inventory

Bluetooth activity was visible at both locations, but the type of activity was different. The SPARK showed signs of fixed institutional devices, while OneWorld Cafe showed more consumer devices and smart home style hardware.

No bystander personal names were observed across the four visits. That suggests modern phones are doing a decent job of hiding personal names in BLE advertisements. My own MacBook still advertised “Zuriel’s MacBook Air,” which shows that laptops can still leak a personal device name.

Some named Bluetooth devices were model names or infrastructure devices, not personal names. Examples included Sony headphones, Govee light strips, WSU room displays and other fixed equipment. Persistent devices like Govee lights or WSU displays could be tracked across visits by anyone scanning nearby.

Bluetooth should be treated as its own security issue, not just a side note to WiFi. It has its own pairing, advertising and tracking risks. Public users should turn off Bluetooth when they are not using it, especially in crowded public spaces.

## 5. Security Misconceptions Versus Reality

### 5.1 “Public WiFi will steal your password”

This idea is outdated. Most websites and apps use HTTPS now, so normal login traffic is usually encrypted. Public WiFi can still be risky, but the old idea that anyone nearby can easily steal every password is not the main threat anymore.

### 5.2 “HTTPS solves everything”

HTTPS helps a lot, but it does not solve every wireless security issue. It protects the content between the browser and the server, but it does not hide all metadata, stop captive portal problems or prevent evil twin access points. Public networks should still be treated as untrusted.

### 5.3 “A WiFi password means the network is secure”

A password helps, but it does not automatically make a public network safe. On a shared password network, everyone with the password can still be on the same local network. WPA2 Personal protects against outsiders, but it does not separate customers from each other.

OWE is a better fit for truly public networks because it gives each session its own encryption without requiring a shared password. That makes it stronger than a fully open guest network.

### 5.4 “Captive portal login means access control”

A captive portal mostly controls web access, not wireless security. It can be useful for terms of service or session tracking, but it does not encrypt the wireless connection by itself. Users may feel safer after seeing a login page, but the actual network may still be open underneath.

### 5.5 “My MAC address is private”

MAC randomization helps, but it is not perfect. It can be turned off, older devices may not support it and some devices still leak identity through services like mDNS or Bluetooth. A private MAC address does not help much if the device name is still being broadcast.

## 6. Access Control Posture

The weakest model observed was an open network with no portal and no encryption. OneWorld Cafe fell into this category because the guest network had no WPA, no OWE and no captive portal.

The next model is an open network with a captive portal. WSU Guest fit here because the wireless medium was still open, even though users had to pass through a portal. This is better for terms of service, but it is not strong wireless security.

WPA2 Personal is stronger because it encrypts the wireless medium for people who know the password. The weakness is that everyone using the same password may still share the same local network.

OWE or Enhanced Open is better for public guest networks because it gives users encrypted sessions without needing a password. WPA2 Enterprise or WPA3 Enterprise is the strongest model because it uses individual credentials through 802.1X.

The SPARK had the strongest network in this study through eduroam. OneWorld Cafe had the weakest main guest network because it was fully open and had no visible access control.

## 7. Cross Cutting Observations

The SPARK used a mix of 2.4 GHz, 5 GHz and 6 GHz, which fits an enterprise campus environment. The 2.4 GHz band supported wider coverage and older devices, while 5 GHz and 6 GHz supported newer capacity. OneWorld Cafe mainly used 5 GHz and 2.4 GHz with no 6 GHz observed.

PMF was only strong on eduroam at The SPARK. WSU Guest and OneWorld Cafe both had PMF disabled, which means deauthentication and disassociation frames are not protected. That matters because those frames can be abused if an attacker is in radio range.

No WEP, WPA TKIP or WPA2 TKIP was observed at either location. That is a good sign because those older security methods are outdated and should not be used anymore.

The infrastructure contrast was clear. The SPARK used an enterprise style campus setup, while OneWorld Cafe used capable small business hardware but left the guest network open. The strongest operator finding is that OneWorld likely had the hardware to do better but did not configure it that way.

Bluetooth patterns were also different between the two locations. WSU had fixed institutional devices that created a steady BLE baseline, while OneWorld had consumer IoT devices like Govee lights. These persistent devices can be tracked across visits if someone is scanning nearby.

My own device name leaked through both WiFi and Bluetooth. The MacBook name appeared through mDNS on the open WiFi network and through BLE advertisements. This shows that private MAC addresses are not enough if the device still exposes its name through other services.