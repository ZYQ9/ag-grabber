---
product: "FortiAP"
version: "7.6.8"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/2eef3613-d7cf-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-7.6.8-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/7.6.8/fortiwifi-and-fortiap-configuration-guide"
chapter: "Wireless network protection"
title: "Wireless Intrusion Detection System"
pages: [340, 346]
---

# Wireless Intrusion Detection System

<!-- page 340 -->

The FortiGate Wireless Intrusion Detection System (WIDS) monitors wireless traffic for a wide range of security threats by detecting and reporting on possible intrusion attempts. When an attack is detected the FortiGate unit records a log message.

You can create a WIDS profile to enable these types of intrusion detection:

| **Intrusion Type** | **Description** |
|---|---|
| Asleap Attack | ASLEAP is a tool used to perform attacks against LEAP authentication. |
| Association Frame Flooding | A Denial of Service attack using a large number of association requests. The default detection threshold is 30 requests in 10 seconds. |
| Authentication Frame Flooding | A Denial of Service attack using a large number of association requests. The default detection threshold is 30 requests in 10 seconds. |
| Broadcasting De- authentication | This is a type of Denial of Service attack. A flood of spoofed de-authentication frames forces wireless clients to de-authenticate, then re-authenticate with their AP. |
| EAPOL Packet Flooding | Extensible Authentication Protocol over LAN (EAPOL) packets are used in WPA and WPA2 authentication. Flooding the AP with these packets can be a denial of service attack. Several types of EAPOL packets are detected: EAPOL-FAIL, EAPOL-LOGOFF, EAPOL-START, EAPOL-SUCC. |
| Invalid MAC OUI | Some attackers use randomly-generated MAC addresses. The first three bytes of the MAC address are the Organizationally Unique Identifier (OUI), administered by IEEE. Invalid OUIs are logged. |
| Long Duration | To share radio bandwidth, WiFi devices reserve channels for brief periods of time. |
| **Intrusion Type** | **Description** |
| Attack | Excessively long reservation periods can be used as a denial of service attack. You can set a threshold between 1000 and 32 767 microseconds. The default is 8200. |
| Null SSID Probe Response | When a wireless client sends out a probe request, the attacker sends a response with a null SSID. This causes many wireless cards and devices to stop responding. |
| Spoofed De- authentication | Spoofed de-authentication frames are a denial of service attack. They cause all clients to disconnect from the AP. |
| Weak WEP IV Detection | A primary means of cracking WEP keys is by capturing 802.11 frames over an extended period of time and searching for patterns of WEP initialization vectors (IVs) that are known to be weak. WIDS detects known weak WEP IVs in on-air traffic. |
| Wireless Bridge | WiFi frames with both the fromDS and ToDS fields set indicate a wireless bridge. This will also detect a wireless bridge that you intentionally configured in your network. |

<!-- page 341 -->

You can also enable advanced WIDS options from the CLI:

