---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "System"
title: "FortiGuard"
pages: [4383, 4435]
---

# FortiGuard

<!-- page 4383 -->

FortiGuard services are comprised of signature packages and querying services that provide content, web security, and device security. The services are delivered through various types of FortiGuard servers that are part of the FortiGuard Distribution Network (FDN).

FortiGuard service subscriptions can be purchased and registered to your FortiGate unit. The FortiGate must be connected to the Internet in order to automatically connect to the FDN to validate the license and download FDN updates or perform real-time queries.

FortiGuard options are distributed across the following tabs:

| **Tab** | **Description** |
|---|---|
| Subscriptions | View FDN support contract information and expiration dates, expired licenses, and licenses available for purchase. Upload a license file. See Licensing in air-gap environments on page 4396. |
| FortiGuard settings | Configure update schedules, filtering, and FortiGuard server preferences. |

<!-- page 4384 -->

FortiGuard servers use Anycast. See Anycast on page 4432 and Anycast and unicast services on page 4434. See also Online security tools on page 4435.

## Subscriptions

Go to *System > FortiGuard > Subscriptions* to view the list of subscriptions, service entitlements, and license statuses. Information is organized across the following tabs:

- Licensed on page 4384

- Expired on page 4387

- Available for purchase on page 4387

### Licensed

The *System > FortiGuard > Subscriptions > Licensed* tab displays all the subscriptions, service entitlements, and licenses. Expand each subscription or entitlement to view its details. Subscriptions and licenses are organized into the following sections:

- Basic subscriptions on page 4384

- FortiGuard Security Services on page 4385

- SD-WAN and SASE Services on page 4386

- NOC & SOC on page 4387

On the *Dashboard > Status* page, the *Licenses* widget also lists the status of major entitlements. Licensed entitlement icons are green, and unlicensed entitlement icons are orange. See Status dashboard on page 148.

### Basic subscriptions

| **Subscription or service** | **FortiGuard service description** |
|---|---|
| Support FortiCare Essential FortiCare Premium FortiCare Elite |  |
| Firmware, VM, and base subscriptions Application Control Signatures Inline-CASB application definitions Device & OS identification definitions GeoIP definitions Trusted CA certificate definitions1 | The FortiCare support entitlement includes firmware and general updates that come with various default signatures and definitions, including: • Application control signatures used in application control profiles • Device & OS identification used for device detection and asset management • Virtual patch signatures used in local-in policies • Inline CASB application definitions used in inline CASB profiles • ISDB destinations that can be applied in various policies and rules • PSIRT vulnerability definitions used in security ratings |
| **Subscription or service** | **FortiGuard service description** |
| Internet service and botnet IP definitions Local protection signatures PSIRT check definitions Time zone definitions | **Note**: FortiGates with FortiCare Premium or FortiCare Elite have 3 free seats to FortiClient EMS Cloud and 3 free seats to FortiIdentity Cloud. See FortiCloud Subscriptions for details. |
| FortiConverter Hosted Service | FortiConverter service |

<!-- page 4385 -->

1 The Trusted CA certificate bundle follows Mozilla's published trusted CA list for updating its certificate bundle. To view the built-in and bundled CA certificates supported by your FortiGate, execute the command `get vpn` `certificate ca | grep ==`.

### FortiGuard Security Services

| **Entitlement** | **FortiGuard service description** |
|---|---|
| Intrusion Prevention System (IPS) IPS signatures IPS Engine Malicious URL definitions | The IPS service includes engines, databases, and definitions used in the IPS and application control profiles. In order to download updated IPS definitions, at least 1 policy with a security profile that has IPS scanning must be enabled. See Intrusion prevention on page 2827 and Application control on page 2755 for details. |

> In order to download updated IPS definitions, at least 1 policy with a security profile that has IPS scanning must be enabled.

| Advanced Malware Protection AI-based heuristic antivirus engine Antivirus definitions Antivirus engine Mobile malware signatures Botnet domain definitions Virus outbreak prevention with file checksum query | The Advanced Malware Protection service includes various engines, databases, and definitions used in the AV profile. In order to download updated AV definitions, at least 1 policy with a security profile that has Antivirus scanning must be enabled. See Antivirus on page 2536 for details. |
|---|---|

> In order to download updated AV definitions, at least 1 policy with a security profile that has Antivirus scanning must be enabled.

| File analysis with FortiGate Cloud Sandbox query AI-based Inline Malware Prevention Service | Provides Inline protection against unknown/0-day threats - holding a file for up to 50 seconds for the verdict to be returned and based on it, files can either be blocked or released. • AV profile • Send Files to FortiSandbox for Inspection • Scan strategy to Inline |
|---|---|
| AntiSpam query | Consults FortiGuard servers to help identify spammer IP address or emails, known phishing URLs, known spam URLs, known spam email checksums, and others. |
| **Entitlement** | **FortiGuard service description** |
|  | • Email filter profile • FortiGuard Spam Filtering |
| URL, DNS & Video Filtering Malicious certificate definitions DNS Filtering Video Filtering | The Web Security service includes: • FortiGuard categories used in web filter profiles • Malicious certificates used in SSL/SSH inspection profiles • FortiGuard categories used in DNS filter profiles • FortiGuard categories used in video filter profiles |
| Attack Surface Security IoT device identification definitions Outbreak check definitions Security rating and CIS compliance definitions | The Attack Surface Security service includes: • Running all the built-in free and paid security rating rules • Displaying CIS compliance information within security ratings • IoT Detection and IoT Query |
| Operational Technology (OT) Security Service OT threat definitions OT device identification definitions OT vulnerability correlation definitions & virtual patching signatures | The OT Security service includes OT-related threat definitions used in IPS and application control profiles. It also includes OT Detection Definitions and Virtual Patching Signatures used in the virtual patching profile. See Virtual patching on page 3049 for details. |
| Data Loss Prevention (DLP) Signatures DLP signatures | The Data Loss Prevention service offers a database of predefined DLP patterns such as data types, dictionaries, and sensors that are used in the DLP profile. |

<!-- page 4386 -->

### SD-WAN and SASE Services

| **Entitlement** | **FortiGuard service description** |
|---|---|
| SD-WAN Underlay Bandwidth and Quality Monitoring | SD-WAN Underlay Bandwidth and Quality Monitoring service |
| SD-WAN Overlay-as-a-Service | Delivers efficient setup and management of new SD-WAN regions via the easy-to-use FortiCloud portal. |
| SD-WAN Connector for FortiSASE Secure Private Access | Organizations with new or existing FortiGate SD-WAN deployments can provide their FortiSASE remote users with access to private resources. |
| SASE connector for FortiSASE Secure Edge Management | Extend security capabilities to all endpoints, users, and devices across the network. |

<!-- page 4387 -->

### NOC & SOC

| **Entitlement** | **FortiGuard service description** |
|---|---|
| FortiGate Cloud | FortiGate Cloud management, analysis, and log retention services |
| FortiGate Cloud Log Retention | Store and access different logs, including traffic, system, web, applications, and security events securely in the cloud. |
| FortiAnalyzer Cloud | FortiAnalyzer Cloud service |
| FortiManager Cloud | FortiManager Cloud service |
| FortiClient EMS Cloud | FortiClient EMS Cloud service |
| FortiSandbox Cloud | FortiSandbox Cloud service |
| FortiToken Cloud | FortiIdentity Cloud service |

### Expired

The *System > FortiGuard > Subscriptions > Expired* tab lists expired licenses and the date each license expired.

Contact your local reseller for subscription options.

See also License expiration on page 4397.

### Available for purchase

The *System > FortiGuard > Subscriptions > Available for purchase* tab lists subscriptions and services available for purchase.

Contact your local reseller for subscription options.

### FortiGuard AI services

FortiGuard AI services protect your network across three security pillars: data and SaaS security, AI usage, and core NGFW threat protection. Each service relies on one or more FortiGuard subscriptions. Use the tables in this topic to identify which subscription enables each capability and where to find configuration information.

To view the status of your FortiGuard subscriptions, go to *System > FortiGuard*.

FortiGuard services are available individually or in two bundles: the FortiGuard Enterprise AI Service and the FortiGuard NGFW Service. The Enterprise AI Service includes everything in the NGFW Service, plus additional services such as AI Data Protection and AI-based Inline Malware Prevention. Bundle contents can change. For the current contents of each bundle, see the *FortiGate Subscriptions and FortiGuard Bundles Ordering Guide* in Fortinet ordering guides.

<!-- page 4388 -->

### Summary

| **Pillar** | **Service** | **Description** | **Subscription** |
|---|---|---|---|
| Data and SaaS security | FortiGuard AI Data Protection | Inspects traffic to generative AI (GenAI) and SaaS applications to prevent leaks of proprietary or sensitive data. | Required for some capabilities: FortiGuard Enterprise AI Service or FortiGuard AI Data Protection Service (FortiGuard DLP Service). See Data and SaaS security on page 4388. |
| AI usage | Shadow AI visibility and control | Provides visibility and control of sanctioned and unsanctioned applications, including GenAI applications and AI agents. | No FortiGuard subscription required. See AI usage on page 4389. |
| Core NGFW | AI-based threat protection | Uses AI/ML and behavioral detection across files, web, DNS, and network traffic to detect known and zero- day threats. | Enterprise AI Service or NGFW Service |

### Data and SaaS security

FortiGuard AI Data Protection inspects traffic to GenAI and SaaS applications by using predefined pattern libraries, custom patterns, and image/OCR detection. This prevents leaks of proprietary or sensitive data when users access sanctioned or unsanctioned AI tools.

| **Capability** | **Description** | **Subscription** | **More information** |
|---|---|---|---|
| GenAI data loss prevention | Uses DLP to block sensitive uploads and prompts to public AI tools. | Not required | Protecting GenAI Access using DLP on page 2522 |
| Predefined pattern libraries | FortiGuard-managed data types, dictionaries, and sensors. | Enterprise AI Service or AI Data Protection Service (DLP Service) | FortiGuard DLP service on page 2980 |
| Confidence levels | Context-aware classification that extends coverage to paraphrased data that exact patterns miss. | Enterprise AI Service or AI Data Protection Service (DLP Service) | Assign confidence levels in FortiGuard managed DLP dictionaries on page 3028 |
| **Capability** | **Description** | **Subscription** | **More information** |
| Proximity search | Matches data based on the proximity of related terms. | Not required | Proximity search on page 3024 |
| Exact data match (EDM) | Prevents leaks of specific sensitive values, such as tokens. | Required only when EDM uses a FortiGuard predefined data type: Enterprise AI Service or AI Data Protection Service (DLP Service) | Prevent sensitive token leakage in HTTPS uploads using EDM on page 3039 |
| Image/OCR detection | Detects sensitive data in images by using optical character recognition (OCR). Requires FortiOS 8.0.1 or later. | Enterprise AI Service or AI Data Protection Service (DLP Service) | DLP with OCR-based content analysis on page 3044 |

<!-- page 4389 -->

### AI usage