| **Advanced WIDS** **category** | **CLI command** | **Description** |
|---|---|---|
| Ad Hoc Network Detection | `adhoc-network` | Detects ad hoc networks that are uncontrolled and can expose clients to viruses and other security vulnerabilities. An Ad hoc network is a chain of wireless devices connected to each other without the use of an AP. |
| Ad Hoc Network Using a Valid SSID Detection | `adhoc-valid-ssid` | Detects unauthorized ad hoc networks mimicking a valid SSID that try to trick your wireless clients into connecting. |
| AirJack Detection | `air-jack` | Detects AirJack attacks. AirJack is a suite of device drivers that can force all users off an AP. |
| AP Impersonation Detection | `ap-impersonation` | Detects AP impersonation by checking the Basic Service Set Identifier (BSSID) and Extended Service Set Identification (ESSID) from the AP beacon to ensure this it is valid. |
| AP Spoofing Detection | `ap-spoofing` | Detects AP spoofing where an intruder sends forged frames pretending to come from a legitimate AP. |
| Beacon Frame Flooding | `bcn-flood` | Detects beacon frame flooding where an attacker floods the network with a large amount of beacon frames to increase the amount of processing needed on client operating systems. |
| Beacon Frame Spoofing | `beacon-wrong-` `channel` | Detects spoofed beacon packets that are modified so that the channel is different from what's advertised in the beacon frame of the AP. |
| *Block Ack Flood Detection | `block_ack-flood` | Detects Block Ack Flood, which is when an attacker sends spoofed Add Block Acknowledgment (ADDBA) request frames to an AP causing the AP to ignore valid traffic from clients. |
| Channel-Based | `chan-based-mitm` | Channel-based Man-in-the-Middle detection involves checking |
| **Advanced WIDS** **category** | **CLI command** | **Description** |
| Man-in-the-Middle Detection |  | the Channel Switch Announcement (CSA) beacon frame to make sure it comes from a legitimate AP. |
| *Invalid Client Flooding | `client-flood` | Detects Denial-of-Service (DoS) attacks to WIDS where an attacker generates a large number of invalid clients to flood and overwhelm the WIDS with fake information. |
| *CTS Flooding Detection | `cts-flood` | Detects Clear to Send (CTS) flooding where attackers send CTS frames to flood the system and prevent channel access to legitimate users. |
| Disassociation Broadcast Monitor | `disassoc-` `broadcast` | Monitors authorized clients within the network for frequent associations and disassociations that may indicate potential network dangers. |
| Disconnect Attack Monitor | `disconnect-` `station` | Monitors station activity for frequent connects and disconnects that may indicate a disconnect attack. |
| EAPOL Key Overflow Detection | `eapol-key-` `overflow` | Detects EAPOL-Key packets with a key field length over the limit. Malicious actors can overflow the key fields to trigger a DoS or to execute code. |
| FATA-JACK Detection | `fata-jack` | Detects FATA-JACK attacks. FATA-JACK is an 802.11 client DoS tool that uses spoofed authentication frames with invalid authentication algorithm numbers to disconnect targeted stations. |
| Fuzzed Beacon Detection | `fuzzed-beacon` | Detects fuzzed beacon frames with malformed Information Elements (IE). When the modified frames are retransmitted, it can cause devices to experience driver and operating system crashes, or stack-based overflows. This can leave the affected system vulnerable to arbitrary code executions. |
| Fuzzed Probe Request Detection | `fuzzed-probe-` `request` | Detects probe request frames with malformed IE's. |
| Fuzzed Probe Response Detection | `fuzzed-probe-` `response` | Detects probe response frames with malformed IE's |
| Hotspotter Attack Detection | `hotspotter-attack` | Detects Hotspotter attacks which are a type of an evil-twin attack where attackers set up a fraudulent AP broadcasting an SSID similar to a legitimate one to lure a client into connecting. Once a client connects to the fraudulent AP, they can launch security attacks on the client. |
| High Throughput 40MHz Intolerance Check | `ht-40mhz-` `intolerance` | Checks if a client has an 40MHz intolerance bit and is unable to participate in a 40 MHz BSS. The AP may have to use lower data rates instead, which can impact network performance. |
| **Advanced WIDS** **category** | **CLI command** | **Description** |
| High Throughput Greenfield Check | `ht-greenfield` | Checks if 802.11 client beacons are advertising High Throughput (HT) Greenfield mode as they cannot share the same channel as other 802.11a/b/g clients or communicate with legacy devices. These incompatibilities can cause collisions, errors, and retransmissions. |
| Invalid Address Combination Detection | `invalid-addr-` `combination` | Detects attacks were intruders use invalid broadcast or multicast MAC addresses in the source address field to make an AP transmit deauthentication and disassociation frames to its clients. |
| Malformed Association Detection | `malformed-` `association` | Detects Malformed Association attacks by checking association request frames for SSID IE tags with a null length SSID or an overflow SSID length. These malicious requests can trigger a DoS or code execution. |
| Malformed Authentication Detection | `malformed-auth` | Detects Malformed Authentication attacks by checking for unexpected values in 802.11 authentication algorithm, sequence and status code. |
| Malformed HT IE Detection | `malformed-ht-ie` | Detects Malformed HT IE attacks by checking the 802.11 management frame for malformed HT IEs which can crash some client implementations and leave them vulnerable to exploitation. |
| *NetStumbler Detection | `netstumbler` | Detects devices using NetStumbler, a popular wardriving tool that scans for networks using the 802.11b, 802.11a and 802.11g WLAN standards. It probes nearby networks and attempts to authenticate and associate with unsecured APs |
| Omerta Detection | `omerta-attack` | Detects Omerta attacks. Omerta is an 802.11 DoS tool that sends disassociation frames to all clients on a channel in response to data frames. |
| Overflow Information Elements | `overflow-ie` | Detects association request sent to an AP containing an IE with an inappropriately long length. Malicious actors can overflow the IE length to trigger a DoS or to execute code. |
| *Probe Frame Flooding | `probe-flood` | A probe flood is when an attacker floods the network with a large amount of probe requests frames to exhaust network resources. |
| *PS-Poll Flood Detection | `pspoll-flood` | Detects PS-poll flood attacks. In a PS-poll attack, an attacker spoofs the MAC address of a wireless client and floods an AP with a large number of PS-poll frames. The AP is tricked into thinking the actual wireless client is in power save mode, so the AP starts buffering frames destined to that client, which results in the client missing those data frames and becoming partially disconnected from the network. |
| **Advanced WIDS** **category** | **CLI command** | **Description** |
|  |  | PS-Poll is the power save mode used in legacy IEEE 802.11 standards. |
| Power Save DoS Attack Detection | `pwsave-dos-attack` | Monitors the power save status of clients in order to validate their state and check for abnormal behavior. |
| *****Reassociation Frame Flooding | `reassoc-flood` | A reassociation flood is a DoS attack where a large number of client association frames are sent to an AP, exhausting the AP's resources and causing legitimate clients to not be able to associate with the AP. |
| Risky Encryption Detection | `risky-encryption` | Detects networks using WEP encryption, a retired security algorithm that is considered risky and insecure. |
| *RTS Flooding Detection | `rts-flood` | Detects Requests-To-Send (RTS) flood attacks, a type of DoS attack where an attacker sends RTS frames prevent channel access to legitimate users. |
| Unencrypted Mode Detection | `unencrypted-valid` | Detects if an authorized client is passing traffic in unencrypted mode. |
| Valid Client Misassociation | `valid-client-` `misassociation` | Monitors valid (authorized) wireless clients for misassociation in the network. Misassociations occur when a valid client connects to an unsafe AP such as a rogue, external, or honeypot AP. |
| Valid SSID Misuse Detection | `valid-ssid-misuse` | Detects if an unauthorized AP is using the same SSID as an authorized network. |
| *Wellenreiter Detection | `wellenreiter` | Detects devices using Wellenreiter, a wireless network discovery and auditing tool that probes nearby networks and reveals AP and client information. |
| Windows Bridge Detection | `windows-bridge` | Detects if a Windows Bridge occurs. A Windows Bridge is when a client associated to an AP is also connected to the wired network, and has enabled bridging between these two interfaces. |
| Fast Transition Attack | `wpa-ft-attack` | Detects Fast Transition (FT) attacks. An FT attack happens when an attacker intercepts the communication between a client and an AP during the FT handshake. The attacker decrypts and forges packets that are then sent back to the client. |