Shadow AI visibility and control identifies thousands of cloud and network applications across all ports and protocols. This helps you support approved tools while discovering and governing applications that introduce risk. It also recognizes and enforces the use of corporate accounts.

| **Capability** | **Description** | **Subscription** | **More information** |
|---|---|---|---|
| GenAI visibility | Extends visibility to GenAI applications and services so you can discover where AI tools are used and reduce shadow AI risk. | Not required | FortiView AI widgets on page 186 |
| Sanctioned and unsanctioned applications | Classifies applications as sanctioned or unsanctioned by using custom classification. | Not required | Classification of application signatures on page 2775 |
| AI agent detection | Application control detects Model Context Protocol (MCP) tools and Agent-to-Agent (A2A) traffic so you can monitor the spread of AI agents in your network. | The GenAI Application Definition Database (AIAP DB) is included with the firmware (FMWR) entitlement. | Protecting GenAI access using application control on page 2517 Agentic AI protocol support on page 2530 |

FortiGate downloads the AIAP DB only when at least one firewall policy uses an application control profile.

<!-- page 4390 -->

### Core NGFW

AI-based threat protection uses AI/ML and behavioral detection across files, traffic, web, and DNS. It judges threats by their behavior rather than their appearance, which keeps pace with machine-generated variants and previously unseen patterns. Detections include MITRE ATT&CK mapping to shorten response time.

| **Capability** | **Description** | **Subscription** | **More information** |
|---|---|---|---|
| Antivirus | Scans files in transit for known malware, including mobile malware, and uses AI- based detection to identify new variants. | Enterprise AI Service or NGFW Service, or the Advanced Malware Protection (AMP) service | Antivirus on page 2536 |
| Web and DNS security | URL filtering (including links in email), IP reputation, anti-botnet and C&C blocking, DNS filtering (DNSSEC, encrypted DNS, DNS tunneling, flood and DDoS), and YouTube video filtering. | Enterprise AI Service or NGFW Service: URL and DNS Filtering, Botnet/C&C, and Video Filtering. A valid FortiGuard Web Filter license covers all three. | Web filter on page 2612 FortiGuard category- based DNS domain filtering on page 2714 Botnet C&C domain blocking on page 2717 Filtering based on FortiGuard categories on page 2694 |
| Post-transfer sandbox (zero-day detection) | Inspects files in transit and sends unknown files to cloud sandbox analysis after transfer. | Enterprise AI Service or NGFW Service, or the Advanced Malware Protection (AMP) service | Using FortiSandbox post-transfer scanning with antivirus on page 2564 |
| AI-based inline malware prevention (zero-day prevention) | Holds unknown files in transit until FortiGuard returns a real-time verdict, with MITRE ATT&CK mapping. | Enterprise AI Service or AI-based Inline Malware Prevention Service (Inline Sandbox Service) | Using FortiSandbox inline scanning with antivirus on page 2566 |
| Network intrusion prevention | Deep packet inspection and protocol analysis block known exploits, protocol abuse, and lateral movement in real time. | Enterprise AI Service or NGFW Service: IPS and Advanced Malware Protection (AMP) | Intrusion prevention on page 2827 IPS with botnet C&C IP blocking on page 2852 |

### IoT detection service

Internet of Things (IoT) detection is part of the Attack Surface Security Rating service that allows FortiGate to:

- Download an IoT Detection signature package (IOTD), which is used to detect and extract metadata of IoT devices

<!-- page 4391 -->

- Query FortiGuard IoT Query service for devices that are not detected by the local Device Database (CIDB) or by the IoT Detection signatures

- Query the FortiGuard vulnerability lookup server to look up vulnerabilities for a device

The service allows the FortiGate to accurately detect and identify connected IoT devices and to identify vulnerabilities that apply to these devices.

### Applications

A subscription to the IoT detection service provides many practical applications.

| Device information | Enable the FortiGate to obtain updated device information, store the information in the asset inventory, and display the information in various places, such as the *Dashboard > Asset and Identities* widget. |
|---|---|
| Vulnerability information | Enable the FortiGate to query and display vulnerabilities associated with a device on the *Asset and Identities* widget. |
| Allow managed FortiSwitch and FortiAP devices to query device info | Device detection is effective when devices are connected on an interface. As such, when devices are connected to managed FortiSwitch and FortiAP devices, they can utilize IoT detection to gather information about the connected devices. See FortiAP query to FortiGuard IoT service to determine device details on page 4395 for more information. See also FortiSwitch Devices Managed by FortiOS guide. |
| Perform NAC on IoT devices with vulnerabilities | NAC policies can be configured to detect devices with different levels of vulnerabilities and assign these devices dynamically to a quarantine VLAN. See OT and IoT virtual patching on NAC policies on page 3061. |
| Perform IoT Vulnerability rating check in Security Rating | Using the *Security Fabric > Security Rating* feature, perform a FortiGuard IoT Vulnerability check to identify devices with detected vulnerabilities. |
| Detect and log IoT devices in Application Control | IoT signatures are used in application control to detect and log IoT devices. In *Security Profiles > Application Signatures*, filter on the IoT category to see the list of IoT application signatures. Alternatively, view the signatures using the following command: `# get application name status \| grep IoT -B2 -A10` |

### Device detection

When device detection is enabled on an interface, FortiGate will perform passive scanning on incoming traffic to collect information about devices such as their MAC address, IP address, Operating System, Hostname, username, endpoint tags and interface in which it entered . The firewall is able to scan different protocols to obtain basic device information. FortiGates by default comes with a built-in local Device Database (CIDB) containing information about known devices which can be used to obtain more detailed information.

When the CIDB cannot identify the device, FortiGate can utilize the IoT Query service by sending some device information to the FortiGuard collection server. If a new device is detected, FortiGate obtains the results from the FortiGuard query for more information about the device.

Device detection is intended for devices directly connected to your LAN and DMZ ports. Since the IoT detection service relies on device detection, the device must be on the same Layer 2 network as the FortiGate.

<!-- page 4392 -->

### Configurations

This feature requires an Attack Surface Security Rating service license.

**FortiGate device requirements:**

The FortiGate device must be:

- Registered with FortiCare

- Connected to an anycast FortiGuard server

**How the service works:**

**1.** Enable Device Detection on an interface. **2.** FortiGate uses the interface to detect device traffic flow. **3.** Upon detecting traffic from an unknown device, FortiGate sends the device data to the FortiGuard collection server. **4.** The collection server returns data about the new device to the FortiGuard query server. **5.** If the device signature does not appear in the local Device Database (CIDB) or some fields are not complete, FortiGate queries FortiGuard for more information about the device.

To view the latest device information in the GUI, go to *Dashboard > Assets & Identities* and expand the *Assets* widget. For more information, see Asset Identity Center page on page 4989.

<!-- page 4393 -->

**To debug the IoT daemon in the CLI:**

**1.** Enable iotd real-time debugs to collect information about the communication between FortiGate and the FortiGuard server:

```
# diagnose debug application iotd -1
# diagnose debug enable
```

**2.** Optionally, disable the local device database to force all queries to go to FortiGuard.

```
# diagnose cid sigs disable
```

**3.** View the debug output. FortiGate sends the device data to the FortiGuard collection server:

```
# [iotd] recv request from caller size:61
[iotd] service:collect hostname: ip: fd:-1 request tlv_len:41
[iotd] txt(.....y...w.....Jasons-iPhone6....579=23..)
[iotd] hex(02010007017903060f77fc0203000e4a61736f6e732d6950686f6e6536020400083537393d32330cff)
[iotd] service:collect hostname:globaldevcollect.fortinet.net ip: fd:-1 got server hostname
[iotd] service:collect hostname:globaldevcollect.fortinet.net ip:173.243.138.29 fd:-1 got
server ip
[iotd] service:collect hostname:globaldevcollect.fortinet.net ip:173.243.138.29 fd:13 socket
created
[iotd] service:collect hostname:globaldevcollect.fortinet.net ip:173.243.138.29 fd:13
connecting
[iotd] fd:13 monitor event:pollout
[iotd] service:collect hostname:globaldevcollect.fortinet.net ip:173.243.138.29 fd:13 build
req packet
[iotd] service:collect hostname:globaldevcollect.fortinet.net ip:173.243.138.29 fd:13 collect
resp:1(pending)
```

The FortiGuard collection server returns new device data to the FortiGuard query server:

```
[iotd] service:query hostname:globaldevquery.fortinet.net ip:173.243.140.16 fd:17 got query
resp
[iotd] service:query hostname:globaldevquery.fortinet.net ip:173.243.140.16 fd:17 id:0 total_
len:48 header_len:16 tlv_len:32 confidence:100 mac:f8:87:f1:1f:ab:95
[iotd] service:query hostname:globaldevquery.fortinet.net ip:173.243.140.16 fd:17 remaining_
len:32 type:1 len:6
[iotd] service:query hostname:globaldevquery.fortinet.net ip:173.243.140.16 fd:17 got tlv
category:'Mobile'
[iotd] service:query hostname:globaldevquery.fortinet.net ip:173.243.140.16 fd:17 remaining_
len:24 type:2 len:6
[iotd] service:query hostname:globaldevquery.fortinet.net ip:173.243.140.16 fd:17 got tlv sub_
category:'Mobile'
[iotd] service:query hostname:globaldevquery.fortinet.net ip:173.243.140.16 fd:17 remaining_
len:16 type:3 len:5
[iotd] service:query hostname:globaldevquery.fortinet.net ip:173.243.140.16 fd:17 got tlv
vendor:'Apple'
[iotd] service:query hostname:globaldevquery.fortinet.net ip:173.243.140.16 fd:17 remaining_
len:9 type:4 len:0
[iotd] service:query hostname:globaldevquery.fortinet.net ip:173.243.140.16 fd:17 remaining_
len:7 type:5 len:3
[iotd] service:query hostname:globaldevquery.fortinet.net ip:173.243.140.16 fd:17 got tlv
os:'iOS'
[iotd] service:query hostname:globaldevquery.fortinet.net ip:173.243.140.16 fd:17 remaining_
len:2 type:6 len:0
[iotd] service:query hostname:globaldevquery.fortinet.net ip:173.243.140.16 fd:17 send query
response to caller size:48
[iotd] txt(............d0 ...Mobile..Mobile..Apple....iOS..)
[iotd] hex
(f887f11fab950000000000006430200001064d6f62696c6502064d6f62696c6503054170706c6504000503694f530
600)
[iotd] service:query hostname:globaldevquery.fortinet.net ip:173.243.140.16 fd:17 read resp:0
(good)
```

<!-- page 4394 -->
**4.** Upon completion of the FortiGuard query, the query server returns the device information including the information source (`src fortiguard`).

```
# diagnose user device list
    vd root/0  f8:87:f1:1f:ab:95  gen 26  req OUA/34
        created 503s  gen 23  seen 102s  lan  gen 7
        ip 192.168.1.110  src arp
        hardware vendor 'Apple'  src fortiguard  id 0  weight 100
        type 'Mobile'  src fortiguard  id 0  weight 100
        family 'Mobile'  src fortiguard  id 0  weight 100
        os 'iOS'  src fortiguard  id 0  weight 100
        host 'Jasons-iPhone6'  src dhcp
```

### Using FortiManager as an override server for IoT query services

FortiGate can use FortiManager as an override server for IoT query services. The FortiManager must be running 7.2.1 or later.

All IoT daemon query and collected data can be sent to a FortiManager, instead of directly to FortiGuard. This is useful when there are strict policies controlling the kind of traffic that can go to the internet.

**To send all IoT daemon query and collected data to a FortiManager in the GUI:**

**1.** Go to *System > FortiGuard > FortiGuard settings*. **2.** Under *FortiGuard servers*, set *Server preference* to one of the following:

- Prioritize public FortiGuard servers. Fall back to custom servers if needed.

- Prioritize custom servers. Fall back to public FortiGuard servers if needed. **3.** Add a custom server: **a.** Under *Custom servers*, click *Create new*. **b.** Set *Address Type* to *IPv4*. **c.** In *Address*, enter the IPv4 address for FortiManager. **d.** Click the *Type* box, select the following server types, and click *Close*.

- *IoT detection*

- *Virtual patching query* **e.** Click *OK*. The custom server is displayed.

<!-- page 4395 -->

**4.** Click *Apply*.

**To send all IoT daemon query and collected data to a FortiManager in the CLI:**

```
config system central-management
    config server-list
        edit 1
            set server-type vpatch-query iot-collect
            set server-address <x.x.x.x>
        next
    end
end
```

| **Option** | **Description** |
|---|---|
| `server-type vpatch-query` `iot-collect` | Set the FortiGuard service types: • `vpatch-query`: Virtual patch query server. • `iot-collect`: IoT device collection server. |
| `server-address <x.x.x.x>` | Enter the IPv4 address of the FortiManager. |

When vpatch-query is not configured, the following debug command will show productapi.fortinet.com as the destination server:

```
# diagnose test application ipsmonitor 45
2025-06-29 14:37:25 cloud-communication: enabled
server: productapi.fortinet.com:443
```

When vpatch-query is configured, the override server address is displayed:

```
# diagnose test application ipsmonitor 45
2025-06-29 14:39:01 cloud-communication: enabled
server: 192.168.77.121:443
```

### FortiAP query to FortiGuard IoT service to determine device details

A FortiAP collects packets from devices and queries FortiGuard with the help of the FortiGate. Device detection results are reported back to the FortiGate where this information is displayed. Querying the FortiGuard service requires an Attack Surface Security Rating service license.

The following attributes can be configured in `wireless-controller setting`:

| **Attribute** | **Description** |
|---|---|
| device-weight <integer> | Set the device upper limit of confidence (0 - 255, default = 1, 0 = disable). |
| device-holdoff <integer> | Set the device lower limit of creation time, in minutes (0 - 60, default = 5). |
| device-idle <integer> | Set the device upper limit of idle time, in minutes (0 - 14400, default = 1440). |

<!-- page 4396 -->

**To query the FortiGuard IoT service:**

```
config wireless-controller setting
    ...
    set device-weight 1
    set device-holdoff 5
    set device-idle 1440
    ...
end
# diagnose user device list
  vd root/0
             54:27:1e:e6:26:3d
                                gen 89
                                        req OUA/34
    created 70s
                 gen 86
                         seen 2s
                                  port29
                                          gen 28
    ip 10.29.1.214
                    src mac
    hardware vendor 'Asustek compute'
                                       src fortiguard
                                                      id 0
                                                            weight 21
    type 'Home & Office'
                          src fortiguard
                                          id 0
                                                weight 21
    family 'Computer'
                       src fortiguard
                                       id 0
                                             weight 21
    os 'Linux'
                src dhcp
                          id 822
                                  weight 128
    host 'test-wifi'
                      src dhcp
```

### Licensing in air-gap environments

In the Operational Technology industry, industrial equipment is critical and must not be connected to the internet. However, the equipment is still required to be protected by a firewall in this air-gap environment. Without a gateway to FortiGuard in air-gap environments, FortiGuard packages, such as AntiVirus and IPS, must be manually uploaded to the FortiGate. FortiGate licenses can be downloaded from FortiCloud and uploaded manually to the FortiGate. Administrators can also track the remaining time in the license grace period.

Manual licensing for air-gap environments is supported on FortiGate hardware appliances and FortiGate virtual machine (VM) appliances running FortiOS 7.2.0 or later. When running on a Virtual appliance, the VM licensing still needs to connect to a licensing FortiManager or FortiGuard server. See VM license on page 5543 for details

**To manually upload FortiGate licenses in the GUI:**

**1.** Register the FortiGuard license on FortiCloud. See Registration for more information. **2.** Download the product entitlement file in FortiCloud: **a.** Go to *Products > Product List*. **b.** Select the serial number of the FortiGate. The product page opens. **c.** In the *License & Key* section, click *Get The License File*. The file downloads to your device in the format `FG201E*********ProductEntitlement.lic`. **3.** In FortiOS, go to the *System > FortiGuard > Subscriptions* tab. **4.** From the *Update licenses & definitions now* dropdown, select *Upload License File*. The file explorer opens. **5.** Navigate to the product entitlement file and click *Open*. The license file uploads to the FortiGate. This operation does not require reboot. Once the upload is complete, the FortiGate shows that it is registered and licensed.

<!-- page 4397 -->

**To manually upgrade the AntiVirus Database in the GUI:**

**1.** Download the static upgrade file from FortiCloud: **a.** Go to support.fortinet.com. **b.** Go to *Download > Download FortiGuard Service Updates > FortiGate*. **c.** Select the FortiOS version from the *OS Version* dropdown. **d.** Select the file from the appropriate FortiGate product model section. The file downloads to your device. **2.** In FortiOS, go to the *System > FortiGuard > Subscriptions* tab and expand the *Advanced Malware* *Protection* widget to view the current licenses. **3.** Click the upgrade button. The *Anti-Virus Database Upgrade* pane opens. **4.** Click *Upload File*. The file explorer opens. **5.** Navigate to the static upgrade file and click *Open*. **6.** Click *OK*.

**To manually upload FortiGate licenses in the CLI:**

```
# execute restore manual-license {ftp | tftp | scp} <license file name> <server>[:port] [args]
```

**To check when the next successful license validation must occur by:**

```
# diagnose debug vm-print-license
SerialNumber: FGVM08**********
...
Last Check: Tue Sep 23 09:45:00 2026
Check Due: Thu Oct 23 09:45:00 2026
...
```

| **Option** | **Description** |
|---|---|
| `Last Check` | Time of last successful license check. |
| `Check Due` | Time by which the next successful license validation must occur. The value is calculated as 30 days after the last successful license check. |

Monitoring the remaining validation period can help prevent unexpected service disruptions due to an overdue license check.

### License expiration

The FortiGate will still function as a firewall if any or all of the FortiGuard licenses are expired. Valid FortiGuard licenses are required to receive database and signature updates, and to perform real-time or near-real-time security lookups to detect and quickly adjust your security posture for newly discovered attacks.

FortiGuard services are designed to be continuous. Any lapses in the service will require coverage back to the contract expiration date. For more information, see FortiCare/FortiGuard Renewal Continuous Service Policy.

<!-- page 4398 -->

| **License type** | **Expiration impact** |
|---|---|
| Firmware & General Updates | Application Control Signatures, Device & OS Identification, FortiGate Virtual Patch Signatures, Inline-CASB Application Definitions, Internet Service Database Definitions, and PSIRT Package Definitions continue to work, but the databases are not updated and no new signatures are added. For example, if application control is used in a firewall policy that has an internet service applied to the source or destination addresses, then the policy will continue to inspect matching traffic using the FortiGate's existing application control signatures and ISDB definitions. Application Control Signatures, Device & OS Identification, FortiGate Virtual Patch Signatures, Inline-CASB Application Definitions, Internet Service Database Definitions, and PSIRT Package Definitions are included in the base services that are included with all FortiCare support contracts See FortiGuard Security Services for details. The FortiGate will automatically schedule an upgrade to the latest patch of the current minor version. The upgrade can be postponed by one week but cannot be cancelled. See Required firmware upgrades for FortiGates with invalid support contracts or that have reached EOES on page 4226. |
| Intrusion Prevention | IPS scanning continues to work, but the IPS databases are not updated and no new signatures are added. For example, if an IPS sensor with *Block malicious URLs* enabled is used in a firewall policy, then the policy will continue to inspect matching traffic using the FortiGate's existing IPS signatures and malicious URLs database. An active IPS license is critical for stopping sophisticated and zero-day attacks, as FortiGuard IPS provides near-real-time intelligence with thousands of intrusion prevention rules to detect and block known and zero-day threats. For more information, see Intrusion prevention on page 2827. |
| Botnet IPs/Domains | IPS sensors and DNS Filter profiles with Botnet C&C configured continue to work, but the Botnet IPs and Botnet Domain databases are not updated and no new signatures are added. While Botnet IPs and Domain are listed in the Intrusion Prevention category, they are actually part of the Firmware & General Updates contract. For more information, see Botnet C&C domain blocking on page 2717 and IPS with botnet C&C IP blocking on page 2852. |
| AntiVirus | Antivirus scanning continues to work, but the antivirus database is not updated and no new signatures are added. For more information, see Antivirus on page 2536. |
| Web and DNS Filtering | Category-based Web and DNS filtering stops working, as URLs and domains are sent to FortiGuard in real-time to determine the category. By default, all web and DNS traffic is dropped. If allowing website or DNS requests when a rating error occurs is enabled, then all web and DNS traffic passes through without filtering. |
| **License type** | **Expiration impact** |
|  | If static URL or domain filtering is applied in a filter profile, those filters continue to work. Configurations where only specific URLs and domains are allowed and all others are blocked continue to work, but this is not a scalable solution blocking websites or performing category filtering. For more information, see FortiGuard filter on page 2616 and FortiGuard category-based DNS domain filtering on page 2714. |
| Email Filtering | Spam filtering stops working, as it queries the FortiGuard spam filtering server in real-time to check spammer IP addresses and emails (except those that are locally configured), phishing URLs, spam URLs, spam email checksums, and spam submissions. Anti-spam signatures are not updated. Profile options based on local spam filtering continue to work. For more information, see Email filter on page 2887. |
| Outbreak Prevention | Outbreak prevention stops working, as it uses real-time lookups to the FortiGuard Global Threat Intelligence database. For more information, see FortiGuard outbreak prevention on page 2598. |
| Security Rating & CIS Compliance | Paid security rating checks stop working. CIS security control mappings are also disabled. The Security Rating & CIS Compliance component of the Attack Surface Security Rating entitlement is required to run paid security rating checks across all of the devices in the Security Fabric. They allow rating scores to be submitted to and received from FortiGuard for network ranking. Without the Security Rating entitlement, only built-in security rating rules can be run. PSIRT-related vulnerability rules depend on the Firmware license support. For more information, see Security rating on page 5059. |
| Operational Technology (OT) Threat Definitions | OT Security Services signatures continue to work, but the database attack definitions are not updated and no new signatures are added. OT Security Services include application control and IPS signatures for OT applications and protocols. For example, if an IPS sensor enabled with OT Security Service signatures is used in a firewall policy, then the policy will continue to inspect matching traffic using the FortiGate's existing OT threat definition IPS signatures. For more information, see OT threat definitions on page 2839. |