<!-- page 342 -->

<!-- page 343 -->

<!-- page 344 -->

*These options can be configured with a detection window period time and a threshold value.

**To create a WIDS Profile - GUI:**

You can enable WIDS by enabling and selecting a WIDS Profile on a designated radio from a FortiAP profile.

**1.** Go to *WiFi and Switch Controller > WIDS Profiles*. **2.** Select a profile to edit or select *Create New*. **3.** Under *Intrusion Detection Settings*, enable the intrusion types you want protect against. **4.** When you are finished, click *OK*.

<!-- page 345 -->

Once you create a WIDS profile, you can enable WIDS Profile on a specified radio under a FortiAP profile.

**To create a WIDS Profile - CLI:**

```
config wireless-controller wids
  edit example-WIDS
    set rts-flood enable
    set rts-flood-time 5
    set rts-flood-thresh 10
  next
end
```

**To apply a WIDS Profile to a FortiAP - CLI:**

```
config wireless-controller wtp-profile
  edit "example-FAP-profile"
    config platform
      set type <FAP-model-number>
    end
    set handoff-sta-thresh 55
    set ap-country US
    config radio-1
      set band 802.11n
      set wids-profile "example-wids-profile"
      set vap-all disable
    end
    config radio-2
      set band 802.11ac
      set vap-all disable
    end
  next
end
```

## Rogue AP detection

The WIDS profile includes settings for detection of unauthorized (rogue) access points in your wireless network. For more information, see Monitoring rogue APs on page 357.

## WIDS client de-authentication rate for DoS attacks

As part of mitigating a Denial of Service (DoS) attack, the FortiGate sends de-authentication packets to unknown clients. In an aggressive attack, this de-authentication activity can prevent the processing of packets from valid clients. A WIDS Profile option in the CLI limits the de-authentication rate.

```
config wireless-controller wids-profile
   edit default
      set deauth-unknown-src-thresh <1-65535>
end
```

<!-- page 346 -->
The value set is a measure of the number of de-authorizations per second. 0 means no limit. The default is 10.