<!-- page 4399 -->

### FortiGate GovRamp support

A GovRamp FortiGate SKU entitles the FortiGate to use dedicated FortiGuard servers located in the United States. It also entitles customers to access their support tickets through a dedicated FortiCare service located in the United States.

When you purchase a GovRamp FortiGate, you will receive a FortiGate that automatically boots up in GovRamp mode. It will contact the dedicated FortiGuard server to learn the rest of its entitlement.

<!-- page 4400 -->

All FortiGuard services that are supported by the GovRamp device are United States-based and use a specific FQDN. The FortiGuard servers only support connections through Anycast. Any unused cloud services are disabled on the FortiGate.

### Supported FortiGuard services

The following table lists supported FortiGuard services:

| **Feature or service** | **FQDN** | **IP address** |
|---|---|---|
| FortiGate firmware upgrade Contract / License Update | update.fortinetgov.com | 23.249.62.6 |
| FortiGuard Query | guardservice.fortinetgov.com | 23.249.62.16 |
| Video Query | videoquery.fortinetgov.com | 23.249.62.18 |
| SDNS | sdns.fortinetgov.com | 23.249.62.53 |
| Geo IP address Database | gip.fortinetgov.com | 23.249.62.16 |
| Device Query | devquery.fortinetgov.com | 23.249.62.16 |
| Default DNS server |  | 23.249.63.52 / 23.249.63.53 |
| Default NTP server | ntp1.fortinetgov.com ntp2.fortinetgov.com | 23.249.63.60/23.249.63.61 23.249.63.62 23.249.63.63 |

### Unsupported FortiGuard services

The following lists the unsupported FortiGuard services:

- FortiCare server connection

- Central management to FortiManager or FortiGuard

- Logging to FortiAnalyzer

- FortiSandbox (FSA) and FSA Cloud configuration

- FortiGuard DDNS service

- FortiSwitch authorization

- FortiExtender pre-authorization

- Local FortiClient EMS

- FortiClient EMS cloud

- Product API: Device vulnerability on GUI device assets

- Security fabric CSF: Configured as root

- Security fabric CSF: Configured as leaf

- Alert email - User must configure their own email server

- FortiNDR

- Email Filter query to RBL_SERVER (dnsbl.sorbs.net)

- FortiToken server connection

- Logging to FortiGate Cloud server

- SD-WAN overlay

<!-- page 4401 -->

- Activating FortiGate Cloud account

- Regular FortiGuard DNS setting

- FortiAP pre-authorization

- Security rating under Security Fabric

- Attack Surface Security Rating

The following lists FortiGuard services that are subject to limitations:

- Security Rating, FortiSwitch, FortiAP, FortiClient, FortiExplorer, and FortiNAC related automation stitch, trigger, or action

### Blocking unsupported features on GovRamp devices

When trying to enable services that are not supported on GovRamp devices, an error will be returned in the GUI and CLI. Likewise, some features are hidden in the GUI if they are disabled for GovRamp devices.

In the following example, the user attempts to enable FortiAnalyzer on a GovRamp FortiGate which is an unsupported service on GovRamp devices.

**To view GovRamp device unsupported feature errors:**

**1.** In the CLI, verify that the device has a GovRamp license:

```
# get system
status
Version: FortiGate-1101E v7.6.4,build3596,250820 (GA.F)
First GA patch build date: 240724
Current Security Level: High
Firmware Signature: certified
...
License Status: GovRAMP
...
```

**2.** Test configuring the unsupported feature in the GUI: **a.** In the GUI, go to *Security Fabric > Fabric Connectors*. **b.** Edit *Logging & Analytics*. **c.** Attempt to enable FortiAnalyzer.

An error is displayed and the *Switch Controller* feature is hidden. **3.** Test configuring the unsupported feature in the CLI: **a.** Attempt to enable FortiAnalyzer.

```
config log fortianalyzer
setting
    set status
enable
        Cannot enable FortiAnalyzer logging when GovRAMP license is used.
        node_check_object fail! for status enable
        value parse error before 'enable'
        Command fail. Return code -39
```

<!-- page 4402 -->
An error is displayed.

### AMQP-powered subscription notifications for FortiGuard

Fortinet Inc. leverages AMQP (Advanced Message Queuing Protocol) to deliver real-time update notifications to FortiGate devices. When enabled, this allows FortiGate to receive notifications directly from FortiGuard, eliminating the need for polling or persistent HTTP connections. By leveraging Fortinet Inc.'s cloud infrastructure, AMQP enables event-driven updates, reducing resource consumption and minimizing overhead. Notifications are pushed instantly to devices, ensuring proactive management and swift response to critical updates.

The AMQP client daemon, `fortimq`, connects with the cloud server, `fortimq-cloud`. It works as a proxy for other FortiOS daemons to receive real-time updates for Fortinet Inc.'s cloud infrastructure. Once FortiGuard or an account or device-level contract is updated, `fortimq-cloud` publishes notifications to the FortiGate and triggers the update procedure.

By default, `fortimq` stays idle until a feature explicitly subscribes to a topic, such as license alerts, database updates, and so on. When a subscription is created, `fortimq`:

**1.** Connects to the cloud. **2.** Delivers updates automatically. **3.** Disconnects once all subscriptions are removed.

The `fortimq` daemon requires the following pre-existing settings:

```
config system fortiguard
    set fortiguard-anycast enable
end
config system global
    set cloud-communication enable
end
```

### Features that use AMQP and fortimq

The following features subscribe to topics through the `fortimq` daemon to receive real-time, push-based updates from Fortinet's cloud infrastructure:

| **Feature** | **Description** |
|---|---|
| FortiGuard License Alerts | Subscribes to contract update notifications. When a contract is updated, `fortimq` receives a notification and triggers the contract update procedure. |
| **Feature** | **Description** |
| Database Update Notifications | Subscribes to FortiGuard database update notifications. When a new database is deployed, `fortimq` receives a notification and triggers the database update procedure. |
| Zero-day malware stream scanning | Uses the `fortimq` daemon to receive push notifications that deliver malware IOCs (Indicators of Compromise) and maintain an up-to-date malware hash database. Requires a FortiSandbox Advanced (FSAC) or FortiSandbox Advanced Plus (FSAP) license. |
| Fabric Feeds | Uses the `fortimq` update method to receive Fabric Feeds pushed from FortiAnalyzer through the Cloud AMQP server, automatically synchronizing feed intelligence with FortiGate devices linked to the same FortiCare account. Requires FortiAnalyzer 8.0.0 and later. |

<!-- page 4403 -->

FortiGuard License Alerts and Database Update Notifications are automatically created when `subscribe-update-notification` is enabled. Zero-day malware stream scanning and Fabric Feeds create their own subscriptions independently when the respective feature is enabled.

### CLI syntax

AMQP-powered subscription notifications for FortiGuard can be enabled and disabled in the CLI using the following command:

```
config system fortiguard
    set subscribe-update-notification {enable | disable}
end
```

This command automatically creates the following subscriptions:

- FortiGuard License Alerts

- Database Update Notifications

However, enabling `subscribe-update-notification` does not automatically disable persistent HTTP connections. If `persistent-connection` was manually enabled earlier, administrators should disable it after activating AMQP notifications to eliminate redundancy and reduce resource usage. Persistent HTTP connections can be disabled with the following command:

```
config system fortiguard
   set persistent-connection disable
end
```

Persistent HTTP connection is disabled by default on supported devices.

`fortimq` status can be tested using the following command:

```
diagnose test application fortimq <integer>
```

<!-- page 4404 -->
### Example

The following example demonstrates enabling AMQP-powered subscription notifications and reviewing the logs.

**To enable AMQP-powered subscription notifications for FortiGuard:**

**1.** Enable AMQP-powered subscription notifications:

```
config system fortiguard
    set subscribe-update-notification enable
end
```

**2.** Monitor `fortimq` activities:

```
# diagnose debug application fortimq -1
```

After `fortimq` starts, it will remain idle:

```
<672> 02 fortimq_event()-211: handle event: restart (start)
<672> 08 fortimq_cleanup_unbound_payload_cb()-896
<672> 04 fortimq_client_try_start_cb()-1556
<672> 02 fortimq_event()-211: handle event: start-done (start)
<672> 02 fsm_update_state()-200: update state: idle (start)
```

It will leave the idle state when a feature explicitly subscribes to a topic:

- Once a new contract is set in the FortiGate, `fortimq` will receive the following message from FortiGuard:

```
<227> 08 fortimq_handle_basic_deliver()-1044: receive msg:
  delivery tag 1, channel 1 key FGD-LIC-UPDATE.TOKYO-APAC
  {"version":"1.0","type":"device_contract","geoloca
...
handle_fortimq_lic_notify_packet[328]-version=1.0, type=device_contract
handle_fortimq_lic_notify_packet[375]-contracts[0]=[{ "serial_number": "FG201E4QXXXXXXXX",
"contract": [ "AVDB-1-06-20260711:0:1:1:0", "COMP-1-20-20260711:0:1:1:0", "DLDB-1-06-
20260711:0:1:1:0", "ENHN-1-20-20260711:0:1:1:0", "FAIS-1-06-20260711:0:1:1:0", "FCSS-1-10-
20260711:0:1:1:0", "FGSA-1-06-20260711:0:1:1:0", "FMWR-1-06-20260711:0:1:1:0", "FRVS-1-06-
20260711:0:1:1:0", "FURL-1-06-20260711:0:1:1:0", "HDWR-1-05-20260711:0:1:1:0", "IOTH-1-06-
20260711:0:1:1:0", "ISSS-1-06-20260406:0:1:1:0", "NIDS-1-06-20260711:0:1:1:0", "SBCL-1-06-
20180716:0:1:1:0", "SPAM-1-06-20260711:0:1:1:0", "SPRT-1-20-20260711:0:1:1:0", "ZHVO-1-06-
20260711:0:1:1:0" ] }]
handle_fortimq_lic_notify_packet[404]-contract[0,12]=[ISSS-1-06-20260406:0:1:1:0]
```

- Once a new FortiGuard database is deployed, `fortimq` will receive the following message from FortiGuard:

```
  3087> 08 fortimq_handle_basic_deliver()-1044: receive msg:
   delivery tag 1, channel 2 key
   {"version":"1.0","type":"package","geolocation":"T
handle_fortimq_obj_notify_packet[222]-version=1.0, type=package
handle_fortimq_obj_notify_packet[252]-version_string[0]=[07006000DBDB00100-00003.01214]
```

<!-- page 4405 -->
**3.** Review the `fortimq` status and bindings:

```
# diagnose test application fortimq 1
connection status: connected
    acct: 741008
    fqdn: qafortimq.fortinet.net
    port: 5671
    next-channel: 3
    msg count: 31
    attempts: 0
# diagnose test application fortimq 3
dump fortimq bindings:
    topic, queue, routing key, proc, pid, fd, cnt
    FGD-LIC_UPD 741008-FG201E4Q17901047 FGD-LIC-UPDATE.TOKYO-APAC updated 621 10 1
    FGD-DB-UPD FGD-DB-UPDATE-STREAM none updated 621 10 30
```

**4.** Review the results of the contract subscription: **a.** Review the push update for when the contract is triggered by the `fortimq` notification:

```
# diagnose debug application update -1
has_push_notification[690]-found notifcation for object=contract, version=00003.01214
cached_action_add[1284]-Cached action, act=00000002, add=1743727203, update=1743727203,
now=1743727207, adjust=-4.
upd_daemon[1636]-Received update notification from ForitGuard.
do_update[760]-Starting push UPDATE (not final retry)
update_status_obj[787]-ISDB contract expiry=Sun Apr
                                                    5 17:00:00 2026
upd_install_pkg[1410]-ALCI000(alci) installed successfully
```

**b.** Review the FortiGuard contract update result:

```
# diagnose test update
info
System contracts:
    ISDB,Sat Apr
                  4 2026
...
SerialNumber=FG201E4QXXXXXXXX|Contract=...*ISSS-1-06-20260406:0:1:1:0*
```

**c.** Review the event log:

```
date=2025-04-03 time=17:40:27 eventtime=1743727227516567159 tz="-0700" logid="0100041000"
type="event" subtype="system" level="notice" vd="root" logdesc="FortiGate update
succeeded" status="update" msg="Fortigate notify update fcni=yes fsci=yes alci(0.00000)
from 192.168.100.76:443"
```

**5.** Review the results of the database subscription:

<!-- page 4406 -->

**a.** Review the push update for when the database is triggered by the `fortimq` notification:

```
# diagnose debug application update -1
has_push_notification[690]-found notifcation for object=dnsbot, version=00003.01214
upd_daemon[1636]-Received update notification from ForitGuard.
do_update[760]-Starting push UPDATE (not final retry)
upd_install_pkg[1410]-DBDB001(dnsbot) installed successfully
```

**b.** Review the FortiGuard database update result:

```
# diagnose autoupdate versions
Botnet Domain Database
---------
Version: 3.01214 signed
Contract Expiry Date: Thu Jul
                               9 2026
Last Updated using notify update on Thu Apr
                                             3 16:09:22 2025
Last Update Attempt: Thu Apr
                              3 16:09:22 2025
Result: Updates Installed
```

**c.** Review the event log:

```
date=2025-04-03 time=16:09:22 eventtime=1743721762115544351 tz="-0700" logid="0100041000"
type="event" subtype="system" level="notice" vd="root" logdesc="FortiGate update
succeeded" status="update" msg="Fortigate notify update fcni=yes fsci=yes dnsbot(3.01214)
alci(0.00000) from 192.168.100.76:443"
```

**d.** Review the record of `fortimq` notification regarding the FortiGuard database:

```
# diagnose test update info
Update Notification: total 4, last received at Thu Apr
                                                       3 17:41:05 2025
        last notification:
                AVDB00201-00093.02170
                AVDB00701-00093.02170
                DBDB00100-00003.01214
                FSCI00100-00000.00000
Support contract: pending_registration=255 got_contract_info=1
    account_id=[xxxxx@fortinet.com] company=[Fortinet] industry=[Technology]
User ID: XXXXX
GeoLocation: TOKYO-APAC
```

## FortiGuard settings

On the *System > FortiGuard > FortiGuard settings* tab, configure FortiGuard updates, filtering, and FortiGuard server preference. You can also view statistics about Fortinet service communications and connection status for FortiGuard filter rating servers.

<!-- page 4407 -->

| FortiGuard updates | See for information: • Configuring FortiGuard updates on page 4407 • Using a proxy server to connect to the FortiGuard Distribution Network on page 4408 • Manual updates on page 4410 • Automatic updates on page 4411 • Scheduled updates on page 4412 • Sending malware statistics to FortiGuard on page 4413 • Update server location on page 4414 |
|---|---|
| Filtering | See Filtering on page 4415. |
| FortiGuard servers | See for information: • FortiGuard server preference on page 4416 • Using FortiManager as a local FortiGuard server on page 4422 |
| Fortinet service communications | See for information: • Cloud service communication statistics on page 4425 • Disable all cloud communication on page 4429 |
| FortiGuard Filter Rating Servers | See FortiGuard filter rating servers on page 4430. |

See also:

- FortiGate Cloud / FDN communication through an explicit proxy on page 4426

- FDS-only ISDB package in firmware images on page 4428

### Configuring FortiGuard updates

**To configure FortiGuard updates:**

**1.** Go to the *System > FortiGuard > FortiGuard settings* tab. **2.** In the *FortiGuard updates* section, configure the options for connecting and downloading definition files:

| **Immediately download** **updates** | The option can be enabled on 2U and larger hardware models when the FortiGuard are servers are connected in anycast mode. The FortiGate forms a secure, persistent connection with FortiGuard to get notifications of new updates through an HTTPS connection. The FortiGate uses the fds_notify daemon to wait for the notification, then makes another connection to the FortiGuard server to download the updates. |
|---|---|
| **Scheduled Updates** | Enable to schedule updates to be sent to the FortiGate at the specified time or automatically. See Scheduled updates on page 4412 and Automatic updates on page 4411. |
| **Improve IPS quality** | Enable to send information to the FortiGuard servers when an attack occurs. This can help keep the FortiGuard database current as attacks evolve, and improve IPS signatures. |
| **Use extended IPS signature** **package** | Enable to use the extended IPS database, that includes protection from legacy attacks, along with the regular IPS database that protects against the latest common and in-the-wild attacks. |
| **AntiVirus PUP/PUA** | Enable antivirus grayware checks for potentially unwanted applications. |
| **Update server location** | The FortiGuard update server location. See Update server location on page 4414 for details. |

<!-- page 4408 -->

**3.** Click *Apply*.

### Using a proxy server to connect to the FortiGuard Distribution Network

You can configure FortiOS to use a proxy server to connect to the FortiGuard Distribution Network (FDN).

Proxy tunneling is supported only for registration, AV, and IPS updates. For FortiGate virtual machines, proxy tunneling can also be used for license validation. For web filtering or spam filtering, UDP protocol is used on ports 53 or 8888. UDP protocol traffic cannot be directed over a proxy server, even if you are using versions of FortiOS that support web filtering over port 443.

Consider the following before configuring FortiOS to use a proxy server to connect to FDN:

- FortiOS connects to the proxy server using the HTTP CONNECT method.

- The proxy server must not inspect the HTTPS traffic used for FortiOS communication.

- FortiOS sends to the proxy server an HTTP CONNECT request that specifies the IP address and port required for the FDN connection. Authentication information is optional for the request.

- FortiOS or the proxy server must be configured to use DNS servers that resolve the addresses of FDN servers to support AV and IPS updates.

- The proxy server establishes the connection to FDN and passes information between FortiOS and FDN.

Alternatively, in a closed network without direct internet connection for web filtering or spam filtering, you can use FortiManager as a local FortiGuard server. FortiManager supports allowing FortiOS to retrieve its updates and ratings through FortiManager. See Using FortiManager as a local FortiGuard server on page 4422.

<!-- page 4409 -->

### Configuring a proxy server

Use the following syntax to configure a proxy server in the CLI:

```
config system fortiguard
    set proxy-server-ip <proxy_address>
    set proxy-server-port <proxy_port>
    set proxy-username <username>
    set proxy-password <password>
end
```

**Example: configure a proxy server**

In this example, a proxy server with IP address 10.1.1.1 is configured to listen on port TCP/3128 without authentication.

**To configure a proxy server:**

```
config system fortiguard
    set proxy-server-ip 10.1.1.1
    set proxy-server-port 3128
end
```

After configuring a proxy server, you can optionally configure FortiGate to use the FortiGuard server FQDN in the Host header of HTTP CONNECT requests.

### Configuring the host header used in proxy requests

When FortiGate communicates with FortiGuard through an upstream proxy, the proxy normally receives an HTTP CONNECT request containing the destination IP address. In some environments, administrators want the proxy to identify FortiGuard traffic using the FortiGuard server FQDN instead of the resolved IP address so that proxy policies can be based on domain names.

The proxy-fqdn-host setting causes FortiGate to prefer the FortiGuard server FQDN as the Host header in CONNECT requests when the server address is resolved through DNS.

```
config system fortiguard
    set proxy-fqdn-host {enable | disable}
end
```

| **Command** | **Description** |
|---|---|
| `proxy-fqdn-host {enable \|` `disable}` | Enable/disable preference of the FQDN as host header, if resolved by DNS, in the CONNECT request to FortiGuard servers. |

**Example: use the FortiGuard server FQDN in the host header**

In this example, `proxy-fqdn-host` is enabled on the FortiGate and a proxy server is used to connect to the FortiGuard Distribution Network (FDN).

<!-- page 4410 -->

**To enable the FortiGuard server FQDN in the Host header:**

```
config system fortiguard
    set proxy-fqdn-host enable
    set proxy-server-ip <proxy_address>
    set proxy-server-port <proxy_port>
end
```

The output from the proxy server shows that the FortiGate sends a `CONNECT` request with the FortiGuard server FQDN in the `Host` header. This allows the upstream proxy to apply rules based on the FQDN, ensuring FortiGuard traffic passes through reliably.

The FQDN will not be included in the `Host` header if the FortiGate is configured to reach FortiGuard using unicast through a proxy server or when using FortiManager as a local FortiGuard server.

### Manual updates

In order to download updated AV definitions, at least 1 policy with a security profile that has Antivirus scanning must be enabled. To download updated IPS definitions, at least 1 policy with a security profile that has IPS scanning must be enabled.

When needed, FortiGuard Distribution Network (FDN) updates can be manually uploaded.

**To manually update the signature definitions files:**

**1.** Log in to the Fortinet Support website. **2.** Go to *Support > Service Updates*.

<!-- page 4411 -->

**3.** Select your *OS Version* from the dropdown list. **4.** Locate your device in the table, and download the signature definitions files. **5.** On the FortiGate, go to *System > FortiGuard*. **6.** In the *License Information* table, locate and expand the definitions that you are updating. **7.** From the *Actions* menu in the rightmost column, select *Upgrade Database*. **8.** In the pane that opens, click *Upload*, locate the downloaded definitions file on your computer, then click *Open*. The download may take a few minutes to complete.

**9.** Click *OK*.

### AV and IPS manual updates

**To execute the update:**

```
# execute restore ips tftp nids-720-19.261.pkg 172.16.200.55
```

**To verify the manual AV and IPS package updates:**

```
# diagnose debug app updated -1
# diagnose debug enable
```

Security levels are pre-configured on the BIOS. See BIOS-level signature and file integrity checking on page 4489 and Real-time file system integrity checking on page 4494 for more information.

### Automatic updates

In order to download updated AV definitions, at least one policy with a security profile that has Antivirus scanning must be enabled. To download updated IPS definitions, at least one policy with a security profile that has IPS scanning must be enabled.

The default auto-update schedule for FortiGuard packages is daily within four hours of 1 AM.

When the schedule is set to automatic, the update interval is calculated based on the model and percentage of valid subscriptions, within one hour. For example, if a FortiGate 501E has 78% valid contracts, then based on this device model, the update schedule is calculated to be every 10 minutes. If you verify the system event logs (ID 0100041000), they are generated approximately every 10 minutes.

<!-- page 4412 -->

**To configure automatic updates in the GUI:**

**1.** Go to *System > FortiGuard > FortiGuard settings* **2.** In the *FortiGuard Updates* section, enable *Scheduled Updates* and select *Automatic*.

**3.** Click *Apply*.

**To configure automatic updates in the CLI:**

```
config system autoupdate schedule
    set status enable
    set frequency automatic
end
```

### Scheduled updates

In order to download updated AV definitions, at least 1 policy with a security profile that has Antivirus scanning must be enabled. To download updated IPS definitions, at least 1 policy with a security profile that has IPS scanning must be enabled.

Scheduling updates ensures that the virus and IPS definitions are downloaded to your FortiGate on a regular basis.

Updating definitions can cause a brief disruption in traffic that is currently being scanned while the FortiGate unit applies the new signature database. Updates should be scheduled during off-peak hours when network usage is at a minimum to ensure that network activity will not be affected by downloading the definitions files.

A schedule of once a week means any urgent updates will not be pushed until the scheduled time. If an urgent update is required, click the *Update Licenses & Definitions Now* button to manually update the definitions.

**To configure scheduled updates in the GUI:**

**1.** Go to *System > FortiGuard > FortiGuard settings* **2.** In the *FortiGuard Updates* section, enable *Scheduled Updates*.

<!-- page 4413 -->

**3.** Configure the update schedule:

**4.** Click *Apply*.

**To configure scheduled updates in the CLI:**

```
config system autoupdate schedule
    set status enable
    set frequency {every | daily | weekly}
    set time <hh:mm>
    set day <day_of_week>
end
```

### Sending malware statistics to FortiGuard

FortiGate devices periodically send encrypted antivirus, IPS, botnet IP list, and application control statistics to FortiGuard. Included with these data is the IP address and serial number of the FortiGate, and the country that it is in. This information is never shared with external parties, Fortinet Privacy Policy.

The malware statistics are used to improve various aspects of FortiGate malware protection. For example, antivirus data allow FortiGuard to determine what viruses are currently active. Signatures for those viruses are kept in the Active AV Signature Database that is used by multiple Fortinet products.Inactive virus signatures are moved to the Extended AV Signature Database (see Configuring FortiGuard updates on page 4407). When events for inactive viruses start appearing in the malware data, the signatures are moved back into the AV Signature Database.

The FortiGate and FortiGuard servers go through a 2-way SSL/TLS 1.2 authentication before any data is transmitted. The certificates used in this process must be trusted by each other and signed by the Fortinet CA server.

The FortiGate only accepts data from authorized FortiGuard severs. Fortinet products use DNS to find FortiGuard servers and periodically update their FortiGate server list. All other servers are provided by a list that is updated through the encrypted channel.

Malware statistics are accumulated and sent every 60 minutes by default.

To configure sharing this information, use the following CLI command:

```
config system global
    set fds-statistics {enable | disable}
    set fds-statistics-period <minutes>
end
```

<!-- page 4414 -->
The submission of malware data is in accordance with the Fortinet Privacy Policy. There is no sensitive or personal information included in these submissions. Only malware statistics are sent. Fortinet uses the malware statistics collected in this manner to improve the performance of the FortiGate services and to display statistics on the Fortinet Support website for customers registered FortiGate devices. Fortinet may also publish or share statistics or results derived from this malware data with various audiences. The malware statistics shared in this way do not include any customer data.

### Update server location

Administrators can specify the location of the FortiGuard update server used by FortiGate. You can set the location to only servers in the USA, only servers in the European Union (EU), or to servers with the lowest latency.

In EU locations, it can be required that certain traffic is only handled by servers located in the EU. By setting the update server location to EU only, the FortiGate will use EU domains to resolve to EU servers for FortiGuard traffic to update, URL rating, and IoT servers.

| **Server location** | **Anycast domain name** | **Non-Anycast FQDN addresses** |
|---|---|---|
| EU only | euupdate.fortinet.net euguardservice.fortinet.net | euupdate.fortiguard.net UDP: euservice.fortiguard.net HTTPS: eusecurewf.fortiguard.net |
| US only | usupdate.fortinet.net usguardservice.fortinet.net | usupdate.fortiguard.net UDP: usservice.fortiguard.net HTTPS: ussecurewf.fortiguard.net |
| Lowest latency (automatic) | globalupdate.fortinet.net globalguardservice.fortinet.net | update.fortiguard.net UDP: service.fortiguard.net HTTPS: securewf.fortiguard.net |

On hardware FortiGate devices, the default is *Lowest latency locations*. On VM devices, the default is *US only*.

**To configure the update server location in the GUI:**

**1.** Go to the *System > FortiGuard > FortiGuard settings* tab. **2.** In the *FortiGuard updates* section, set *Update server location* to *Lowest latency locations*, *US only*, or *EU* *only*.

<!-- page 4415 -->

**3.** Click *Apply*.

**To configure the update server location in the CLI:**

```
config system fortiguard
    set fortiguard-server-location {automatic | usa | eu}
end
```

### Filtering

Web filtering is used to block access to harmful, inappropriate, and dangerous web sites. See FortiGuard filter on page 2616.

Email filtering is used to detect and block spam messages. Ssee FortiGuard-based filters on page 2897.

**To configure filtering in the GUI:**

**1.** Go to *System > FortiGuard > FortiGuard settings* **2.** In the *Filtering* section, configure the settings as needed:

| **Web filter cache** | Enable/disable web filter cache, and set the amount of time that the FortiGate will store a blocked IP address or URL locally. After the time expires, the FortiGate contacts the FDN to verify the address. |
|---|---|
| **Anti-spam cache** | Enable/disable anti-spam cache, and set the amount of time that the FortiGate will store an email address locally. |
| **FortiGuard filtering services** | The protocol and port used to contact the FortiGuard servers. These options can be changed in the CLI. |
| **Filtering service availability** | The status of the filtering service. Click *Refresh* if the filtering service is not available. |
| **Request re-evaluation of a** **URL's category** | Click to re-evaluate a URL category rating on the FortiGuard web filter service. |

<!-- page 4416 -->

**3.** Click *Apply*.

**To configure filtering in the CLI:**

```
config system fortiguard
    set protocol {https | udp}
    set port {443 | 53 | 8888}
    set antispam-force-off {enable | disable}
    set antispam-cache {enable | disable}
    set antispam-cache-ttl <integer>
    set antispam-cache-mpercent <percent>
    set antispam-timeout <integer>
    set webfilter-force-off {enable | disable}
    set webfilter-cache {enable | disable}
    set webfilter-cache-ttl <integer>
    set webfilter-timeout <integer>
end
```

When anycast is enabled (by default), the protocol is HTTPS, and the port is 443.

### FortiGuard server preference

On the *System > FortiGuard > FortiGuard settings* page, use the *FortiGuard servers* section to configure FortiGuard server preference.

You can also configure the number of FortiGuard servers to use for load balancing:

```
config system fortiguard
    set load-balance-servers <integer>
end
```

**To configure the FortiGuard server preference in the GUI:**

**1.** Go to *System > FortiGuard > FortiGuard settings*. **2.** Under *FortiGuard servers*, set *Server preference* to one of the following:

<!-- page 4417 -->

| Always use public FortiGuard servers | Select for FortiGate to use only default FortiGuard servers. No custom servers are used. Hidden when central management is enabled and set to *FortiGate Cloud* in the GUI (`fortiguard` in the CLI). |
|---|---|
| Prioritize public FortiGuard servers Fall back to custom servers if needed | Select for FortiGate to prioritize public FortiGuard servers and fall back to custom servers if needed. |
| Prioritize custom servers Fall back to public FortiGuard servers if needed | Select for FortiGate to prioritize custom servers and fall back to public FortiGuard servers if needed. Hidden when *Always use public FortiGuard servers* is selected. |

**3.** Add custom servers, if using: **a.** Under *Custom servers*, click *Create new*. **b.** Set *Address Type* to *FQDN*, *IPv4*, or *IPv6*. **c.** In *Address*, enter the server address. **d.** Click the *Type* box, select one or more server types, and click *Close*. Choose from:

- *AntiVirus & IPS Updates*

- *Filtering*

- *IoT detection*

- *Virtual patching query* **e.** Click *OK*. The custom server is displayed. **f.** Repeat this step to add additional custom servers.

<!-- page 4418 -->

**4.** Click *Apply*.

### Using only public FortiGuard servers

This example describes how to configure FortiGate to use only default FortiGuard servers. No custom servers are used.

**To configure FortiGuard servers in the GUI:**

**1.** Go to *System > FortiGuard > FortiGuard settings*. **2.** Under *FortiGuard servers*, set *Server preference* to *Always use public FortiGuard servers*, and click *Apply*. **3.** In the right-side gutter, under *FortiGuard Filter Rating Servers*, click *View Details*. Only default FortiGuard servers are used. No custom servers are used.

<!-- page 4419 -->

**To configure FortiGuard servers in the CLI:**

```
config system central-management
    set include-default-servers enable
    set use-default-servers-as-main enable
end
```

### Prioritizing public FortiGuard servers

This example describes how to configure FortiGate to prioritize public FortiGuard servers and fall back to custom servers if needed.

**To configure FortiGuard servers in the GUI:**

**1.** Go to *System > FortiGuard > FortiGuard settings*. **2.** Under *FortiGuard servers*, set *Server preference* to *Prioritize FortiGuard servers*. **3.** Add one or more custom servers. **4.** Click *Apply*. **5.** In the right-side gutter, under *FortiGuard Filter Rating Servers*, click *View Details*. The custom server (172.16.200.70) is below the default FortiGuard servers.

<!-- page 4420 -->

**To configure FortiGuard servers in the CLI:**

```
config system central-management
    config server-list
        edit 1
            set server-type update
            set addr-type ipv4
            set server-address 172.16.200.60
        next
        edit 2
            set server-type rating
            set addr-type ipv4
            set server-address 172.16.200.70
        next
    end
    set include-default-servers enable
    set use-default-servers-as-main enable
end
```

### Prioritizing custom servers

This example describes how to configure FortiGate to prioritize custom servers and fall back to public FortiGuard servers if needed.

**To configure FortiGuard servers in the GUI:**

**1.** Go to *System > FortiGuard > FortiGuard settings*. **2.** Under *FortiGuard servers*, set *Server preference* to *Prioritize custom servers*. **3.** Add one or more custom servers. **4.** In the right-side gutter, under *FortiGuard Filter Rating Servers*, click *View Details*. The custom server (172.16.200.70) is above the default FortiGuard servers.

**To configure FortiGuard servers in the CLI:**

```
config system central-management
    config server-list
        edit 1
            set server-type update
            set addr-type ipv4
            set server-address 172.16.200.60
        next
        edit 2
            set server-type rating
            set addr-type ipv4
            set server-address 172.16.200.70
        next
    end
    set include-default-servers enable
    set use-default-servers-as-main disable
end
```

<!-- page 4421 -->
### Using only custom servers

This example describes how to configure FortiGate to always use custom servers.

When central management is enabled and set to *FortiGate Cloud* in the GUI (`fortiguard` in the CLI), the *Always use custom servers* option is hidden.

**To configure FortiGuard servers in the GUI:**

**1.** Go to *System > FortiGuard > FortiGuard settings*. **2.** Under *FortiGuard servers*, set *Server preference* to *Always use custom servers*. **3.** Add one or more custom servers. **4.** In the right-side gutter, under *FortiGuard Filter Rating Servers*, click *View Details*. Only custom servers are used. No default FortiGuard servers are used.

**To configure FortiGuard servers in the CLI:**

```
config system central-management
    config server-list
        edit 1
            set server-type update
            set addr-type ipv4
            set server-address 172.16.200.60
        next
        edit 2
            set server-type rating
            set addr-type ipv4
            set server-address 172.16.200.70
        next
    end
    set include-default-servers disable
end
```

<!-- page 4422 -->
### Using FortiManager as a local FortiGuard server

FortiManager can provide a local FortiGuard server with port 443 access.

Anycast FortiGuard settings force the rating process to use port 443, even with an override server. Using a unique address in the same subnet as the FortiManager access IP address, the FortiManager can provide local FortiGuard updates and rating access with a dedicated IP address and port 443.

On FortiManager, use the *Bind to IP* addresses for the update and rating services over TCP/443. The *Bind to IP* address does not need to be configured for update services if the default port was not changed to TCP/443. See Configuring network interfaces in the FortiManager Administration Guide for more information.

**To use a FortiManager as a local FortiGuard server in the GUI:**

**1.** Go to the *System > FortiGuard > FortiGuard settings* tab. **2.** Under *FortiGuard servers*, set *Server preference* to *Prioritize public FortiGuard servers* or *Prioritize custom* *servers*. **3.** In the *Custom servers* table, click *Create New*. The *Create New Override FortiGuard Server* pane opens.

**4.** Select the server address type: *IPv4*, *IPv6*, or *FQDN*. **5.** Enter the FortiManager address in the *Address* field. **6.** Select the type of server: *AntiVirus & IPS Updates*, *Filtering*, *IoT device collection*, or *Virtual patching query*. **7.** Click *OK*. **8.** Click *Create New* again to add a second override FortiManager for *Filtering*. **9.** Click *OK*, then click *Apply*.

**To use a FortiManager as a local FortiGuard server in the CLI:**

```
config system central-management
    set type fortimanager
    set fmg "172.18.37.148"
    config server-list
        edit 1
            set server-type update
            set server-address 172.18.37.150
        next
        edit 2
            set server-type rating
            set server-address 172.18.37.149
        next
    end
    set fmg-update-port 443
    set include-default-servers enable
end
```

<!-- page 4423 -->
When `fmg-update-port` is set to `443`, the update process will use port 443 to connect to the override update server, which is the local FortiGuard server in the FortiManager. If this is not set, the update process will use port 8890, and the server address setting has to be the FortiManager access IP address. Override FortiGuard services come from the server list that is the local FortiGuard server in the FortiManager, and use the traditional, non-OCSP TLS handshake. If override servers in the FortiManager are not available, the default FortiGuard servers are connected, and the anycast OCSP TLS handshake is used.

The FortiManager IP address used in `set server-address` (for example, `set server-address 172.18.37.149`) corresponds to the *Bind to IP* setting configured on the FortiManager interface.

### HA considerations

When FortiGate and FortiManager units are both in high availability (HA) clusters, and FortiGate is using FortiManager as an update server, you must configure the following secondary IP addresses:

- Configure secondary IP addresses for the service on both FortiManager units in the HA cluster

- Configure FortiGate to use the secondary FortiManager IP addresses.

In this example, the primary FortiManager unit is configured to use the secondary IP address of `10.4.1.204` for the rating service, and the secondary FortiManager unit is configured to use the secondary IP address of `10.4.1.205` for the rating service. FortiGate is configured to use the secondary IP addresses on FortiManager.

**To configure FortiManager units in an HA cluster as web filter rating servers:**

**1.** On the primary FortiManager in the HA cluster, configure a secondary IP address for the rating service: The `set rating-service-ip` is set to the secondary IP address for the rating query.

```
config system interface
    edit "port1"
        set ip 10.4.1.104 255.255.0.0
        set allowaccess ping https ssh snmp http webservice
        set serviceaccess fgtupdates fclupdates webfilter-antispam
        set rating-service-ip 10.4.1.204 255.255.0.0
        set type physical
    next
end
```

**2.** On the secondary FortiManager in the HA cluster, configure a secondary IP address for the rating service: The `set rating-service-ip` is set to the secondary IP address for the rating query.

```
config system interface
    edit "port1"
        set ip 10.4.1.105 255.255.0.0
        set allowaccess ping https ssh snmp http webservice
        set serviceaccess fgtupdates fclupdates webfilter-antispam
        set rating-service-ip 10.4.1.205 255.255.0.0
        set type physical
    next
end
```

<!-- page 4424 -->
**3.** On both the primary and secondary FortiManager units in the HA cluster, enable web filter query:

```
config fmupdate service
    set query-webfilter enable
end
```

**4.** On both the primary and secondary FortiManager units in the HA cluster, enable all web filter logs:

```
config fmupdate web-spam fgd-setting
    set wf-log all
end
```

**5.** As needed, run the `diagnose debug application fgdsvr 255` command. For additional details, use shell and run `bash$ tail -f /var/log/fgdsvr.log` to display the incoming URL queries.

**To configure FortiGate:**

**1.** On FortiGate, configure central management to use the secondary FortiManager IP addresses for the rating service: The `set rating-service-ip` is set to the secondary IP address on the primary and secondary FortiManager units in the HA cluster.

```
  config system central-management
     set type fortimanager
     config server-list
         edit 1
             set server-type update
             set server-address 10.4.1.104
         next
         edit 3
             set server-type update
             set server-address 10.4.1.105
         next
         edit 2
             set server-type rating
             set server-address 10.4.1.204
         next
         edit 4
             set server-type rating
             set server-address 10.4.1.205
         next
     end
    set include-default-servers disable
end
```

<!-- page 4425 -->
**2.** Disable Anycast:

```
config system fortiguard
    set fortiguard-anycast disable
end
```

**3.** As needed, run the following diagnose commands:

- Run `diagnose debug app urlfilter -1` to show the rating query response.

- Run `diagnose debug rating` to show the rating service information.

### Cloud service communication statistics

Fortinet service communications statistics are displayed on the *FortiGuard* page. The statistics correspond with the output from `diagnose sys service-communication`. The traffic volume values in the GUI are the sums of data from the last 24 hours.

**To view Fortinet service communications statistics:**

**1.**1. Go to the *System > FortiGuard > FortiGuard settings* tab. The *Fortinet service communications* statistics are displayed on the right side of the screen:

**2.** Enter the following CLI command:

```
# diagnose sys service-communication
FortiCare:
The last 1 hour(in bytes):
                            0 0 0 0 0 0 0 0 0 0 0 0
The last 24 hours(in bytes):
                              0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0
The last 7 days(in bytes):
                            0 0 0 0 0 0 0
FortiGuard Download:
The last 1 hour(in bytes):
                            0 648 3024 0 0 3056744 0 0 3024 0 0 3336
The last 24 hours(in bytes):
                              3066776 2960576 47616 71768 102384 68864 48224 82368 95376 70984
68048 75360 75112 83496
69848 51640 128360 20437472 99456 104384 48376 143024 25238104 73992
The last 7 days(in bytes):
                            6758344 120704952 0 0 0 0 0
FortiGuard Query:
The last 1 hour(in bytes):
                            0 10731 1622 0 0 1622 0 0 1622 0 0 1980
The last 24 hours(in bytes):
                              17577 21819 18521 18961 17309 16925 16937 18321 18614 17763
16266 17207 17775 17360 18076
 18496 18704 18848 18600 17923 17686 17935 29384 31393
The last 7 days(in bytes):
                            216220 267569 0 0 0 0 0
FortiCloud Log:
The last 1 hour(in bytes):
                            0 0 0 0 0 0 0 0 0 0 0 0
The last 24 hours(in bytes):
                              0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0
The last 7 days(in bytes):
                            0 0 0 0 0 0 0
FortiSandbox Cloud:
The last 1 hour(in bytes):
                            0 0 0 0 0 0 0 0 0 0 0 0
The last 24 hours(in bytes):
                              0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0
The last 7 days(in bytes):
                            0 0 0 0 0 0 0
FortiGuard.com:
The last 1 hour(in bytes):
                            0 0 1647 0 0 0 0 0 0 0 0 0
The last 24 hours(in bytes):
                              1647 428908 1647 318 1647 102859 318 318 1647 102859 318 318 318
104188 318 318 1647 1028
59 318 318 318 104188 318 1647
The last 7 days(in bytes):
                            642804 1100822 0 0 0 0 0
SDNS Service:
The last 1 hour(in bytes):
                            0 0 0 0 0 0 0 0 0 0 0 0
The last 24 hours(in bytes):
                              0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0
The last 7 days(in bytes):
                            0 0 0 0 0 0 0
FortiToken Registration:
The last 1 hour(in bytes):
                            0 0 0 0 0 0 0 0 0 0 0 0
The last 24 hours(in bytes):
                              0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0
The last 7 days(in bytes):
                            0 0 0 0 0 0 0
SMS Service:
The last 1 hour(in bytes):
                            0 0 0 0 0 0 0 0 0 0 0 0
The last 24 hours(in bytes):
                              0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0
The last 7 days(in bytes):
                            0 0 0 0 0 0 0
```

<!-- page 4426 -->
### FortiGate Cloud / FDN communication through an explicit proxy

Explicit proxy communication to FortiGate Cloud and FortiGuard servers from FortiGate is enabled. A proxy server can be configured in the FortiGuard settings so that all FortiGuard connections under the `forticldd` process can be established through the proxy server.

Not all FortiGuard services are supported by these proxy settings. For example, web filter service traffic to FortiGuard will not be directed to the configured proxy.

<!-- page 4427 -->

**To configure a proxy server and communicate with FortiGate Cloud though it:**

**1.** Configure FortiGate B as a proxy server:

```
config firewall proxy-policy
    edit 1
        set proxy explicit-web
        set dstintf "wan1"
        set srcaddr "all"
        set dstaddr "all"
        set service "webproxy"
        set action accept
        set schedule "always"
        set logtraffic all
        set users "guest1"
    next
end
config user local
    edit "guest1"
        set type password
        set passwd 123456
    next
end
config authentication scheme
    edit "local-basic"
        set method basic
        set user-database "local-user-db"
    next
end
config authentication rule
    edit "local-basic-rule"
        set srcaddr "all"
        set ip-based disable
        set active-auth-method "local-basic"
    next
end
```

**2.** Configure a firewall policy on FortiGate B to allow FortiGate A to get DNS resolution:

```
config firewall policy
    edit 1
        set name "dns"
        set srcintf "port18"
        set dstintf "wan1"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "DNS"
        set fsso disable
        set nat enable
    next
end
```

<!-- page 4428 -->
**3.** Configure the FortiGuard proxy settings on FortiGate A:

```
config system fortiguard
    set proxy-server-ip 10.2.2.2
    set proxy-server-port 8080
    set proxy-username "guest1"
    set proxy-password 123456
end
```

**4.** On FortiGate A, log in to FortiGate Cloud to activate the logging service:

```
execute fortiguard-log login <username> <password>
```

**5.** On FortiGate A, view the `forticldd` debug message to see the connection to the log controller through the proxy server:

```
# diagnose test application forticldd 1
```

### FDS-only ISDB package in firmware images

FortiOS firmware images include Fortinet objects in the built-in Internet Service Database (ISDB).

```
# diagnose firewall internet-service list
List internet service in kernel(global):
Internet Service Database Kernel Table: size 14974 bytes, Entry size 5844 bytes, number of index
table entries 165 number of IP range table entries 0
Group(0): Weight(15), number of entries(162)
......
```

This lightweight ISDB package allows firewall rules and policy routes that use ISDB to access FortiGuard servers to continue working after upgrading FortiOS. For example, the following policy will work after an upgrade:

```
config firewall policy
    edit 440
        set name "Fortinet Updates"
        set srcintf "port25"
        set dstintf "port1"
        set srcaddr "FortiAnalyzer" "FortiAuthenticator" "Tesla Management Interface"
"BackupFortinet" "SipFW" "ConnectVPNMgmt"
        set internet-service enable
        set internet-service-id 1245187 1245326 1245324 1245325 1245193 1245192 1245190 1245185
        set action accept
        set schedule "always"
        set logtraffic all
        set fsso disable
    next
end
```

After the FortiGate reboots after a firmware update, an automatic update will run in five minutes so that the FortiGate can get the ISDB, whether or not scheduled update is enabled.

<!-- page 4429 -->

```
# diagnose autoupdate versions | grep Internet -A 6
Internet-service Full Database
---------
Version: 7.02217 signed
Contract Expiry Date: n/a
Last Updated using manual update on Thu Mar 10 12:06:58 2022
Last Update Attempt: Thu Mar 10 12:07:27 2022
```

### Disable all cloud communication

The FortiGate communicates with various services, such as FortiGuard download and query services and FortiCloud and other cloud related services to download service packages. It also makes queries for various real-time filtering capabilities, and performs logging and synchronization tasks.

The communication statistics can be viewed in the GUI at *System > FortiGuard* on the *FortiGuard settings* tab. The statistics can also be retrieved from the CLI:

```
# diagnose sys service-communication
```

To disable these communications, use the following CLI command::

```
config system global
    set cloud-communication disable
end
```

When cloud-communication is disabled, the forticldd and updated daemons are shutdown and multiple settings are disabled.

The following settings are automatically changed:

```
config system global
    set fds-statistics disable
end
config system central-management
    set type none
    set include-default-servers disable
end
config system fortiguard
    set antispam-force-off enable
    set outbreak-prevention-force-off enable
    set webfilter-force-off enable
end
config system email-server
    set server ''
end
config system ntp
    set ntpsync disable
end
config system autoupdate schedule
    set status disable
end
config system autoupdate tunneling
    set status disable
end
config log fortiguard setting
    set status disable
end
```

<!-- page 4430 -->
To reenable cloud communications, each individual setting must be changed after running the following CLI command:

```
config system global
    set cloud-communication enable
end
```

For example, to reenable automatically connecting and logging in to FortiCloud:

```
config system fortiguard
    set auto-join-forticloud enable
end
```

To reenable the email server:

```
config system email-server
    set server "fortinet-notifications.com"
    set port 465
    set security smtps
end
```

To reenable NTP synchronization:

```
config system ntp
    set ntpsync enable
end
```

### FortiGuard filter rating servers

FortiGuard rating servers are selected based on fastest round-trip time (RTT).

On the *System > Settings > FortiGuard > FortiGuard settings* page, the *FortiGuard Filter Ratings Servers* table communicates connection status to filter rating servers. Click the *View details* button to view the same information available with the `diagnose debug rating` command.

<!-- page 4431 -->

**To view connectivity status:**

**1.** Go to *System > FortiGuard > FortiGuard settings*.

**2.** In the right-side gutter, the *FortiGuard Filter Rating Servers* displays connectivity information for each server in the following columns:

- *Server*: Displays the IP address for each server.

- *Response time*: Displays a color-coded round-trip time. The colors in the *Response time* column indicate latency:

- Green: Indicates less than or equal to 100 ms.

- Yellow: Indicates 101 - 200 ms.

- Red: Indicates 201 ms and higher. **3.** Click *Refresh* for the latest connectivity information. **4.** Click *View Details*. The following columns of information are displayed: The same information can be viewed with the `diagnose debug rating` command.

<!-- page 4432 -->

| **Column** | **Description** |
|---|---|
| IP | Displays the IP address for each server. |
| Response time | Displays a color-coded round-trip time. Used to select a server. |
| Status flags | Indicates the server status: D: Indicates the server was found through the DNS lookup of the hostname. If the hostname returns more than one IP address, all of the IP addresses are D I: Indicates the server to which the last INIT request was sent. F: The server has not responded to requests and is considered to have failed. T: The server is currently being timed. |
| Weight | Displays the calculated weight of the server. The starting weight of a server is 0 (in Anycast setups) or the time zone difference #10 (in unicast setups). The weight goes up when the requests fail and down when they succeed, and the starting weight is used as the minimum for that IP. |
| Request count | The number of requests from FortiGate to the server. |
| Current lost | The number of recent and consecutive queries without reply. |
| Total lost | The historical total number of queries without reply. The values reset when the device restarts. |

**5.** Click *Close*.

## Anycast

FortiGuard servers use Anycast addresses in order to optimize and distribute traffic across many servers. Anycast is the default access mode for FortiGates when connecting to FortiGuard which by default utilizes HTTPS and port 443.

<!-- page 4433 -->

Each type of FortiGuard servers and services have a FortiGuard domain name that resolves to a single Anycast IP address. Regardless of where the FortiGate is located, the resolution is still the same. Fortinet maintains the network in the background to ensure routes to the FortiGuard servers are optimized. In the below diagram, several servers have the same Anycast IP, but the FortiGate will connect to the one with the least hops.

### Connection and OCSP stapling

When the FortiGate connects to a FortiGuard server, it is important for it to validate the server is indeed a real FortiGuard server. Hence, FortiGuard servers provide the following security:

- The domain name of each FortiGuard service is the common name in that service's certificate, which is signed by a third-party intermediate CA.

- The FortiGuard server also applies Online Certificate Status Protocol (OCSP) stapling check, in which it attaches a time-stamped OCSP status of the server certificate from the OCSP server to the TLS response.

This ensures FortiGate can validate the FortiGuard server certificate efficiently during the TLS handshake.

The following illustrates the connection process:

FortiGate will only complete the TLS handshake with an anycast server when abort conditions are not met. Abort conditions include:

<!-- page 4434 -->

- The CN in the server's certificate does not match the domain name resolved from the DNS.

- The OCSP status is revoked or unknown.

- The issuer-CA is revoked by the root-CA.

To configure the anycast FortiGuard access mode:

```
config system fortiguard
    set fortiguard-anycast enable
end
```

If FortiGuard is not reachable via Anycast, choose between the following options to work around this issue:

**1.** Switch to other Anycast servers:

```
config system fortiguard
    set fortiguard-anycast enable
    set fortiguard-anycast-source aws
end
```

**2.** Disable Anycast and use HTTPS:

```
config system fortiguard
    set fortiguard-anycast disable
    set protocol https
    set port 8888
end
```

**3.** Disable Anycast and use UDP:

```
config system fortiguard
    set fortiguard-anycast disable
    set protocol udp
    set port 53
end
```

## Anycast and unicast services

The following services are accessed by FortiGate:

| **Service** | **Non-Anycast FQDN addresses** | **Anycast Domain name** |
|---|---|---|
| FortiGuard Object download | update.fortiguard.net | globalupdate.fortinet.net |
| Querying service (web-filtering, anti-spam ratings) over HTTPS | securewf.fortiguard.net | globalguardservice.fortinet.net |
| Querying service (web-filtering, anti-spam ratings) over UDP | service.fortiguard.net | Service only in Unicast |
| Device info Collection | Service only in Anycast | globaldevcollect.fortinet.net |
| Device info Query | Service only in Anycast | globaldevquery.fortinet.net |
| **Service** | **Non-Anycast FQDN addresses** | **Anycast Domain name** |
| FortiGate Cloud logging | logctrl1.fortinet.com | globallogctrl.fortinet.net |
| FortiGate Cloud management | mgrctrl1.fortinet.com | globalmgrctrl.fortinet.net |
| FortiGate Cloud messaging | msgctrl1.fortinet.com | globalmsgctrl.fortinet.net |
| FortiGate Cloud sandbox | aptctrl1.fortinet.com | globalaptctrl.fortinet.net |
| FortiCare registration | directregistration.fortinet.com | globalregistration.fortinet.net |
| Secure DNS | sdns.fortinet.net | globalsdns.fortinet.net |
| FortiCloud FortiClient | forticlient.fortinet.net | globalfctupdate.fortinet.net |
| FortiMobile Tokens | directregistration.fortinet.com | globalftm.fortinet.net |
| EMS cloud | forticlient- emsproxy.forticloud.com | Service only in Unicast |
| DDNS | ddns.fortinet.net | globalddns.fortinet.net |
| GeoIP | gip.fortinet.net | globalgip.fortinet.net |
| IP blocklist | ipbl.fortinet.net | N/A |

<!-- page 4435 -->

## Online security tools

FortiGuard Labs provides a number of online security tools, including but not limited to:

- **URL lookup** Enter a website address to see if it has been rated and what category and classification it is filed as. If you find a site that has been wrongly categorized, use this page to request that the site be re-evaluated: https://www.fortiguard.com/webfilter

- **Threat Encyclopedia** Browse FortiGuard Labs extensive encyclopedia of threats. Search for viruses, botnet C&C, IPS, endpoint vulnerabilities, and mobile malware: https://www.fortiguard.com/encyclopedia

- **Application Control** Browse FortiGuard Labs extensive encyclopedia of applications: https://www.fortiguard.com/appcontrol
