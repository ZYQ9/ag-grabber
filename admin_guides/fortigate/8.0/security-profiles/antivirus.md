---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Security Profiles"
title: "Antivirus"
pages: [2536, 2612]
---

# Antivirus

<!-- page 2536 -->

An antivirus software’s primary function is to detect and stop viruses that could cause harm to your system or compromise the security of your connected devices. It can be installed on individual endpoints or it can operate as an antivirus engine (AV engine) to perform traffic inspection inside a Next Generation Firewall (NGFW).

The FortiGate’s AV engine operates by leveraging the information stored in signature databases that is updated in real-time by the FortiGuard AV services. These databases are essentially vast repositories that contain detailed profiles of known and previously unknown viruses. The AV engine cross-references these profiles with the activities and files on your system to determine if any known or previously unknown viruses are active or attempting to infiltrate your network.

The scope of threats that the antivirus engine can neutralize extends beyond just viruses. It is equipped to deal with a wide array of malicious software, often called malware. This encompasses, but is not confined to, infected files that may carry harmful code, Trojans that disguise themselves as legitimate software, worms that can replicate themselves and spread across networks, and spyware that can collect and transmit your personal information without your consent. Furthermore, inline malware prevention powered by Sandboxing and AI extends protection to even new zero-day malware found in the wild.

This section includes information about antivirus techniques and configurations:

- Antivirus introduction on page 2537

- Advanced configurations on page 2564

- Configuration examples on page 2596

<!-- page 2537 -->

## Antivirus introduction

FortiOS offers antivirus solutions in two modes: flow-based and proxy-based. Users can select the mode that best suits their needs. The default setting for a new antivirus profile is flow-based inspection, which is generally recommended unless there is a need for features specific to proxy. For more information, see Protocol comparison between antivirus inspection modes on page 2537.

FortiOS includes two preloaded antivirus profiles:

- *default*

- *wifi-default*

You can customize these profiles, or you can create your own to inspect certain protocols, remove viruses, analyze suspicious files with FortiSandbox, and apply botnet protection to network traffic. Once configured, you can add the antivirus profile to a firewall policy.

This functionality requires a subscription to FortiGuard Antivirus.

In order to download updated AV definitions, at least 1 policy with a security profile that has Antivirus scanning must be enabled.

Antivirus supports enhanced UTM protection with WebSocket traffic inspection. See Enhanced UTM protection with WebSocket traffic inspection on page 2500 for information.

### Protocol comparison between antivirus inspection modes

The following table indicates which protocols can be inspected by the designated antivirus scan modes.

|  | **HTTP** | **FTP** | **IMAP** | **POP3** | **SMTP** | **NNTP** | **MAPI** | **CIFS** | **SSH** | **WebSocket** |
|---|---|---|---|---|---|---|---|---|---|---|
| Proxy | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes* | Yes | Yes |
| Flow | Yes | Yes | Yes | Yes | Yes | Yes | No | Yes | No | No |

* Proxy mode antivirus inspection on CIFS protocol has the following limitations:

- Cannot detect infections within some archive files.

- Cannot detect oversized files.

### Other antivirus differences between inspection modes

Starting from 6.4.0, the scan mode option is no longer available for flow-based AV.

This means that AV no longer exclusively uses the default or legacy scan modes when handling traffic on flow-based firewall policies. Instead, AV in flow-based policies uses a hybrid of the two scan modes. Flow AV may use a pre-filtering database for malware detection in some circumstances as opposed to the full AV signature database in others. The scan method is determined by the IPS engine algorithm that is based on the type of file

<!-- page 2538 -->

being scanned. When handling oversized files in flow-based AV, the action can either be pass (default) or block. When the action is pass, IPS appends to-be-scan data into the AV scan buffer. If the appended file size exceeds the oversize-limit that is defined in the protocol option profile, then the AV session is cleared and the file is bypassed from AV scanning.

In contrast, proxy mode maintains the scan mode option, which can be toggled between default or legacy mode. In default mode, the WAD daemon receives the file and then decides if it can do an in-process scan of the file in simple AV configuration scenarios. If the file is in an oversized archive that is supported by the stream-based decompressor, then it is sent to stream-based scan for best effort inspection. Stream-based scan decompresses and scans the entire archive without archiving the file. If the file is not supported by stream-based scan, then it is buffered and then sent to the scanunit daemon for inspection on content that is under the oversize limit.

In legacy mode, stream-based scanning is disabled, so oversized archive files and files that cannot be handled by WAD in-process scan are buffered and sent to the scanunit daemon for processing.

### Antivirus techniques

The security of digital systems is a top priority for organizations. A range of techniques and tools are employed to ensure the integrity and reliability of these systems.

The following table describes some of the industry standard techniques that are used for Antivirus protection, and if they can be configured in the GUI or CLI.

| **Technique** | **Description** | **GUI** | **CLI** |
|---|---|---|---|
| Signature-based detection | Antivirus scan detects and compares malicious file against virus signatures database. The FortiGuard Antivirus Service uses content pattern recognition language (CPRL), which is more efficient and accurate than traditional signature-based detection methods. | ✓ | ✓ |
| Content Disarm and Reconstruction (CDR) | CDR sanitizes Office, OpenOffice, PDF, RTF, and XLSB files by removing active content and active media, preserving only the text. See Content disarm and reconstruction on page 2539 for more information. | ✓ | ✓ |
| Virus Outbreak Prevention (VOS) | VOS enhances FortiGate's antivirus database with third-party malware hashes. It checks file hashes against FortiGuard's database. See Virus outbreak prevention on page 2539 for more information. | ✓ | ✓ |
| Zero-day malware stream scanning | Enables real-time delivery of malware IOCs (Indicators of Compromise) to FortiGate devices using the fortimq daemon and notifications, eliminating the need for frequent cloud polling and reducing server load. See Zero-day malware stream scanning on page 2600 for more information. | ✓ | ✓ |
| External Malware Block List | Users can add their own malware signatures to an external list. See External malware block list on page 2540 for more information. | ✓ | ✓ |
| **Technique** | **Description** | **GUI** | **CLI** |
| EMS External Feed | FortiGate receives malware feeds from FortiClient EMS, which itself gathers detected malware hashes from FortiClients. See EMS external feed on page 2540 for more information. | ✓ | ✓ |
| Behavior-based detection | Submit suspected malicious files to FortiSandbox for inspection. See Using FortiSandbox post-transfer scanning with antivirus on page 2564 and Using FortiSandbox inline scanning with antivirus on page 2566 for more information. | ✓ | ✓ |
| CIFS Scanning | File filtering and antivirus scanning on Common Internet File System (CIFS) traffic is supported. See CIFS support on page 2587 for more information. | ✓ | ✓ |
| Heuristic Analysis | Identify malicious files such as Windows Portable Executables (PEs) to combat zero-day attacks. See AI-based malware detection on page 2540 for more information. |  | ✓ |
| AI/ML, behavioral, and human analysis | Helps identify, classify, and respond to threats. See Using FortiNDR inline scanning with antivirus on page 2582 for more information. | ✓ | ✓ |

<!-- page 2539 -->

See Configuring an antivirus profile on page 2541 and Testing an antivirus profile on page 2544 for more information.

### Content disarm and reconstruction

Content disarm and reconstruction (CDR) allows the FortiGate to sanitize Microsoft Office documents and PDF files (including those that are in ZIP archives) by removing active content, such as hyperlinks, embedded media, JavaScript, macros, and so on from the files (disarm) without affecting the integrity of its textual content (reconstruction).

CDR is supported on HTTP, SMTP, POP3, and IMAP.

HTTP GET is supported, but not HTTP POST. SMTP splice and client-comfort mode are not supported. CDR does not support flow-based inspection modes.

It allows network administrators to protect their users from malicious document files. See Content disarm and reconstruction on page 2596 for a configuration example.

### Virus outbreak prevention

FortiGuard VOS allows the FortiGate antivirus database to be supplemented with third-party malware hash signatures curated by FortiGuard. This allows VOS to manage zero-day threats effectively. The hash signatures are obtained from FortiGuard's Global Threat Intelligence database. Any signature that is added to FortiGuard becomes immediately active, eliminating the need to wait for AVDB (antivirus database) update. The AVDB queries FortiGuard with the hash of a scanned file. If FortiGuard returns a match, the scanned file is deemed to be malicious. Enabling the AV engine scan is not required to use this feature.

<!-- page 2540 -->

FortiGuard VOS can be used in both proxy-based and flow-based policy inspections across all supported protocols.

The FortiGate must be registered with a valid FortiGuard outbreak prevention license.

See FortiGuard outbreak prevention on page 2598 for a configuration example.

### External malware block list

The external malware block list allows users to add their own malware signatures in the form of MD5, SHA1, and SHA256 hashes. The FortiGate's antivirus database retrieves an external malware hash list from a remote server and polls the hash list every n minutes for updates. Enabling the AV engine scan is not required to use this feature.

The external malware block list can be used in both proxy-based and flow-based policy inspections, but it is not supported in AV quick scan mode.

Note that using different types of hashes simultaneously may slow down the performance of malware scanning. It is recommended to use one type of hash.

See External malware block list on page 2607 and Malware hash external feed on page 5324 for more details and configuration examples.

### EMS external feed

A FortiGate can pull malware external feeds from FortiClient EMS, which in turn receives malware hashes detected by FortiClients. The malware hash can be used in an antivirus profile when AV scanning is enabled with block or monitor actions. This feature is supported in proxy and flow mode.

If an external malware blocklist and the FortiGuard outbreak prevention database are also enabled in the antivirus profile, the checking order is: AV local database, EMS external feed, external malware blocklist, FortiGuard outbreak prevention database. If the EMS external feed and external malware blocklist contain the same hash value, then the EMS infection will be reported if both of them are blocked.

See Malware external feed from EMS on page 2585 for more details and configuration examples.

### AI-based malware detection

The AV Engine AI malware detection model integrates into regular AV scanning to help detect potentially malicious files, such as malicious Windows Portable Executables or ELF files, in order to mitigate zero-day attacks. Previously, this type of detection was handled by heuristics that analyzed file behavior. With AV Engine AI, the module is trained by FortiGuard AV against many malware samples to identify file features that make up the malware. The AV Engine AI package can be downloaded by FortiOS via FortiGuard on devices with an active AV subscription. The machine-learning-detection setting is enabled by default at a per-VDOM level. Files detected by the AV Engine AI are identified with the W32/AI.Pallas.Suspicious virus signature.

<!-- page 2541 -->

**To configure machine learning-based malware detection:**

```
config antivirus settings
     set machine-learning-detection {enable| monitor | disable}
end
```

FortiGuard provides several sample files to test the AV configuration on the FortiGate, which are available to download from https://www.fortiguard.com/sample-files. Test the AI-based malware detection feature by downloading *AI Sample* file. See Example 2: AI sample file on page 2548.

### Configuring an antivirus profile

In an antivirus profile, the FortiGate can be configured to apply antivirus protection to HTTP, FTP, IMAP, POP3, SMTP, CIFS, and NNTP sessions. Proxy-based profiles also support MAPI and SSH. Antivirus inspection prevents potentially unwanted and malicious files from entering the network. Antivirus profiles include multiple different functions, such as scanning files for virus signatures, scanning for advanced persistent threats, checking external malware hash lists and external feeds, and others. Malicious files can be blocked or monitored, and can be quarantined. Some antivirus profile options require a license and/or other Fortinet products. Some antivirus profile options can only be configured in the CLI (refer to the FortiOS CLI Reference).

The feature set setting (proxy or flow) in the antivirus profile must match the inspection mode setting (proxy or flow) in the associated firewall policy. For example, a flow-based antivirus profile must be used with a flow-based firewall policy.

**To configure an antivirus profile:**

**1.** Go to *Security Profiles > AntiVirus* and click *Create New*. **2.** Configure the following settings:

| *Name* | Enter a unique name for the profile. |
|---|---|
| *Comments* | Enter a comment (optional). |
| *AntiVirus scan* | Enable one or more protocols for inspection, then enable *AntiVirus scan* for the selected protocols with a specified action. • *Block*: block the malicious traffic. • *Monitor*: log malicious traffic and allow it to pass inspection. |
| *Feature set* | Select the feature set for the profile. The feature set mode must match the inspection mode used in the associated firewall policy. • *Flow-based* • *Proxy-based* Additional options are available in proxy-based mode and are identified in the GUI with a *P* icon. See Inspection mode feature comparison on page 2496 for more details. If the *Feature set* option is not visible, enter the following in the CLI: `config system settings` |
|  | `set gui-proxy-inspection enable` `end` |
| *Inspected Protocols* | Enable to inspect the protocol for session inspection: HTTP, SMTP, POP3, IMAP, FTP, and CIFS. Disabled protocols are not inspected. MAPI and SSH can be inspected in proxy-based mode. |
| *APT Protection Options* | This section includes options available with FortiGuard to mitigate advanced persistent threats (APT) in file-based attacks. |
| *Content Disarm and* *Reconstruction* | This option is available in proxy-based mode when at least one protocol is enabled for inspection and *AntiVirus scan* is enabled. See Content disarm and reconstruction on page 2539 for more details. |

| *Allow transmission* *when an error* *occurs* | Enable to allow traffic to pass when an inspection error occurs. Disable to block traffic when an inspection error occurs. |
|---|---|
| *Original File* *Destination* | Specify how to quarantine files processed by content disarm and reconstruction. • *FortiSandbox*: quarantine files on FortiSandbox. The FortiSandbox must be enabled. See Using FortiSandbox post-transfer scanning with antivirus on page 2564 for more details. • *File Quarantine*: quarantine files on FortiGate models with a hard disk. • *Discard*: discard suspicious files. |

| *Treat Windows executables in* *email attachments as viruses* | Enable to deem all Windows executable files located in email traffic as viruses. |
|---|---|
| *Send Files to FortiSandbox for* *Inspection* | Enable to send files to FortiSandbox for inspection. The FortiSandbox must be enabled. |

| *Scan strategy* | FortiSandbox scans files inline for flow-based mode (*Inline*) and after the file transfer is complete for proxy-based mode (*Post Transfer*). See Using FortiSandbox inline scanning with antivirus on page 2566 and Using FortiSandbox post-transfer scanning with antivirus on page 2564 for more details. |
|---|---|
| *File types* | Specify which files to FortiSandbox for inspection. • *Suspicious Files Only*: only send suspicious files to FortiSandbox for inspection. • *All Supported Files*: send all supported files to FortiSandbox for inspection. |
| *Do not submit files* *matching types* | Click the *+* to exclude certain file types from being sent to FortiSandbox. |
| *Do not submit files* *matching file name* *patterns* | Click the *+* to enter a wildcard pattern to exclude files from being sent to FortiSandbox. |
| *Use FortiSandbox database* | Enable to use the signature database from FortiSandbox. The FortiSandbox must be enabled. |
| *Send files to FortiNDR for* *inspection* | This option is available in proxy-based mode when at least one protocol is enabled for inspection, *AntiVirus scan* is enabled, and FortiNDR is enabled. See Using FortiNDR inline scanning with antivirus on page 2582 for more details. |
| *Include mobile malware* *protection* | Enable to use the mobile malware protection database from FortiGuard for content scanning. |
| *Quarantine* | This option is available when at least one protocol is enabled for inspection and *AntiVirus scan* is enabled. Enable to quarantine infected files. See also Downloading quarantined files in archive format on page 2611. |
| *Virus Outbreak Prevention* | This section includes options available with the FortiGuard Virus Outbreak Protection Service (VOS). See Virus outbreak prevention on page 2539 and FortiGuard outbreak prevention on page 2598 for more details. |
| *Use FortiGuard outbreak* *prevention database* | Enable to use the outbreak prevention database that is available with Advanced Malware Protection on FortiGuard. A license is required. • *Block*: block the malicious traffic. • *Monitor*: log malicious traffic and allow it to pass inspection. |
| *Use 0-day malware stream* *scanning* | Enable to use real-time delivery of malware IOCs to FortiGate devices using fortimq daemon. • *Block*: block the malicious traffic. • *Monitor*: log malicious traffic and allow it to pass inspection. See Zero-day malware stream scanning on page 2600 for more details. |
| *Use external malware block* *list* | Enable to use one or more external blocklist file hashes. • *Block*: block the malicious traffic. • *Monitor*: log malicious traffic and allow it to pass inspection. • *All*: use all malware block lists. • *Specify*: select specific malware block lists. See External malware block list on page 2540and Malware hash external feed on page 5324 for more details. |
| *Use EMS external feed* | This option is available when at least one protocol is enabled for inspection and *AntiVirus scan* is enabled. Enable to use malware external feeds from FortiClient EMS. A FortiClient EMS Fabric connector with EMS external feed enabled is required. See EMS external feed on page 2540 for more details. |

<!-- page 2542 -->

<!-- page 2543 -->

**3.** Click *OK*.

<!-- page 2544 -->

### Protocol options

When applying an antivirus profile to a firewall policy, the protocol options profile defines parameters for handling protocol-specific traffic. These parameters affect functions such as the port mapping for inspecting each protocol, whether to log or block oversized files when performing AV scanning, enabling comfort client, and more. Protocol options profiles are configured by going to *Policy & Objects > Protocol Options*, or in the CLI under `config firewall profile-protocol-options`. See Protocol options on page 2382 for more information.

### Scan mode

In proxy-based antivirus profiles, the scan mode can be set to either default or legacy. This setting can only be configured in the CLI. See Proxy mode stream-based scanning on page 2556 for more information.

**To configure the scan mode:**

```
config antivirus profile
    edit <name>
        set feature-set proxy
        set scan-mode {default | legacy}
    next
end
```

### Testing an antivirus profile

Antivirus (AV) profiles can be tested using various file samples to confirm whether AV is correctly configured. In this topic, an AV profile is configured, applied to a firewall policy, and a user attempts to download sample virus test files hosted on eicar.org and fortiguard.com.

Different sample files are used to verify different features on the AV profile. The expectation is these files must be blocked by the AV profile, and the user should be presented with a block page.

| **File** | **Test case** |
|---|---|
| EICAR test file | A plain text EICAR test file (hosted on eicar.org over a HTTPS connection) to test basic AV scanning on the FortiGate using deep inspection. |
| AI sample file | A machine learning sample file to test AI-based malware detection on the FortiGate. |
| Virus outbreak (VO) sample file | A zero-day sample virus file to test the outbreak prevention feature of the AV profile. |
| Behavioral-based samples | Files that are detected by a sandbox. This requires FortiSandbox integration with the FortiGate. |

For the following AV test cases, the test PC has an IP of 192.168.1.110/24 and is connected to the internal1 interface. It accesses the internet through the wan1 interface.

<!-- page 2545 -->

### Configuring the AV profile

The *default* AV profile is used, and the *Use FortiGuard outbreak prevention database* setting is enabled with the action set to block.

**To configure the AV profile:**

**1.** Go to *Security Profiles > AntiVirus* and edit the *default* profile. **2.** In the *Virus Outbreak Prevention* section, enable *Use FortiGuard outbreak prevention database* and select *Block*. See FortiGuard outbreak prevention on page 2598 for more information about this setting. **3.** Configure the other settings as needed (see Configuring an antivirus profile on page 2541). **4.** Click *OK*.

By default, the FortiOS AV Engine has AI-based malware detection enabled (`set machine-learning-detection` `enable`) . The AV Engine AI malware detection model integrates into regular AV scanning to help detect potentially malicious Windows Portable Executables (PEs) in order to mitigate zero-day attacks. See AI-based malware detection on page 2540 for more information.

**To verify the status of the AV Engine AI contract:**

```
# diagnose autoupdate versions | grep AI -A6
AI/Machine Learning Malware Detection Model
---------
Version: 2.12588 signed
Contract Expiry Date: Tue Jul
                               9 2024
Last Updated using scheduled update on Tue Sep
                                                5 08:23:15 2023
Last Update Attempt: Tue Sep
                              5 09:23:00 2023
Result: No Updates
```

### Configuring the SSL SSH profile and firewall policy

The PC will be accessing and downloading the test files using HTTPS from the EICAR and the FortiGuard websites. Since HTTPS traffic is encrypted traffic, in order for the FortiGate to scan the encrypted traffic and inspect it for viruses and malware, it should act as the machine-in-the-middle to decrypt this communication and then re-encrypt it to send it to the website. Deep inspection must be enabled in the SSL SSH profile that will be applied to the firewall policy (see Deep inspection on page 3071). The *custom-deep-inspection* profile is modified to remove the *fortinet* FQDN address from the exemption list.

**To configure the SSL SSH profile:**

**1.** Go to *Security Profiles > SSL/SSH Inspection* and edit the *custom-deep-inspection* profile. **2.** In the *Exempt from SSL Inspection* section, locate the *fortinet* FQDN entry in the *Addresses* field, and click the *X* to delete it. **3.** Click *OK*.

**To configure the firewall policy:**

**1.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **2.** Configure the following settings:

<!-- page 2546 -->

| *Name* | *To Internet* |
|---|---|
| *Incoming Interface* | *internal1* |
| *Outgoing Interface* | *wan1* |
| *AntiVirus* | Enable and select *default*. |
| *SSL Inspection* | Select *custom-deep-inspection*. |

**3.** Configure the other settings as needed (see Firewall policy on page 2109).

The feature set setting (proxy or flow) in the antivirus profile must match the inspection mode setting (proxy or flow) in the associated firewall policy. For example, a flow-based antivirus profile must be used with a flow-based firewall policy.

**4.** Click *OK*.

### Example 1: EICAR test file

EICAR hosts anti-malware test files, which are available to download from https://www.eicar.org/download-anti-malware-testfile.

**To test the AV profile with the EICAR test file:**

**1.** On the PC, go to the EICAR website and download the *eicar.com* file. **2.** The download attempt is blocked by the FortiGate’s *default* AV profile, and a block page appears in the PC's browser.

**3.** Check the antivirus statistics on the FortiGate, `HTTP virus detected` increases by one:

<!-- page 2547 -->

```
# diagnose ips av stats show
 AV stats:
 HTTP virus detected: 1
 HTTP virus blocked: 0
 SMTP virus detected: 0
 SMTP virus blocked: 0
 POP3 virus detected: 0
 POP3 virus blocked: 0
 IMAP virus detected: 0
 IMAP virus blocked: 0
 NNTP virus detected: 0
 NNTP virus blocked: 0
 FTP virus detected: 0
 FTP virus blocked: 0
 SMB virus detected: 0
 SMB virus blocked: 0
```

**4.** Check the antivirus statistics using an SNMP walk:

```
root:~# snmpwalk -c public -v 1 10.1.100.6 1.3.6.1.4.1.12356.101.8.2.1.1
 iso.3.6.1.4.1.12356.101.8.2.1.1.1.1 = Counter32: 2
                                                    (fgAvVirusDetected)
 iso.3.6.1.4.1.12356.101.8.2.1.1.2.1 = Counter32: 1
                                                    (fgAvVirusBlocked)
 iso.3.6.1.4.1.12356.101.8.2.1.1.3.1 = Counter32: 1
                                                    (fgAvHTTPVirusDetected)
 iso.3.6.1.4.1.12356.101.8.2.1.1.4.1 = Counter32: 0
 iso.3.6.1.4.1.12356.101.8.2.1.1.5.1 = Counter32: 0
 iso.3.6.1.4.1.12356.101.8.2.1.1.6.1 = Counter32: 0
 iso.3.6.1.4.1.12356.101.8.2.1.1.7.1 = Counter32: 0
 iso.3.6.1.4.1.12356.101.8.2.1.1.8.1 = Counter32: 0
 iso.3.6.1.4.1.12356.101.8.2.1.1.9.1 = Counter32: 0
 iso.3.6.1.4.1.12356.101.8.2.1.1.10.1 = Counter32: 0
 iso.3.6.1.4.1.12356.101.8.2.1.1.11.1 = Counter32: 0
 iso.3.6.1.4.1.12356.101.8.2.1.1.12.1 = Counter32: 0
 iso.3.6.1.4.1.12356.101.8.2.1.1.13.1 = Counter32: 0
 iso.3.6.1.4.1.12356.101.8.2.1.1.14.1 = Counter32: 0
 iso.3.6.1.4.1.12356.101.8.2.1.1.15.1 = Counter32: 0
 iso.3.6.1.4.1.12356.101.8.2.1.1.16.1 = Counter32: 0
 iso.3.6.1.4.1.12356.101.8.2.1.1.17.1 = Counter32: 0
 iso.3.6.1.4.1.12356.101.8.2.1.1.18.1 = Counter32: 0
 iso.3.6.1.4.1.12356.101.8.2.1.1.19.1 = Counter32: 0
 iso.3.6.1.4.1.12356.101.8.2.1.1.20.1 = Counter32: 0
 iso.3.6.1.4.1.12356.101.8.2.1.1.21.1 = Counter32: 0
 iso.3.6.1.4.1.12356.101.8.2.1.1.22.1 = Counter32: 0
```

**5.** Verify the AV log. **a.** In the GUI, go to *Log & Report > Security Events* and select the *AntiVirus* card. Select the log entry and click *Details*.

<!-- page 2548 -->

**b.** In the CLI, enter the following:

```
# execute log filter category 2
# execute log display
date=2023-08-30 time=14:51:26 eventtime=1693432286598227820 tz="-0700" logid="0211008192"
type="utm" subtype="virus" eventtype="infected" level="warning" vd="root" policyid=1
poluuid="c65fa590-4758-51ee-4d28-f2cc75f14979" policytype="policy" msg="File is infected."
action="blocked" service="HTTPS" sessionid=15797 srcip=192.168.1.110 dstip=89.238.73.97
srcport=64641 dstport=443 srccountry="Reserved" dstcountry="Germany" srcintf="internal1"
srcintfrole="undefined" dstintf="wan1" dstintfrole="wan" srcuuid="ab8d1c24-30b1-51ee-138a-
f7be846c205d" dstuuid="ab8d1c24-30b1-51ee-138a-f7be846c205d" proto=6 direction="incoming"
filename="eicar.com" quarskip="Quarantine-disabled" virus="EICAR_TEST_FILE"
viruscat="Virus" dtype="av-engine" ref="http://www.fortinet.com/ve?vn=EICAR_TEST_FILE"
virusid=2172 url="https://secure.eicar.org/eicar.com" profile="default" agent="Mozilla/5.0
(Windows NT 10.0; Win64; x64; rv:109.0) Gecko/20100101 Firefox/116.0" httpmethod="GET"
referralurl="https://www.eicar.org/"
analyticscksum="275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f"
analyticssubmit="false" crscore=50 craction=2 crlevel="critical"
```

**6.** Optionally, reset the antivirus statistics to zero:

```
# diagnose ips av stats clear
```

See CLI troubleshooting cheat sheet for log gathering, analysis, and troubleshooting.

### Example 2: AI sample file

FortiGuard provides several sample files to test the AV configuration on the FortiGate, which are available to download from https://www.fortiguard.com/sample-files.

<!-- page 2549 -->

**To test the AV profile with the AI sample file:**

**1.** On the PC, go to the FortiGuard website and download the *AI Sample* file. **2.** The download attempt is blocked by the FortiGate’s *default* AV profile, and a block page appears in the PC's browser.

The file is blocked due to AI-based malware detection and will be logged. Files detected by the AV Engine AI are identified with the W32/AI.Pallas.Suspicious virus signature in the AV logs. **3.** Verify the AV log. **a.** In the GUI, go to *Log & Report > Security Events* and select the *AntiVirus* card. Select the log entry and click *Details*.

**b.** In the CLI, enter the following:

<!-- page 2550 -->

```
# execute log filter category 2
# execute log display
date=2023-08-30 time=17:28:57 eventtime=1693441737721077640 tz="-0700" logid="0211008192"
type="utm" subtype="virus" eventtype="infected" level="warning" vd="root" policyid=1
poluuid="c65fa590-4758-51ee-4d28-f2cc75f14979" policytype="policy" msg="File is infected."
action="blocked" service="HTTPS" sessionid=1179 srcip=192.168.1.110 dstip=209.52.38.129
srcport=63117 dstport=443 srccountry="Reserved" dstcountry="Canada" srcintf="internal1"
srcintfrole="undefined" dstintf="wan1" dstintfrole="wan" srcuuid="6c43f8d6-478a-51ee-95d8-
31177232e869" dstuuid="6c43f8d6-478a-51ee-95d8-31177232e869" proto=6 direction="incoming"
filename="ai_sample1" quarskip="Quarantine-disabled" virus="W32/AI.Pallas.Suspicious"
viruscat="Virus" dtype="av-engine"
ref="http://www.fortinet.com/ve?vn=W32%2FAI.Pallas.Suspicious" virusid=8187637
url="https://filestore.fortinet.com/fortiguard/test-files/ml/ai_sample1" profile="default"
agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:109.0) Gecko/20100101 Firefox/117.0"
httpmethod="GET" referralurl="https://www.fortiguard.com/"
analyticscksum="7057e364dbf09b6de7a6cc152b8967e50ed86a0edf97cfd2e88b142ac41873f0"
analyticssubmit="false" crscore=50 craction=2 crlevel="critical"
```

**4.** Verify the AV (scanunit daemon) real-time debug:

```
# diagnose sys scanunit debug
                               all
# diagnose sys scanunit debug level verbose
su 4655 req vfid 0 id 2 ep 0 new request from ipsengine pid 4998, size 4096, fwd-pol 1,
oversize 0, url-exempt 0x0, ff-done 0, partial-data 0, dir srv->clt, http-block 0
su 4655 job 157 req vfid 0 id 2 ep 0 received; ack 157, data type: 2
su 4655 job 157 request info:
su 4655 job 157
                  client N/A server N/A
su 4655 job 157
                  object_name 'ai_sample1'
su 4655 job 157 heuristic scan enabled
su 4655 job 157 enable databases 0f (core avai mmdb extended)
su 4655 job 157 scan file 'ai_sample1' bytes 4096
su 4655 job 157 file-hash query, level 0, filename 'ai_sample1' size 4096
su 4655 job 157
                  sha1 'e027a991fd3f03961d05d25cd27617d2945be10b'
su 4655 job 157 scan return status 2
su 4655 job 157 scan status 2 infection 2 virus 8187637 'W32/AI.Pallas.Suspicious' s_type 4
cate 0 fsize 4096 hr 100 checksum 1619585399
su 4655 job 157 add quarantine file 'ai_sample1' virus 'W32/AI.Pallas.Suspicious' infection_
type 2
su 4655 job 157 settings are such that file won't be quarantined
su 4655 job 157 not wanted for analytics: post-transfer scan submission is disabled at
protocol level (m 2 r 2)
su 4655 job 157 report HEURISTIC infection priority 1
su 4655 job 157 insert infection HEURISTIC SUCCEEDED loc (nil) off 0 sz 0 at index 0 total
infections 1 error 0
su 4655 job 157 send result
su 4655 job 157 close
su 4654 open
```

<!-- page 2551 -->
### Example 3: VO sample file

**To test the AV profile with the VO sample file:**

**1.** On the PC, go to the FortiGuard website and download the *VO Sample* file. **2.** The download attempt is blocked by the FortiGate’s *default* AV profile, and a block page appears in the PC's browser.

The file is blocked due to the virus outbreak protection service and database that is enabled in the *default* AV profile. **3.** Verify the AV log. **a.** In the GUI, go to *Log & Report > Security Events* and select the *AntiVirus* card. Select the log entry and click *Details*.

<!-- page 2552 -->

**b.** In the CLI, enter the following:

```
# execute log filter category 2
# execute log display
date=2023-08-30 time=17:50:33 eventtime=1693443033509250120 tz="-0700" logid="0204008202"
type="utm" subtype="virus" eventtype="outbreak-prevention" level="warning" vd="root"
policyid=1 poluuid="c65fa590-4758-51ee-4d28-f2cc75f14979" policytype="policy" msg="Blocked
by Virus Outbreak Prevention service." action="blocked" service="HTTPS" sessionid=2501
srcip=192.168.1.110 dstip=209.52.38.129 srcport=63450 dstport=443 srccountry="Reserved"
dstcountry="Canada" srcintf="internal1" srcintfrole="undefined" dstintf="wan1"
dstintfrole="wan" srcuuid="6c43f8d6-478a-51ee-95d8-31177232e869" dstuuid="6c43f8d6-478a-
51ee-95d8-31177232e869" proto=6 direction="incoming" filename="zhvo_test.com"
quarskip="Quarantine-disabled" virus="503e99fe40ee120c45bc9a30835e7256fff3e46a"
viruscat="File Hash" dtype="outbreak-prevention"
filehash="503e99fe40ee120c45bc9a30835e7256fff3e46a" filehashsrc="fortiguard"
url="https://filestore.fortinet.com/fortiguard/test-files/outbreak-prevention/zhvo_
test.com" profile="default" agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:109.0)
Gecko/20100101 Firefox/117.0" httpmethod="GET" referralurl="https://www.fortiguard.com/"
analyticssubmit="false" crscore=50 craction=2 crlevel="critical"
```

### Example 4: behavioral-based samples detected by a sandbox

The FortiGate can be integrated with FortiSandbox appliance (used in this example), FortiSandbox Cloud, or FortiGate Cloud Sandbox. See Configuring sandboxing on page 4904 for more information about configuring the different FortiSandbox sandbox solutions.

There are two types of scan strategies that can be used in an AV profile.

- Inline: files are sent to the FortiSandbox, and the FortiGate waits for a verdict before completing the file transfer to the client (see Using FortiSandbox inline scanning with antivirus on page 2566).

- Post-transfer: files are sent to the FortiSandbox, but the FortiGate does not wait for a verdict and completes the file transfer to the client (see Using FortiSandbox post-transfer scanning with antivirus on page 2564).

<!-- page 2553 -->

- After the FortiSandbox scans and presents a verdict, it updates its malware signature database and the FortiGate retrieves the malware signature database from FortiSandbox if the FortiSandbox database on page 2562 is enabled.

- If a user attempts to download the file again, the FortiGate will either block or allow the download depending on the FortiSandbox verdict.

This example uses the inline AV scan strategy with a Windows executable sample file, and assumes that the scan profile has already been configured in FortiSandbox. See Verify the FortiSandbox Analysis in the FortiSandbox Administration Guide for more information.

**To test the AV profile with a Windows executable sample file:**

**1.** Integrate the FortiGate with the FortiSandbox appliance using the Security Fabric (see Configuring sandboxing on page 4904). **2.** Update the AV profile to use inline scanning (see FortiSandbox appliance inline scanning). **3.** On the PC, go to the FortiGuard website, hover over the *Windows Executable* link, right-click, and select the browser’s option to copy the link. **4.** Open another browser tab, paste the URL, and append the URL with `&s=<string>`, such as `https://filegen.fortinet.com/v1/sandbox-file?file_name=windows.exe&s=ftnt`. Every file download attempt from the FortiGuard website downloads a new file. Downloading a file with same `<string>` ensures that the downloaded file is the same, and not a new file. A file named windows.exe starts to download. Since inline AV scanning is in use, the client's file is held while it is sent to FortiSandbox for inspection. During this time, the FortiGate may apply client comforting (see Protocol options on page 2382) by leaking a certain amount of bytes at a certain time interval to the client. Once a verdict is returned from FortiSandbox, the appropriate action (allow or block) is performed on the held file. If there is an error connecting to the FortiSandbox or a timeout on the FortiSandbox scanning the file within the default 50 seconds, the file can be passed, logged, or blocked based on FortiGate's configuration. In this example, the action is set to the default (`log-only`), which allows the file to be downloaded if FortiSandbox takes more than 50 seconds to present a verdict. In the first attempt, the windows.exe file is downloaded on the client’s PC if FortiSandbox takes more than 50 seconds for scanning the file, after which the FortiGate encounters a scan timeout. **a.** To change the FortiSandbox error and timeout settings in the AV profile, enter the following in the CLI:

```
 config antivirus profile
    edit <name>
        set fortisandbox-error-action {ignore | log-only | block}
        set fortisandbox-timeout-action {ignore | log-only | block}
    next
end
```

<!-- page 2554 -->
| `fortisandbox-error-action` `{ignore \| log-only \|` `block}` | Set the action to take if FortiSandbox inline scanning encounters an error reaching the FortiSandbox: • `ignore`: take no action • `log-only`: log the FortiSandbox inline scan error, but allow the file (default) • `block`: block the file upon FortiSandbox inline scan error |
|---|---|
| `fortisandbox-timeout-` `action {ignore \|` `log-only \| block}` | Set the action to take if FortiSandbox inline scanning encounters a scan timeout: • `ignore`: take no action • `log-only`: log the FortiSandbox inline scan timeout, but allow the file (default) • `block`: block the file upon FortiSandbox inline scan timeout |

**5.** Verify the AV log:

```
# execute log filter category 2
# execute log display
date=2023-11-01 time=11:30:45 eventtime=1698863444363194189 tz="-0700" logid="0209008225"
type="utm" subtype="virus" eventtype="inline-block" level="notice" vd="root" policyid=1
poluuid="6f2b2dee-478a-51ee-e9c3-b7218be554fe" policytype="policy" msg="Inline Block scan
timeout." action="monitored" service="HTTPS" sessionid=946497 srcip=192.168.1.110
dstip=149.5.234.147 srcport=57497 dstport=443 srccountry="Reserved" dstcountry="France"
srcintf="internal1" srcintfrole="undefined" dstintf="wan1" dstintfrole="wan"
srcuuid="a051eeb2-5284-51ee-99d0-d8b19cb7439d" dstuuid="6c43f8d6-478a-51ee-95d8-31177232e869"
proto=6 direction="incoming" filename="windows.exe" quarskip="No-quarantine-for-inline-block-
error" url="https://filegen.fortinet.com/v1/sandbox-file?file_name=windows.exe&s=ftnt
profile="default" agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML,
like Gecko) Chrome/118.0.0.0 Safari/537.36" httpmethod="GET" analyticssubmit="false"
icbaction="timeout" crscore=50 craction=2 crlevel="critical"
```

**6.** After FortiSandbox finishes scanning the file (typically between one to three minutes), attempt to re-download the file using the same URL and separator (`https://filegen.fortinet.com/v1/sandbox-file?file_name=windows.exe&s=ftnt`). **7.** The file is now blocked by the FortiGate, and a *High Security Alert* block page appears in the PC's browser.

<!-- page 2555 -->

**8.** Verify the AV log again. **a.** In the GUI, go to *Log & Report > Security Events* and select the *AntiVirus* card. Select the log entry and click *Details*.

**b.** In the CLI, enter the following:

```
# execute log filter category 2
# execute log display
date=2023-11-01 time=11:46:34 eventtime=1698864393856143209 tz="-0700" logid="0211009234"
type="utm" subtype="virus" eventtype="infected" level="warning" vd="root" policyid=1
poluuid="6f2b2dee-478a-51ee-e9c3-b7218be554fe" policytype="policy" msg="File reported
infected by Sandbox." action="blocked" service="HTTPS" sessionid=946497
srcip=192.168.1.110 dstip=149.5.234.147 srcport=57497 dstport=443 srccountry="Reserved"
dstcountry="France" srcintf="internal1" srcintfrole="undefined" dstintf="wan1"
dstintfrole="wan" srcuuid="a051eeb2-5284-51ee-99d0-d8b19cb7439d" dstuuid="6c43f8d6-478a-
51ee-95d8-31177232e869" proto=6 direction="incoming" filename="windows.exe"
checksum="b0693ac0" quarskip="No-skip" virus="FSA/RISK_MEDIUM" viruscat="Virus"
dtype="fortisandbox" ref="http://www.fortinet.com/ve?vn=FSA%2FRISK_MEDIUM" virusid=9
url="https://filegen.fortinet.com/v1/sandbox-file?file_name=windows.exe&s=ftnt"
profile="default" agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36
(KHTML, like Gecko) Chrome/118.0.0.0 Safari/537.36" httpmethod="GET"
analyticscksum="44c43fc7e1af2071d035bc50871c12bf03f207427ad7094090eb038490ccaa68"
analyticssubmit="false" crscore=10 craction=2 crlevel="medium"
```

<!-- page 2556 -->
### Proxy mode stream-based scanning

In proxy mode, AV scanning is processed as follows:

<!-- page 2557 -->

**Can the file be scanned by in-process scan?**

- This is determined by the WAD daemon.

- In-process scan can be used for simple AV configurations to quickly scan a file without handing it off to another process.

- The following, more complex feature sets cannot be processed by in-process scan:

- AV engine AI scan

- DLP

- Quarantine

- FortiGuard outbreak prevention, external block list, and EMS external feed

- Content disarm

**Scan mode?**

- To configure the scan mode:

```
config antivirus profile
    edit <name>
        set feature-set proxy
        set scan-mode {default | legacy}
    next
end
```

| `default` | Enable stream-based scanning (default). |
|---|---|
| `legacy` | Disable stream-based scanning. |

**Is AV engine AI scan enabled?**

- When enabled, supported files (such as EXE, PDF, and MS Office) are forwarded to the scanunit scan.

- AV engine AI scan is enabled by default. To disable it:

```
config antivirus settings
    set machine-learning-detection disable
end
```

**Is the file supported by stream-based scan?**

- Stream-based scan supports the following archive file types: ZIP, GZIP, BZIP2, TAR, and ISO (ISO 9660).

- In FortiOS 7.0, stream-based scan is supported in HTTP(S), FTP(S), and SCP/SFTP.

- In FortiOS 6.4 and 6.2, stream-based scan is only supported in HTTP(S).

- Stream-based scan does not support HTTP POST.

- Stream-based scan is not supported when the following features are enabled:

- DLP

- Quarantine

- FortiGuard outbreak prevention, external block list, and EMS external feed

- Content Disarm

- If a file is not supported, it is buffered and sent to scanunit for scanning.

<!-- page 2558 -->

**Is the file an oversized archive file?**

- An oversized archive file is a compressed file that is oversized according to the following setting:

```
config firewall profile-protocol-options
    edit <profile>
        config <protocol>
            set oversize-limit <size>
        end
    next
end
```

- If the file is not oversized, it is buffered and sent to scanunit for scanning.

**Notes**

This feature is not supported on FortiGate models with 2 GB RAM or less. See Proxy-related features not supported on FortiGate 2 GB RAM models on page 133 for more information.

Stream-based scans:

- Are performed with no oversize limits on a best effort basis.

- Can inspect the contents of large archive files without buffering the entire file.

- Decompress and scan the entire archive.

- Can cache infected scan results and clean the scan results (this is enabled by default):

```
config antivirus settings
    set cache-infection-result enable
    set cache-clean-result enable
end
```

Legacy scan mode:

- Used to disable stream-based scanning for troubleshooting purposes.

- Limited by the oversize and uncompressed-oversize limits:

```
config firewall profile-protocol-options
    edit <profile>
        config <protocol>
            set oversize-limit <size>
            set uncompressed-oversize-limit <size>
        end
    next
end
```

### TCP windows

Some file transfer applications can negotiate large TCP windows. For example, WinSCP can negotiate an initial TCP window size of about 2 GB.

The TCP window options can be used to prevent overly large initial TCP window sizes, helping avoid channel flow control issues. It allows stream-based scan's flow control to limit peers from sending data that exceeds a policy's configured oversize limit.

<!-- page 2559 -->

**To configure TCP window size options:**

```
config firewall profile-protocol-options
    edit <string>
        config {http | ftp | ssh | cifs}
            set stream-based-uncompressed-limit <integer>
            set tcp-window-type {auto-tuning | system | static | dynamic}
            set tcp-window-size <integer>
            set tcp-window-minimum <integer>
            set tcp-window-maximum <integer>
        end
    next
end
```

| `{http \| ftp \| ssh \| cifs}` | • `http`: Configure HTTP protocol options. • `ftp`: Configure FTP protocol options. • `ssh`: Configure SFTP and SCP protocol options. • `cifs`: Configure CIFS protocol options. |
|---|---|
| `stream-based-uncompressed-` `limit <integer>` | The maximum stream-based uncompressed data size that will be scanned, in MB (default = 0 (unlimited)). Stream-based uncompression used only under certain conditions.). |
| `tcp-window-type {auto-tuning` `\| system \| static \|` `dynamic}` | The TCP window type to use for this protocol. • `auto-tuning`: Allow the system to auto-tune TCP window size (default). • `system`: Use the system default TCP window size for this protocol. • `static`: Manually specify the TCP window size. • `dynamic`: Vary the TCP window size based on available memory within the limits configured in `tcp-window-minimum` and `tcp-window-maximum`. |
| `tcp-window-size <integer>` | The TCP static window size (65536 - 16777216, default = 262144). This option is only available when `tcp-window-type` is `static`. |
| `tcp-window-minimum <integer>` | The minimum TCP dynamic window size (65536 - 1048576, default = 131072). This option is only available when `tcp-window-type` is `dynamic`. |
| `tcp-window-maximum <integer>` | The maximum TCP dynamic window size (1048576 - 16777216, default = 8388608). This option is only available when `tcp-window-type` is `dynamic`. |

### Flow mode stream-based scanning

In flow mode with AV engine 7.0, FortiOS automatically uses stream-based antivirus scanning for HTML and Javascript files. The AV engine determines the necessary amount of file payload to buffer and scans the partial buffer in certain instances, eliminating the need to cache the entire file, and potentially improving memory usage.

Prior to AV engine 7.0, flow AV operates in a hybrid mode where the IPS engine will attempt an in-process AV scan by default. If the built-in AV engine in the IPS process indicates a full scan is required, the file is sent to the

<!-- page 2560 -->

`scanunit` process for a full scan. In this scenario, the whole file is cached before `scanunit` can begin scanning the file.

With this stream-based AV scanning enhancement, the built-in AV engine in the IPS process can attempt to scan HTML and Javascript files as it buffers the file. This provides better performance and potentially less memory usage overall compared to a full scan.

The full antivirus scanning method is retained for file types and configurations unsupported by stream-based scanning.

The following table summarizes the types of scans and when they are automatically used:

| Default antivirus scan | • Automatically uses stream-based scanning in flow mode for HTML and Javascript files. • Automatically scans other supported files using the flow DB. • Triggers a legacy scan for unsupported configurations and file types. |
|---|---|
| Full antivirus scan | • Automatically used for files types unsupported by default antivirus scans. • Automatically used when any of the following antivirus scanning features are enabled: • Machine learning-based malware detection (`set machine-learning-` `detection`) • Extreme antivirus database (`set use-extreme-db`) • Antivirus PUP/PUA grayware checks • Mobile malware database (`set mobile-malware-db`) • External block list (`set external-blocklist`) • EMS external feed • FortiGuard outbreak prevention • Automatically used when any of the following scanning features are used: • Data loss prevention (DLP) • File filter |

### Example

When the default antivirus scan is used, the AV engine uses stream-based scanning to partially buffer the file and scan it:

```
# diagnose debug application ipsengine 0x1000
diagnose sys scanunit debug all
diagnose debug enable
...
[flav-402] open file size: 68, ftype: 0
[flav-402] flowav config allows quickscan: yes
[flav-402] fsa_enabled=0 fsa_mode=2
[flav-402] heur=0 (0) bz2=1 fsa_ft=0 grayware=0 scantypes: 1
[flav-402] av_flow_write_0 flav_ctx=0x7f35a61a1000, buflen=68, rc = 2
[flav-402] file is infected or suspicious. Wait until file close due to av_exempt enabled
[flav-402] ips_avscan_file_close
[flav-402] [118]: quickscan_close() flav_ctx=0x7f35a61a1000, rc = 2
[flav-402] [118]: cached length 0, flow_bytes 68
[flav-402] [118]: virus EICAR_TEST_FILE detected!
[flav-402] quickscan_destroy(), flow_writes=1, flow_bytes=68, flav_ctx=0x7f35a61a1000
[flav-402] [118]: quickscan finalized with action 1
[flav-402] ips_avscan_file_close, action=1
[flav-402] ips_avscan_file_destroy
```

<!-- page 2561 -->
The above debug is taken while a user attempts to download an EICAR file. Partial buffering occurred and the file is scanned inside the IPS engine.

When the default antivirus scan (stream-based scanning) cannot be used for a file, the full antivirus scan is used, and the IPS engine buffers the entire file before sending it to `scanunit` for scanning:

```
# diagnose debug application ipsengine 0x1000
# diagnose sys scanunit debug all
# diagnose debug enable
...
[flav-496] [41]: quickscan_close() flav_ctx=0x7fdfc41a1000, rc = -7
[flav-496] [41]: file requires fullscan
[flav-496] attempting switch to fullscan
[flav-496] succesfully switched to fullscan
[flav-496] got FlowAV fullscan request: query_id=41 view_id=3 file_size=12939
[flav-496] quickscan_destroy(), flow_writes=10, flow_bytes=12939, flav_ctx=0x7fdfc41a1000
su 2388 open
```

The Flow AV statistics monitor can be used to view whether the default or full (legacy) scan method was used:

```
# diagnose test app ipsmonitor 24
pid: 23498 from 20240404-09:23:05 to 20240404-09:23:59
av_failopen: enabled
    FlowAV mmap
                                  : 0
    FlowAV file open
                                  : 0
    FlowAV timeout
                                  : 0
    FlowAV req success
                                  : 0
    FlowAV req fail
                                  : 0
    FlowAV req retry success
                                  : 0
    FlowAV req retry fail
                                  : 0
    FlowAV bypassed scan
                                  : 0
    FlowAV buffer scan
                                  : 0
    FlowAV file scan
                                  : 0
    FlowAV interface file open
                                  : 0
    FlowAV interface file close
                                  : 0
    FlowAV interface file destroy : 0
    FlowAV ignored files
                                  : 0
    FlowAV legacy scan
                                  :
1
    FlowAV default scan
                                  : 1
```

<!-- page 2562 -->
### Databases

The antivirus scanning engine uses a virus signatures database to record the unique attributes of each infection. The antivirus scan searches for these signatures and when one is discovered, the FortiGate determines if the file is infected and takes action.

All FortiGates have the normal antivirus signature database. Some models have additional databases that you can use. The database you use depends on your network and security needs, and on your FortiGate model.

The extended virus definitions database is the default setting and provides comprehensive antivirus protection. Entry-level and some mid-range FortiGates cannot support the extreme database. The FortiGate 121G is the lowest model that supports the extreme database. All VMs support the extreme database. The `use-extreme-db` setting is only available on models that support the extreme database.

| **Extended** | This is the default setting. This database includes currently spreading viruses, as determined by the FortiGuard Global Security Research Team, plus recent viruses that are no longer active. These viruses may have been spreading within the last year but have since nearly or completely disappeared. |
|---|---|
| **Extreme** | This includes the extended database, plus a large collection of zoo viruses. These are viruses that have not spread in a long time and are largely dormant. Some zoo viruses might rely on operating systems and hardware that are no longer widely used. |

**To change the antivirus database:**

```
config antivirus settings
    set use-extreme-db {enable | disable}
end
```

### FortiSandbox database

The *Use FortiSandbox database* setting in the Antivirus profile enables the FortiGate’s antivirus engine to receive the latest malware signatures discovered by FortiSandbox that is stored inside FortiSandbox’s malware database. By enabling *Use FortiSandbox database*, FortiGate uses these signatures from the malware database along with its existing antivirus signature database for scanning.The antivirus engine scan searches for the malware signature database and antivirus signature database in tandem to check for a match. Once a signature match is discovered, the FortiGate determines if the file is infected and takes action.

The malware signature database supplements the existing antivirus signature database on the FortiGate. This setting is useful if a FortiSandbox solution (either FortiGate Sandbox Cloud, FortiSandbox Cloud, or the FortiSandbox appliance) is deployed.

If you have multiple FortiGates deployed and FortiSandbox is in use, if *Use FortiSandbox database* is enabled in the Antivirus profile, it will enable all FortiGates to download the malware signature database from your FortiSandbox. This can prevent zero-day attacks discovered by the FortiSandbox. FortiSandbox can also be configured to submit its malware signature database with Fortinet Inc. Community by enabling the required *Contribute* settings under your scan profile. See Scan Profile Advanced Tab in the FortiSandbox Administration Guide for information on the scan profile.

<!-- page 2563 -->

FortiGuard labs later release the required submitted signatures in the form of Antivirus updates which can be downloaded by the FortiGates worldwide through FortiGuard updates. See Configuring FortiGuard updates on page 4407.

**To enable using the FortiSandbox database in an antivirus profile in the GUI:**

**1.** Go to *Security Profile > AntiVirus*. **2.** Select the default profile and click *Edit*. **3.** Under the *APT Protection Options*, enable *Use FortiSandbox database*. **4.** Click *OK* to save the changes. **5.** Apply this default profile to the respective firewall policy.

**To enable using the FortiSandbox database in an antivirus profile in the CLI:**

```
config antivirus profile
    edit “default”
        set analytics-db enable
    next
end
```

It is best practice to keep the `analytics-db` enabled.

**To use the antivirus profile in a firewall policy:**

```
config firewall policy
    edit 1
        set name "policyid-1"
        set srcintf "lan"
        set dstintf "wan"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set ssl-ssh-profile "certificate-inspection"
        set av-profile "default"
        set nat enable
    next
end
```

Once the Antivirus profile is configured to use the FortiSandbox database and submit files to FortiSandbox, and the antivirus profile is used in a firewall policy, the sharing of malware database from the FortiSandbox to the FortiGate needs to be configured. For information on submitting files to FortiSandbox, see Using FortiSandbox post-transfer scanning with antivirus on page 2564.

The configuration depends on the type of FortiSandbox in use. The table below shows key differences in configuration:

<!-- page 2564 -->

| **Type of FortiSandbox** | **Malware database sharing with the FortiGate** |
|---|---|
| FortiSandbox Appliance/FortiSandbox VM (On-Premise) | Enabled using the Global network. See Global Network in the FortiSandbox Administration Guide. |
| FortiSandbox Cloud (PaaS) | Enabled by default. |
| FortiGate Cloud Sandbox (SaaS) | Enabled by default. |

## Advanced configurations

This section includes the following:

- Using FortiSandbox post-transfer scanning with antivirus on page 2564

- Using FortiSandbox inline scanning with antivirus on page 2566

- Using FortiNDR inline scanning with antivirus on page 2582

- Malware external feed from EMS on page 2585

- CIFS support on page 2587

- Label-based sandbox exemptions for sensitive data control on page 2593

### Using FortiSandbox post-transfer scanning with antivirus

Antivirus profiles can submit potential zero-day viruses to FortiSandbox for inspection. Based on FortiSandbox's analysis, the FortiGate can supplement its own antivirus database with FortiSandbox's threat intelligence to detect files determined as malicious or suspicious. This augments the FortiGate antivirus with zero-day detection.

FortiSandbox can be used with antivirus in both proxy-based and flow-based inspection modes. The FortiGate first examines the file for any known viruses. When a match is found, the file is tagged as known malware. If no match is found, the files are forwarded to FortiSandbox using the following options:

- *All Supported Files*: all files matching the file types defined in the scan profile of the FortiSandbox are forwarded.

- *Suspicious Files Only*: files classified by the antivirus as having any possibility of active content are forwarded to FortiSandbox. When using FortiGate Cloud Sandbox, we recommend selecting this option due to its submission limits.

- *None*: files are not forwarded to FortiSandbox.

For more information, see Configuring sandboxing on page 4904.

**To enable FortiSandbox inspection in an antivirus profile:**

**1.** Go to *Security Profiles > AntiVirus*. **2.** Create, edit, or clone an antivirus profile. **3.** In the *APT Protection Options* section, set *Send Files to FortiSandbox for Inspection* to either *Suspicious* *Files Only* or *All Supported Files*.

<!-- page 2565 -->

**4.** Optionally, for *Do not submit files matching types*, click the *+* to exclude certain file types from being sent to FortiSandbox. **5.** Optionally, for *Do not submit files matching file name patterns*, click the *+* to enter a wildcard pattern to exclude files from being sent to FortiSandbox.

**6.** Enable *Use FortiSandbox Database*. **7.** Click *OK*.

### FortiGate diagnostics

**To view the detection count:**

```
# diagnose test application quarantined 7
Total: 0
Statistics:
        vfid: 0, detected: 2, clean: 1252, risk_low: 6, risk_med: 2, risk_high: 1, limit_reached:0
```

**To verify the address is configured correctly:**

```
# diagnose test application quarantined 1
…
fortisandbox-fsb1 is enabled: analytics, realtime=yes, taskfull=no
addr=172.18.52.154/514, source-ip=0.0.0.0, keep-alive=no. ssl_opt=3, hmac_alg=0
…
```

**To run the diagnostics for real-time debugging:**

```
# diagnose debug application quarantined -1
# diagnose debug enable
```

<!-- page 2566 -->
**To check the FortiGate Cloud server status:**

```
# diagnose test application forticldd 3
…
    Active APTServer status:
                              up
```

**To view FortiGate Cloud Sandbox submission statistics for advanced debugging:**

```
# diagnose test application quarantined 2
```

### FortiSandbox diagnostics

**To run the OFTP debug for advanced debugging:**

```
# diagnose-debug device <client serial number>
```

### Using FortiSandbox inline scanning with antivirus

FortiSandbox inline scanning can be used in proxy and flow mode. When inline scanning is enabled, the client's file is held while it is sent to FortiSandbox for inspection. During this time, the FortiGate may apply client comforting (see Protocol options on page 2382). For example, leaking a certain amount of bytes at a certain time interval to the client. Once a verdict is returned, the appropriate action (allow or block) is performed on the held file. If there is an error connecting to the FortiSandbox or a timeout on the FortiSandbox scanning the file, the file can be passed, logged, or blocked based on FortiGate's configuration. For more information, see Configuring sandboxing on page 4904.

When using FortiSandbox inline scanning in flow mode, you can utilize sandboxing alongside other flow-mode features, such as IPS; streamlining security operations by improving threat detection capabilities without the need to switch to proxy mode.

This topic describes how to configure the FortiSandbox inline scanning as follows:

- FortiSandbox appliance inline scanning on page 2566

- Configuring proxy-mode FortiSandbox inline scanning on page 2568

- FortiGuard AI-based Inline Malware Prevention Service on page 2572

- FortiSandbox scanning error and timeout actions on page 2577

- Verifying flow-mode FortiSandbox inline scanning for HTTP actions on page 2578

- Verifying flow-mode FortiSandbox inline scanning for FTP actions on page 2579

- Verifying flow-mode FortiSandbox inline scanning for POP3 actions on page 2580

### FortiSandbox appliance inline scanning

Inline scanning requires a FortiSandbox appliance running version 4.2 or later, and the FortiSandbox must be reachable by port 4443. See Understanding Inline Block feature in the FortiSandbox Best Practices for more information.

<!-- page 2567 -->

FortiSandbox inline scanning is disabled by default. FortiSandbox inline scanning is best used in conjunction with AV engine scanning since there is a higher rate of detection by using both at the same time.

**To enable FortiSandbox inline scanning:**

```
config system fortisandbox
    edit sandbox
        set status enable
        set default enable
        set inline-scan enable
        set server <fortisandbox_server_ip>
    next
end
```

**To configure the FortiSandbox scanning options in an antivirus profile:**

```
config antivirus profile
    edit <name>
        set feature-set {proxy | flow}
        set fortisandbox-mode {inline | analytics-suspicious | analytics-everything}
        set fortisandbox-error-action {ignore | log-only | block}
        set fortisandbox-timeout-action {ignore | log-only | block}
        set fortisandbox-destination {auto | sandbox | sandbox-cloud}
        set fortisandbox-max-upload <integer>
        set fortisandbox-scan-timeout <integer>
        config {http | ftp | imap | pop3 | smtp | mapi | cifs | ssh}
            set av-scan {disable | block | monitor}
            set fortisandbox {disable | block | monitor}
        end
    next
end
```

| **Command** | **Description** |
|---|---|
| `feature-set {proxy \| flow}` | Set the inline scanning mode type. |
| `fortisandbox-mode {inline \|` `analytics-suspicious \|` `analytics-everything}` | Set the FortiSandbox scan mode: • `inline`: FortiSandbox inline scanning • `analytics-suspicious`: FortiSandbox post-transfer scanning; submit supported files if heuristics or other methods determine they are suspicious • `analytics-everything`: FortiSandbox post-transfer scanning; submit supported files and known infected files (default) |
| `fortisandbox-error-action` `{ignore \| log-only \|` `block}` | Set the action to take if FortiSandbox inline scanning encounters an error reaching the FortiSandbox: • `ignore`: Allow the file to pass, do not log the error. |
| **Command** | **Description** |
|  | • `log-only`: Allow the file to pass, but log the connection error. (Default) • `block`: Block the file if a sandboxing error occurs. |
| `fortisandbox-timeout-action` `{ignore \| log-only \|` `block}` | Set the action to take if FortiSandbox inline scanning encounters a scan timeout: • `ignore`: Allow the file to pass, do not log the timeout. • `log-only`: Allow the file to pass, but log the timeout event. (Default) • `block`: Block the file if the scan times out. |
| `fortisandbox-destination` `{auto \| sandbox \|` `sandbox-cloud}` | FortiSandbox destination options. • `auto`: Auto select FortiSandbox device. If both on-premise FortiSandbox and FortiSandbox Cloud are enabled, the default device is selected. • `sandbox`: Use on-premise FortiSandbox. • `sandbox-cloud`: Use FortiSandbox Cloud. |
| `fortisandbox-max-upload` `<integer>` | Set the maximum size of files that can be uploaded to FortiSandbox (1 - 396, default = 10). |
| `fortisandbox-scan-timeout` `<integer>` | FortiSandbox inline scan timeout, in seconds (30 - 180, default = 60). For on-premise Sandbox and FortiSandbox Cloud, setting `fortisandbox-` `scan-timeout` value lower than the timeout setting on the remote device may result in session timeout. Lowering `fortisandbox-scan-timeout` from the default `60` seconds may result in session timeout when connecting to FortiGate Cloud Sandbox. |
| `av-scan {disable \| block \|` `monitor}` | Enable the antivirus scan service. Set to `block` or `monitor` to work with FortiSandbox (default = `disable`). |
| `fortisandbox {disable \|` `block \| monitor}` | Set the protocol level parameter for FortiSandbox file scanning: • `disable` (default), `block`, and `monitor` are available for inline scanning • `disable` (default) and `monitor` are available for post-transfer scanning |

<!-- page 2568 -->

### Configuring proxy-mode FortiSandbox inline scanning

This example assumes that *Inline Block Policy* is already enabled in FortiSandbox for the FortiGate with selected risk levels (see FortiGate devices in the FortiSandbox Administration Guide for more information). The inline block policy in this example blocks all risk levels: malicious, high risk, medium risk, and low risk.

<!-- page 2569 -->

**To configure proxy-mode FortiSandbox inline scanning in the GUI:**

**1.** Enable FortiSandbox inline scanning globally:

```
config system fortisandbox
    edit sandbox
        set status enable
        set inline-scan enable
        set server "172.18.70.76"
    next
end
```

**2.** Configure the antivirus profile: **a.** Go to *Security Profiles > AntiVirus* and click *Create New*. **b.** Set the *Feature set* to *Proxy-based*. **c.** Enable the protocols to inspect. **d.** Enable *AntiVirus scan* and set it to *Block*. **e.** Enable *Send files to FortiSandbox* for inspection and set the *Action* to *Block*. The *Scan strategy* appears as *Inline* because it was configured in the CLI.

<!-- page 2570 -->

**f.** Click *OK*.

**To configure proxy-mode FortiSandbox inline scanning in the CLI:**

**1.** Enable FortiSandbox inline scanning globally:

```
config system fortisandbox
    edit sandbox
        set status enable
        set inline-scan enable
        set server "172.18.70.76"
    next
end
```

**2.** Configure the antivirus profile:

```
config antivirus profile
    edit "Inline_scan_demo"
        set feature-set proxy
        set fortisandbox-mode inline
        config http
            set av-scan block
            set fortisandbox block
        end
        config ftp
            set av-scan block
            set fortisandbox block
        end
        config imap
            set av-scan block
            set fortisandbox block
        end
        config pop3
            set av-scan block
            set fortisandbox block
        end
        config smtp
            set av-scan block
            set fortisandbox block
        end
        config mapi
            set av-scan block
            set fortisandbox block
        end
        config cifs
            set av-scan block
            set fortisandbox block
        end
        config ssh
            set av-scan block
            set fortisandbox block
        end
    next
end
```

<!-- page 2571 -->
**To verify that infected files are blocked inline:**

**1.** On a client, open a web browser and download an infected file. **2.** The file is held while being scanned by FortiSandbox. Once FortiSandbox determines that file's risk level is not tolerated by the inline block policy, the FortiGate drops the connection and displays a replacement message that the file cannot be downloaded.

**3.** In FortiOS, view the antivirus log.

- In the GUI, go to *Log & Report > Security Events* and click the *AntiVirus* card.

- In the CLI:

```
# execute log filter category 2
# execute log display
1 logs found.
1 logs returned.
1: date=2022-03-23 time=16:19:37 eventtime=1648077577156255080 tz="-0700"
logid="0210008232" type="utm" subtype="virus" eventtype="fortisandbox" level="warning"
vd="vdom1" policyid=1 poluuid="9170ca3e-aade-51ec-772b-1d31f135fe26" policytype="policy"
msg="Blocked by FortiSandbox." action="blocked" service="HTTP" sessionid=10545
srcip=10.1.100.181 dstip=172.16.200.184 srcport=37046 dstport=80 srccountry="Reserved"
dstcountry="Reserved" srcintf="port1" srcintfrole="undefined" dstintf="port9"
dstintfrole="undefined" srcuuid="5b426c60-aade-51ec-f020-b3d334ba18d3" dstuuid="5b426c60-
aade-51ec-f020-b3d334ba18d3" proto=6 direction="incoming" filename="skip_vm.vXE"
quarskip="File-was-not-quarantined" virus="Trojan" viruscat="Unknown" dtype="fortisandbox"
ref="http://www.fortinet.com/ve?vn=Trojan" virusid=0
url="http://172.16.200.184/sandbox/inline/skip_vm.vXE" profile="Inline_scan_demo"
agent="curl/7.68.0" httpmethod="GET" analyticssubmit="false" fsaaction="deny"
fsaseverity="high-risk" fsaverdict="block" fsafileid=0 fsafiletype="exe" crscore=50
craction=2 crlevel="critical
```

<!-- page 2572 -->
### FortiGuard AI-based Inline Malware Prevention Service

Inline scanning is supported when the FortiGate is licensed with the FortiGuard AI-based Inline Malware Prevention Service (IL MPS). It works similar to inline scanning for the FortiSandbox appliance, where the file that is being processed is first checked locally by the FortiGate. If it requires further analysis, the file is sent to the IL MPS for inspection. The file is submitted along with the following, additional information:

- Device configuration (VDOM, service)

- Username

- Device identifiers

- IP address

- Suspicious URL

- Suspicious files

The file and the above additional information remain in the FortiSandbox where they are evaluated by its multi-layered process leveraging its contained AI model. The information is not shared outside the FortiSandbox service with other large learning models. After the rating of either suspicious or clean is sent back to the FortiGate, the cloud-based service keeps the file, collected information, and derived information based on the retention period of 3 days and 60 days for files rated as Clean and Suspicious, respectively.

Inline scanning is supported for FortiSandbox appliances, FortiNDR, and IL MPS. On a FortiGate, only a single inline scanning type can be configured at one time.

**To configure IL MPS scanning in the GUI:**

**1.** Enable the FortiGate Cloud feature visibility: **a.** Go to *System > Feature Visibility*. **b.** Enable *FortiGate Cloud Sandbox*. **c.** Click *Apply*. **2.** Configure the *Sandbox* Fabric connector: **a.** Go to *Security Fabric > Fabric Connectors* and double-click the *Sandbox* card. **b.** Set *Device type* to *FortiGate Cloud*.

<!-- page 2573 -->

**c.** Set *Status* to *Enabled*. **d.** Select a *Region*. **e.** Enable *Inline scan*.

**f.** Click *OK*. **3.** Configure the antivirus profile: **a.** Go to *Security Profiles > AntiVirus* and click *Create New*. **b.** Set the *Feature set* to *Proxy-based*. **c.** Enable the protocols to inspect. **d.** Enable *Send files to FortiSandbox* for inspection. **e.** Set the *Scan strategy* to *Inline*, and set the *Action* to *Block*.

**f.** Click *OK*.

<!-- page 2574 -->

**To configure IL MPS scanning in the CLI:**

**1.** Disable FortiSandbox appliance and FortiSandbox Cloud:

```
config system fortisandbox
    edit sandbox
        set status disable
    next
    edit sandbox-cloud
        set status disable
    next
end
```

**2.** Configure FortiGate Cloud Sandbox:

```
# execute forticloud-sandbox
region
0
   Global
1
   Europe
2
   Japan
3
   US
Please select cloud sandbox region[0-3]:0
Cloud sandbox region is selected: Global
```

**3.** Enable inline scanning for FortiGate Cloud:

```
config system fortiguard
    set sandbox-inline-scan enable
end
```

**4.** Configure the antivirus profile:

```
config antivirus profile
    edit "av"
        set feature-set proxy
        set fortisandbox-mode inline
        config http
            set fortisandbox block
        end
        config ftp
            set fortisandbox block
        end
        config imap
            set fortisandbox block
        end
        config pop3
            set fortisandbox block
        end
        config smtp
            set fortisandbox block
        end
        config mapi
            set fortisandbox block
        end
        config cifs
            set fortisandbox block
        end
        config ssh
            set fortisandbox block
        end
        set scan-mode default
    next
end
```

<!-- page 2575 -->
**To verify that infected files are blocked inline:**

**1.** On a client, open a web browser and download an infected file using HTTP. **2.** The file is held while being scanned by FortiGate Cloud Sandbox. Once FortiGate Cloud Sandbox determines that file's risk level is not tolerated, the FortiGate drops the connection and displays a replacement message that the file cannot be downloaded. **3.** Verify the antivirus log:

```
# execute log display
1 logs found.
1 logs returned.
1: date=2022-07-12 time=16:31:26 eventtime=1657668686245018328 tz="-0700" logid="0210008232"
type="utm" subtype="virus" eventtype="fortisandbox" level="warning" vd="vdom1" policyid=1
poluuid="54c06312-01fd-51ed-0db5-10c9586a0c2e" policytype="policy" msg="Blocked by
FortiSandbox." action="blocked" service="HTTP" sessionid=19934 srcip=10.1.100.191
dstip=172.16.200.194 srcport=51688 dstport=80 srccountry="Reserved" dstcountry="Reserved"
srcintf="port1" srcintfrole="undefined" dstintf="port9" dstintfrole="undefined"
srcuuid="1cb467b6-01fd-51ed-8abf-72abd959c0d0" dstuuid="1cb467b6-01fd-51ed-8abf-72abd959c0d0"
proto=6 direction="incoming" filename="skip_vm.vXE" quarskip="Quarantine-disabled"
virus="Unknown" viruscat="Trojan" dtype="fortisandbox"
ref="http://www.fortinet.com/ve?vn=Unknown" virusid=0
url="http://172.16.200.194/sandbox/inline/skip_vm.vXE" profile="av" agent="curl/7.68.0"
httpmethod="GET" analyticssubmit="false" fsaaction="deny" fsaverdict="block"
fsaseverity="high-risk" fsafileid=0 fsafiletype="exe" crscore=50 craction=2 crlevel="critical"
```

**To verify that infected files are monitored:**

**1.** Edit the antivirus profile to monitor files over HTTP:

```
config antivirus profile
    edit "av"
        set feature-set proxy
        set fortisandbox-mode inline
        config http
            set fortisandbox monitor
        end
    next
end
```

**2.** On a client, open a web browser and download an infected file using HTTP.

<!-- page 2576 -->

**3.** Verify the antivirus log:

```
# execute log display
1 logs found.
1 logs returned.
1: date=2022-07-12 time=16:34:25 eventtime=1657668865371976563 tz="-0700" logid="0210008233"
type="utm" subtype="virus" eventtype="fortisandbox" level="notice" vd="vdom1" policyid=1
poluuid="54c06312-01fd-51ed-0db5-10c9586a0c2e" policytype="policy" msg="Detected by
FortiSandbox." action="monitored" service="HTTP" sessionid=20002 srcip=10.1.100.191
dstip=172.16.200.194 srcport=51724 dstport=80 srccountry="Reserved" dstcountry="Reserved"
srcintf="port1" srcintfrole="undefined" dstintf="port9" dstintfrole="undefined"
srcuuid="1cb467b6-01fd-51ed-8abf-72abd959c0d0" dstuuid="1cb467b6-01fd-51ed-8abf-72abd959c0d0"
proto=6 direction="incoming" filename="skip_vm.vXE" quarskip="Quarantine-disabled"
virus="Unknown" viruscat="Trojan" dtype="fortisandbox"
ref="http://www.fortinet.com/ve?vn=Unknown" virusid=0
url="http://172.16.200.194/sandbox/inline/skip_vm.vXE" profile="av" agent="curl/7.68.0"
httpmethod="GET" analyticssubmit="false" fsaaction="deny" fsaverdict="block"
fsaseverity="high-risk" fsafileid=0 fsafiletype="exe" crscore=50 craction=2 crlevel="critical"
```

**To verify that infected files are blocked inline if a scan timeout occurs:**

**1.** Edit the antivirus profile to block files over HTTP and when there is a scan timeout:

```
config antivirus profile
    edit "av"
        set feature-set proxy
        set fortisandbox-mode inline
        config http
            set fortisandbox block
        end
        set fortisandbox-timeout-action block
    next
end
```

**2.** On a client, open a web browser and download a large ZIP file (clean file). **3.** When the scan timeout occurs, a replacement message appears that *The file "zipfile.zip" is still being* *scanned and will be released once complete. Please try the transfer again in a few minutes.* **4.** Verify the antivirus log:

```
# execute log display
1 logs found.
1 logs returned.
1: date=2022-07-12 time=16:44:51 eventtime=1657669491697816069 tz="-0700" logid="0210008236"
type="utm" subtype="virus" eventtype="fortisandbox" level="warning" vd="vdom1" policyid=1
poluuid="54c06312-01fd-51ed-0db5-10c9586a0c2e" policytype="policy" msg="FortiSandbox scan
timeout." action="blocked" service="HTTP" sessionid=20258 srcip=10.1.100.191
dstip=172.16.200.194 srcport=51830 dstport=80 srccountry="Reserved" dstcountry="Reserved"
srcintf="port1" srcintfrole="undefined" dstintf="port9" dstintfrole="undefined"
srcuuid="1cb467b6-01fd-51ed-8abf-72abd959c0d0" dstuuid="1cb467b6-01fd-51ed-8abf-72abd959c0d0"
proto=6 direction="incoming" filename="zipfile.zip" quarskip="Quarantine-disabled"
url="http://172.16.200.194/sandbox/zipfile.zip" profile="av" agent="curl/7.68.0"
httpmethod="GET" analyticssubmit="false" fsaaction="timeout" fsafileid=0 crscore=50 craction=2
crlevel="critical"
```

<!-- page 2577 -->
**5.** After a few minutes, download the ZIP file again. **6.** When the scan is complete on the FortiSandbox side, the file is downloaded and no log is generated because the scan deemed that the file is clean.

### FortiSandbox scanning error and timeout actions

In this example, the HTTP protocol settings for `av-scan` and `fortisandbox` in the AV profile are both set to `block`. All files traversing HTTP in this configuration are scanned by the AV engine first, and then by FortiSandbox inline scanning for further file analysis. Based on the FortiSandbox results, FortiOS will take the appropriate action.

Files can be blocked if they contain a scan error or timeout. The scan timeout is configured in FortiSandbox and set to 50 seconds. If the file scan takes longer than 50 seconds, FortiSandbox returns a timeout to the FortiGate, and file is dropped with the current configuration. If a user tries to download the same file again, the cached result is provided by FortiSandbox to the FortiGate based on the previous file scan.

This example assumes FortiSandbox inline scanning has been configured globally. The FortiGate will block the file if there is an inline scanning error or timeout.

**To configure the antivirus profile to block files if there is an inline scanning error or timeout:**

```
config antivirus profile
    edit "av"
        set feature-set proxy
        set fortisandbox-mode inline
        config http
            set av-scan block
            set fortisandbox block
        end
        set fortisandbox-error-action block
        set fortisandbox-timeout-action block
    next
end
```

If the administrator decides to take more risk and scan all files traversing HTTP, but log or ignore an inline scanning error or timeout, the profile is modified as follows:

```
config antivirus profile
    edit "av"
        set fortisandbox-error-action {log-only | ignore}
        set fortisandbox-timeout-action {log-only | ignore}
    next
end
```

The AV engine is still used first, followed by FortiSandbox inline scanning. The FortiGate will log or ignore the file if there is an inline scanning error or timeout, and the file is allowed to pass through.

<!-- page 2578 -->

### Verifying flow-mode FortiSandbox inline scanning for HTTP actions

In the following example, FortiSandbox inline scanning in flow mode is set to block HTTP actions. Downloading a malicious file sample on HTTP is blocked.

**To block HTTP actions through FortiSandbox inline scanning in flow mode:**

**1.** Configure FortiSandbox inline scanning in flow mode:

```
config antivirus profile
    edit "fsa_inline_flow"
        set fortisandbox-mode inline
        config http
            set fortisandbox block
        end
    next
end
```

**2.** Attempt to download a malicious file sample on HTTP. The action is blocked.

**3.** View the logs in the GUI:

<!-- page 2579 -->

**4.** View the logs in the CLI:

```
# execute log display
1:date=2025-06-09 time=14:24:09 eventtime=1749504249131410853 tz="-0700" logid="0209008220"
type="utm" subtype="virus" eventtype="inline-block" level="warning" vd="vdom1" policyid=1
poluuid="be22d3b8-4191-51f0-ec7e-5aadbe2a9737" policytype="policy" msg="Blocked by Inline
Block." action="blocked" service="HTTP" sessionid=93035 srcip=10.1.100.252
dstip=172.16.200.194 srcport=56671 dstport=80 srccountry="Reserved" dstcountry="Reserved"
srcintf="port1" srcintfrole="undefined" dstintf="port9" dstintfrole="undefined"
srcuuid="79ed46d8-4191-51f0-3dd9-dc7cd3922e47" dstuuid="79ed46d8-4191-51f0-3dd9-dc7cd3922e47"
proto=6 direction="incoming" filename="skip_vm.vXE" filetype="exe" quarskip="Quarantine-
disabled" virus="W32/Generic.AP.41250" viruscat="Unknown" dtype="cached" itype="inline-block"
ref="https://fortiguard.com/search?q=W32%2FGeneric.AP.41250"
url="http://172.16.200.194/sandbox/inline/skip_vm.vXE" profile="fsa_inline_flow"
agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:135.0) Gecko/20100101 Firefox/135.0"
httpmethod="GET" analyticssubmit="false" icbaction="deny" icbverdict="block"
icbseverity="malicious"
icbfileid="ab5d58debc11e8c78dac5097267d472927f1d185cb21ffbedd00db9d6049c8d3" icbfiletype="exe"
crscore=50 craction=2 crlevel="critical"
```

### Verifying flow-mode FortiSandbox inline scanning for FTP actions

In the following example, FortiSandbox inline scanning in flow mode is set to monitor FTP actions. Uploading a malicious file sample on FTP is monitored.

**To monitor FTP actions through FortiSandbox inline scanning in flow mode:**

**1.** Configure FortiSandbox inline scanning in flow mode:

```
config antivirus profile
    edit "fsa_flow_inline"
        set fortisandbox-mode inline
        config ftp
            set fortisandbox monitor
        end
    next
end
```

<!-- page 2580 -->
**2.** Attempt to upload a malicious file sample on FTP. The action is monitored.

**3.** View the logs:

```
# execute log display
1: date=2025-06-12 time=16:19:56 eventtime=1749770396462744989 tz="-0700" logid="0209008221"
type="utm" subtype="virus" eventtype="inline-block" level="notice" vd="vdom1" policyid=1
poluuid="f820fc12-f07d-51ef-10a7-9ce92adafc22" policytype="policy" msg="Detected by Inline
Block." action="monitored" service="FTP" sessionid=1305 srcip=172.16.200.194
dstip=10.1.100.252 srcport=20 dstport=65463 srccountry="Reserved" dstcountry="Reserved"
psrcport=65453 pdstport=21 srcintf="port3" srcintfrole="lan" dstintf="port2" dstintfrole="lan"
srcuuid="eb7a7402-4489-51ef-4afd-ca286e50ca04" dstuuid="eb7a7402-4489-51ef-4afd-ca286e50ca04"
proto=6 direction="incoming" filename="skip_vm.vXE" filetype="exe" quarskip="Quarantine-
disabled" virus="W32/Generic.AP.41250" viruscat="NotApplicable" dtype="fortisandbox"
itype="inline-block" ref="https://fortiguard.com/search?q=W32%2FGeneric.AP.41250"
profile="fsa_flow_inline" analyticssubmit="false" icbaction="deny" icbverdict="block"
icbseverity="malicious"
icbfileid="ab5d58debc11e8c78dac5097267d472927f1d185cb21ffbedd00db9d6049c8d3" icbfiletype="exe"
crscore=50 craction=2 crlevel="critical"
```

### Verifying flow-mode FortiSandbox inline scanning for POP3 actions

In the following example, FortiSandbox inline scanning in flow mode is set to block POP3 actions. Downloading a malicious file sample on POP3 is blocked.

**To block POP3 actions through FortiSandbox inline scanning in flow mode:**

**1.** Configure FortiSandbox inline scanning in flow mode:

```
config antivirus profile
    edit "fsa_inline_flow"
        set fortisandbox-mode inline
        config pop3
            set fortisandbox block
        end
    next
end
```

<!-- page 2581 -->
**2.** A malicious file is emailed to the client on POP3.

The email is blocked.

**3.** View the logs:

```
# execute log display
1: date=2025-06-12 time=17:02:06 eventtime=1749772926320332178 tz="-0700" logid="0209008220"
type="utm" subtype="virus" eventtype="inline-block" level="warning" vd="vdom1" policyid=1
poluuid="f820fc12-f07d-51ef-10a7-9ce92adafc22" policytype="policy" msg="Blocked by Inline
Block." action="blocked" service="POP3S" sessionid=3036 srcip=10.1.100.252
dstip=172.16.200.194 srcport=49642 dstport=110 srccountry="Reserved" dstcountry="Reserved"
srcintf="port2" srcintfrole="lan" dstintf="port3" dstintfrole="lan" srcuuid="eb7a7402-4489-
51ef-4afd-ca286e50ca04" dstuuid="eb7a7402-4489-51ef-4afd-ca286e50ca04" proto=6
direction="incoming" filename="skip_vm.vXE" filetype="exe" quarskip="Quarantine-disabled"
virus="W32/Generic.AP.41250" viruscat="Unknown" dtype="fortisandbox" itype="inline-block"
ref="https://fortiguard.com/search?q=W32%2FGeneric.AP.41250" profile="fsa_inline_flow"
from="pc4user1@qa.fortinet.com" to="pc4user2@qa.fortinet.com" messageid="<a9de312a-91a8-3340-
0f2e-4b19f0238e50@qa.fortinet.com>" analyticssubmit="false" icbaction="deny"
icbverdict="block" icbseverity="malicious"
icbfileid="ab5d58debc11e8c78dac5097267d472927f1d185cb21ffbedd00db9d6049c8d3" icbfiletype="exe"
crscore=50 craction=2 crlevel="critical"
```

<!-- page 2582 -->
### Using FortiNDR inline scanning with antivirus

FortiNDR can be used with antivirus profiles in proxy inspection mode (flow mode is currently not supported). FortiNDR inspects high-risk files and issues a verdict to the firewall based on how close the file features match those of malware. When enabled, FortiNDR can log, block, ignore, or monitor (allow) the file based on the verdict.

A licensed FortiNDR appliance is required to use this feature. Check the FortiNDR release notes for support information.

**To configure FortiNDR inline inspection with an AV profile:**

**1.** Configure FortiNDR to join a Security Fabric in FortiOS (see Configuring FortiNDR on page 4960). **2.** On the FortiOS, enable inline inspection:

```
config system fortindr
    set status enable
end
```

**3.** Configure an antivirus profile to use inline inspection and block detected infections:

```
config antivirus profile
    edit "av"
        set feature-set proxy
        config http
            set fortindr block
        end
        config ftp
            set fortindr block
        end
        config imap
            set fortindr block
        end
        config pop3
            set fortindr block
        end
        config smtp
            set fortindr block
        end
        config mapi
            set fortindr block
        end
        config nntp
            set fortindr block
        end
        config cifs
            set fortindr block
        end
        config ssh
            set fortindr block
        end
    next
end
```

<!-- page 2583 -->
**4.** Add the antivirus profile to a firewall policy. When potential infections are blocked by FortiNDR inline inspection, a replacement message appears (see Replacement messages on page 4376 for more information). An infection blocked over HTTP looks similar to the following:

**Sample log**

```
date=2021-04-29 time=15:12:07 eventtime=1619734327633022960 tz="-0700" logid="0209008221"
type="utm" subtype="virus" eventtype="fortindr" level="notice" vd="vdom1" policyid=1 msg="Detected
by FortiNDR." action="monitored" service="HTTP" sessionid=13312 srcip=10.1.100.221
dstip=172.16.200.224 srcport=50792 dstport=80 srcintf="wan2" srcintfrole="wan" dstintf="wan1"
dstintfrole="wan" proto=6 direction="incoming" filename="detected_samples.zip" quarskip="File-was-
not-quarantined" virus="MSIL/Kryptik.KVH!tr" dtype="fortindr"
ref="http://www.fortinet.com/ve?vn=MSIL%2FKryptik.KVH%21tr" virusid=0
url="http://172.16.200.224/avengine_ai/detected_samples.zip" profile="av" agent="curl/7.68.0"
analyticssubmit="false" crscore=50 craction=2 crlevel="critical"
```

<!-- page 2584 -->
### FortiNDR inline inspection with other AV inspection methods

The following inspection logic applies when FortiNDR inline inspection is enabled simultaneously with other AV inspection methods. The AV engine inspection and its verdict always takes precedence because of performance. The actual behavior depends on which inspected protocol is used.

**HTTP, FTP, SSH, and CIFS protocols:**

**1.** AV engine scan; AV database and FortiSandbox database (if applicable). **a.** FortiNDR inline inspection occurs simultaneously. **2.** AV engine machine learning detection for WinPE PUPs (potentially unwanted programs). **a.** FortiNDR inline inspection occurs simultaneously. **3.** Outbreak prevention and external hash list resources. **a.** FortiNDR inline inspection occurs simultaneously.

If any AV inspection method returns an infected verdict, the FortiNDR inspection is aborted.

**POP3, IMAP, SMTP, NNTP, and MAPI protocols:**

**1.** AV engine scan; AV database and FortiSandbox database (if applicable). **2.** AV engine machine learning detection for WinPE PUPs (potentially unwanted programs). **a.** FortiNDR inline inspection occurs simultaneously. **3.** Outbreak prevention and external hash list resources. **a.** FortiNDR inline inspection occurs simultaneously.

In an AV profile, use `set fortindr-error-action {log-only | block | ignore}` to configure the action to take if FortiNDR encounters an error.

### Accepted file types

The following file types are sent to FortiNDR for inline inspection:

| 7Z ARJ BZIP BZIP2 CAB ELF | HTML JS LZH LZW MS Office documents (XML and non-XML) | RTF TAR VBA VBS WinPE (EXE) XZ |
|---|---|---|

<!-- page 2585 -->

| GZIP | PDF RAR | ZIP |
|---|---|---|

### Malware external feed from EMS

A FortiGate can pull malware external feeds from FortiClient EMS, which in turn receives malware hashes detected by FortiClients. The malware hash can be used in an antivirus profile when AV scanning is enabled with block or monitor actions. This feature is supported in proxy and flow mode.

If an external malware blocklist and the FortiGuard outbreak prevention database are also enabled in the antivirus profile, the checking order is: AV local database, EMS external feed, external malware blocklist, FortiGuard outbreak prevention database. If the EMS external feed and external malware blocklist contain the same hash value, then the EMS infection will be reported if both of them are blocked.

**To configure an EMS external feed in an antivirus profile in the GUI:**

**1.** Enable the EMS external feed: **a.** Go to *Security Fabric > Fabric Connectors* and double-click the *FortiClient EMS* card. **b.** Enable *EMS external feed* for an EMS server. **c.** Configure the other settings if needed (see Configuring FortiClient EMS on page 4870 for more details). **d.** Click *OK*. **2.** Create the antivirus profile: **a.** Go to *Security Profiles > AntiVirus* and click *Create New*. **b.** In the *Virus Outbreak Prevention* section, enable *Use EMS external feed*. **c.** Configure the other settings as needed.

<!-- page 2586 -->

**d.** Click *OK*.

**To configure an EMS external feed in an antivirus profile in the CLI:**

**1.** Enable the EMS external feed:

```
config endpoint-control fctems
    edit 2
        set status enable
        set name "WIN10-EMS"
        set server "192.168.20.10"
        set https-port 443
        set source-ip 0.0.0.0
        set pull-sysinfo enable
        set pull-vulnerabilities enable
        set pull-tags enable
        set pull-malware-hash enable
        unset capabilities
        set call-timeout 30
        set websocket-override disable
    next
end
```

**2.** Create the antivirus profile:

```
config antivirus profile
    edit "av"
        config http
            set av-scan block
        end
        config ftp
            set av-scan block
        end
        config imap
            set av-scan block
        end
        config pop3
            set av-scan block
        end
        config smtp
            set av-scan block
        end
        config cifs
            set av-scan block
        end
        set external-blocklist-enable-all enable
        set ems-threat-feed enable
    next
end
```

<!-- page 2587 -->
**Sample log**

```
# execute log filter category utm-virus
# execute log display
1: date=2021-03-19 time=16:06:46 eventtime=1616195207055607417 tz="-0700" logid="0208008217"
type="utm" subtype="virus" eventtype="ems-threat-feed" level="notice" vd="vd1" policyid=1
msg="Detected by EMS threat feed." action="monitored" service="HTTPS" sessionid=1005
srcip=10.1.100.24 dstip=172.16.200.214 srcport=54674 dstport=443 srcintf="port2"
srcintfrole="undefined" dstintf="port1" dstintfrole="undefined" proto=6 direction="incoming"
filename="creditcardSSN.pdf" quarskip="Quarantine-disabled" virus="Email scan" dtype="File Hash"
filehash="22466078c2d52dfd5ebbbd6c4207ddec6ac61aa82f960dc54cfbc83b8eb42ed1" filehashsrc="test"
url="https://172.16.200.214/hash/creditcardSSN.pdf" profile="av" agent="curl/7.68.0"
analyticssubmit="false" crscore=10 craction=2 crlevel="medium"
2: date=2021-03-19 time=16:06:13 eventtime=1616195173832494609 tz="-0700" logid="0208008216"
type="utm" subtype="virus" eventtype="ems-threat-feed" level="warning" vd="vd1" policyid=1
msg="Blocked by EMS threat feed." action="blocked" service="HTTPS" sessionid=898 srcip=10.1.100.24
dstip=172.16.200.214 srcport=54672 dstport=443 srcintf="port2" srcintfrole="undefined"
dstintf="port1" dstintfrole="undefined" proto=6 direction="incoming" filename="BouncingButton.pdf"
quarskip="Quarantine-disabled" virus="Email scan" dtype="File Hash"
filehash="a601431acd5004c37bf8fd02fccfdacbb54b27c8648d1d41ad14fa3eaf8651d3" filehashsrc="test"
url="https://172.16.200.214/hash/BouncingButton.pdf" profile="av" agent="curl/7.68.0"
analyticssubmit="false" crscore=10 craction=2 crlevel="medium"
```

### CIFS support

Antivirus scanning on Common Internet File System (CIFS) traffic is supported in flow-based and proxy-based inspection. The file filter profile handles the configuration of file filtering on CIFS. The antivirus profile handles the antivirus configuration for CIFS scanning.

<!-- page 2588 -->

File filtering for CIFS is performed by inspecting the first 4 KB of the file to identify the file's magic number. If a match occurs, CIFS file filtering prevents the CIFS command that contains that file from running. The file filter functions differently for un-encrypted and encrypted CIFS traffic:

- For un-encrypted CIFS traffic, the standalone file filter works in flow and proxy mode.

- For encrypted CIFS traffic, the CIFS profile must be enabled in the firewall policy because the SMB server’s credential settings are still be configured in CIFS profile. Using the standalone file filter only works in proxy mode.

For a CIFS profile to be available for assignment in a policy, the policy must use proxy inspection mode. See Proxy mode inspection on page 2495 for details. Note that in proxy inspection mode, special condition archive files (encrypted, corrupted, mailbomb, and so on) marked by the antivirus engine are blocked automatically.

Messages that are compressed with LZNT1, LZ77, and LZ77+Huffman algorithms can be scanned in proxy mode.

**To configure file-type filtering and antivirus scanning on CIFS traffic:**

**1.** Configure a CIFS domain controller on page 2588 **2.** Configure a CIFS profile on page 2588 **3.** Configure an antivirus profile on page 2591

### Configure a CIFS domain controller

The domain controller must be configured when CIFS traffic is encrypted. The configuration tells the FortiGate the network location of the domain controller and the superuser credentials.

For FortiGate to retrieve the domain information, the user needs to grant Replicating Directory Changes permissions in the Domain Controller (DC). See How to grant the "Replicating Directory Changes" permission for the Microsoft Metadirectory Services ADMA service account for more information.

**To configure the CIFS domain controller:**

```
config user domain-controller
    edit "SERVER_NAME"
        set hostname "host"
        set domain-name "EXAMPLE.COM"
        set username "admin-super"
        set password *********
        set ip 172.16.201.40
    next
end
```

### Configure a CIFS profile

To create a CIFS profile, configure the server credential type and create a file filter profile.

<!-- page 2589 -->

**Set the CIFS server credential type**

The CIFS server credential type can be `none`, `credential-replication`, or `credential-keytab`.

**none**

The CIFS profile assumes the CIFS traffic is unencrypted. This is the default value.

```
config firewall profile-protocol-options
    edit "cifs"
        config cifs
            set server-credential-type none
        end
    next
end
```

**credential-replication**

To decrypt CIFS traffic, FortiOS obtains the session key from the domain controller by logging in to the superuser account. The domain controller must be configured.

```
config firewall profile-protocol-options
    edit "cifs"
        config cifs
            set server-credential-type credential-replication
            set domain-controller "SERVER_NAME"
        end
    next
end
```

| **Variable** | **Description** |
|---|---|
| domain-controller <string> | The previously configured domain to decrypt CIFS traffic for. |

**credential-keytab**

To decrypt CIFS traffic, FortiOS uses a series of keytab values. This method is used when the SMB connection is authenticated by Kerberos. Keytab entries must be configured, and are stored in FortiOS in plaintext.

```
config firewall profile-protocol-options
    edit "cifs"
        config cifs
            set server-credential-type credential-keytab
            config server-keytab
                edit "keytab1"
                    set keytab
"BQIAAABFAAEAC0VYQU1QTEUuQ09NAAdleGFtcGxlAAAAAVUmAlwBABIAILdV5P6NXT8RrTvapcMJQxDYCjRQiD0BzxhwS9h0V
gyM"
                next
            end
        end
    next
end
```

<!-- page 2590 -->
| **Variable** | **Description** |
|---|---|
| keytab <keytab> | Base64 encoded keytab file containing the credentials of the server. |

**Configure CIFS file filtering**

Multiple rules can be added to a file filter profile. See File filter on page 2875.

**To configure a file filter for CIFS traffic:**

```
config file-filter profile
    edit "cifs"
        set comment "block zip files on unencrypted cifs traffic"
        set feature-set flow
        set replacemsg-group ''
        set log enable
        config rules
            edit "rule1"
                set protocol cifs
                set action block
                set direction any
                set password-protected any
                set file-type zip
            next
        end
    next
end
```

| **Variable** | **Description** |
|---|---|
| comment <string> | A brief comment describing the entry. |
| feature-set {flow \| proxy} | Flow or proxy mode feature set (default = `flow`). |
| replacemsg-group <string> | Replacement message group. |
| log {enable \| disable} | Enable/disable file filter logging (default = `enable`). |
| scan-archive-contents [enable \| disable] | Enable/disable scanning of archive contents (default = `enable`). |
| protocol {http ftp smtp imap pop3 mapi cifs ssh} | Filter based on the specified protocol(s). |
| action {log-only \| block} | The action to take for matched files: • `log-only`: Allow the content and write a log message (default). • `block`: Block the content and write a log message. |
| **Variable** | **Description** |
| direction {incoming \| outgoing \| any} | Match files transmitted in the session's originating (`incoming`) and/or reply (`outgoing`) direction (default = `any`). |
| password-protected [yes \| any] | Match only password-protected files (`yes`) or any file (default = `any`). |
| file-type <file_type> | The file types to be matched. See Supported file types on page 2877 for details. |

<!-- page 2591 -->

### Configure an antivirus profile

The antivirus profile handles the antivirus configuration for CIFS scanning.

**To configure an antivirus profile:**

```
config antivirus profile
    edit "av"
        ...
        config cifs
            set av-scan {disable | block | monitor}
            set outbreak-prevention {disable | block | monitor}
            set external-blocklist {disable | block | monitor}
            set quarantine {enable | disable}
            set archive-block {encrypted corrupted partiallycorrupted multipart nested mailbomb
fileslimit timeout unhandled}
            set archive-log {encrypted corrupted partiallycorrupted multipart nested mailbomb
fileslimit timeout unhandled}
            set emulator {enable | disable}
        end
    next
end
```

| **Variable** | **Description** |
|---|---|
| av-scan | Enable antivirus scan service: • `disable`: Disable (default). • `block`: Block the virus infected files. • `monitor`: Log the virus infected files. |
| outbreak-prevention {disable \| block \| monitor} | Enable the virus outbreak prevention service: • `disable`: Disable (default). • `block`: Block the matched files. • `monitor`: Log the matched files. |
| external-blocklist {disable \| block \| monitor} | Enable the external blocklist: • `disable`: Disable (default). • `block`: Block the matched files. • `monitor`: Log the matched files. |
| **Variable** | **Description** |
| quarantine {enable \| disable} | Enable/disable quarantine for infected files (default = `disable`). |
| archive-block {encrypted corrupted partiallycorrupted multipart nested mailbomb fileslimit timeout unhandled} | Select the archive types to block: • `encrypted`: Block encrypted archives. • `corrupted`: Block corrupted archives. • `partiallycorrupted`: Block partially corrupted archives. • `multipart`: Block multipart archives. • `nested`: Block nested archives. • `mailbomb`: Block mail bomb archives. • `fileslimit`: Block exceeded archive files limit. • `timeout`: Block scan timeout. • `unhandled`: Block archives that FortiOS cannot open. |
| archive-log {encrypted corrupted partiallycorrupted multipart nested mailbomb fileslimit timeout unhandled} | Select the archive types to log: • `encrypted`: Log encrypted archives. • `corrupted`: Log corrupted archives. • `partiallycorrupted`: Log partially corrupted archives. • `multipart`: Log multipart archives. • `nested`: Log nested archives. • `mailbomb`: Log mail bomb archives. • `fileslimit`: Log exceeded archive files limit. • `timeout`: Log scan timeout. • `unhandled`: Log archives that FortiOS cannot open. |
| emulator {enable \| disable} | Enable/disable the virus emulator (default = `enable`). |

<!-- page 2592 -->

### Log samples

File-type detection events generated by CIFS profiles are logged in the `utm-file-filter` log category. Antivirus detection over the CIFS protocol generates logs in the `utm-virus` category. See the FortiOS Log Message Reference for more information.

**Logs generated by CIFS profile file filter:**

```
date=2024-01-02 time=10:47:30 eventtime=1704221249421998774 tz="-0800" logid="1900064001"
type="utm" subtype="file-filter" eventtype="file-filter" level="notice" vd="root" policyid=1
poluuid="f4fe48a4-938c-51ee-8856-3e84e3b24af4" policytype="policy" sessionid=3985
srcip=13.13.13.13 srcport=49481 srccountry="United States" srcintf="port2" srcintfrole="undefined"
srcuuid="d2f06fda-15e7-51ee-0d22-faaf5170dad2" dstip=104.21.235.207 dstport=443 dstcountry="United
States" dstintf="port1" dstintfrole="undefined" dstuuid="d2f06fda-15e7-51ee-0d22-faaf5170dad2"
proto=6 service="HTTPS" profile="default" direction="incoming" action="log-only"
url="https://png2.cleanpng.com/dy/transparent.png" hostname="png2.cleanpng.com" agent="Mozilla/5.0
(Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0
Safari/537.36" httpmethod="GET" referralurl="https://www.cleanpng.com/" rulename="2"
filename="transparent.png" filesize=803672 filetype="png" msg="File was detected by file filter."
date=2024-01-02 time=10:52:01 eventtime=1704221520563734347 tz="-0800" logid="1900064000"
type="utm" subtype="file-filter" eventtype="file-filter" level="warning" vd="root" policyid=1
poluuid="f4fe48a4-938c-51ee-8856-3e84e3b24af4" policytype="policy" sessionid=4371
srcip=13.13.13.13 srcport=49639 srccountry="United States" srcintf="port2" srcintfrole="undefined"
srcuuid="d2f06fda-15e7-51ee-0d22-faaf5170dad2" dstip=104.21.235.207 dstport=443 dstcountry="United
States" dstintf="port1" dstintfrole="undefined" dstuuid="d2f06fda-15e7-51ee-0d22-faaf5170dad2"
proto=6 service="HTTPS" profile="default" direction="incoming" action="blocked"
url="https://png2.cleanpng.com/dy/realistic.png" hostname="png2.cleanpng.com" agent="Mozilla/5.0
(Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0
Safari/537.36" httpmethod="GET" referralurl="https://www.cleanpng.com/" rulename="2"
filename="realistic.png" filesize=3371220 filetype="png" msg="File was blocked by file filter."
```

<!-- page 2593 -->
**Logs generated by AV profile for infections detected over CIFS:**

```
date=2019-04-09 time=15:19:02 logid="0204008202" type="utm" subtype="virus" eventtype="outbreak-
prevention" level="warning" vd="vdom1" eventtime=1554848342519005401 msg="Blocked by Virus
Outbreak Prevention service." action="blocked" service="SMB" sessionid=177 srcip=10.1.100.11
dstip=172.16.200.44 srcport=37444 dstport=445 srcintf="wan2" srcintfrole="wan" dstintf="wan1"
dstintfrole="wan" policyid=1 proto=6 direction="incoming" filename="outbreak\\zhvo_test.com"
quarskip="File-was-not-quarantined." virus="503e99fe40ee120c45bc9a30835e7256fff3e46a" dtype="File
Hash" filehash="503e99fe40ee120c45bc9a30835e7256fff3e46a" filehashsrc="fortiguard" profile="av"
analyticssubmit="false" crscore=50 craction=2 crlevel="critical"
date=2019-04-09 time=15:18:59 logid="0211008192" type="utm" subtype="virus" eventtype="infected"
level="warning" vd="vdom1" eventtime=1554848339909808987 msg="File is infected." action="blocked"
service="SMB" sessionid=174 srcip=10.1.100.11 dstip=172.16.200.44 srcport=37442 dstport=445
srcintf="wan2" srcintfrole="wan" dstintf="wan1" dstintfrole="wan" policyid=1 proto=6
direction="incoming" filename="sample\\eicar.com" quarskip="File-was-not-quarantined."
virus="EICAR_TEST_FILE" dtype="Virus" ref="http://www.fortinet.com/ve?vn=EICAR_TEST_FILE"
virusid=2172 profile="av"
analyticscksum="275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f"
analyticssubmit="false" crscore=50 craction=2 crlevel="critical"
```

### Label-based sandbox exemptions for sensitive data control

Support added for sandbox submission exemptions based on AIP/MPIP labels, enabling FortiGate to respect data governance policies and prevent sensitive files from leaving the network. This provides more granular control than exemptions based solely on file types.

```
config antivirus profile
    edit <name>
        set analytics-ignore-mpip <string>
    next
end
```

Sandbox submission exemptions can be configured based on Microsoft Purview Information Protection (MPIP/AIP) labels. These labels can come from remote connectors (Microsoft 365/Azure) or be defined as local GUID-based labels. The antivirus profile’s analytics-ignore-mpip option is used to enforce these exemptions during post-transfer scanning.

<!-- page 2594 -->

### Use case 1

When an Azure SDN connector syncs Microsoft 365 sensitivity labels, selecting the corresponding remote MPIP label for `analytics-ignore-mpip` lets FortiGate skip sandbox submissions for files tagged with that label while still analyzing all others.

**1.** Configure an MPIP external connector and a DLP label that uses the external connector's labels. See Sensitivity labels for a sample configuration. **2.** Configure an antivirus profile that uses the DLP label:

```
config antivirus profile
    edit "FSA_IGNORE_MPIP_REMOTE"
        set feature-set proxy
        set analytics-ignore-mpip "remote_label_azure"
        config http
            set av-scan monitor
            set fortisandbox monitor
        end
    next
end
```

**3.** Download a file from an HTTP server that matches the MPIP label. No logs are created, as the file is not submitted to FortiSandbox.

```
# execute log display
0 logs found.
0 logs returned.
```

**4.** Download a file from an HTTP server that does not matches the MPIP label. Antivirus FortiSandbox submission logs are created:

```
# execute log display
2 logs found.
2 logs returned.
1: date=2025-10-06 time=15:39:55 eventtime=1759790394976263532 tz="-0700" logid="0201009233"
type="utm" subtype="virus" eventtype="analytics" level="information" vd="vdom1" policyid=2
poluuid="2802b718-8c5a-51f0-0eaa-af53d454e7fc" policytype="policy" msg="File submitted to
Sandbox." action="analytics" service="HTTP" sessionid=144855 srcip=10.1.100.252
dstip=172.16.200.204 srcport=63711 dstport=80 srccountry="Reserved" dstcountry="Reserved"
srcintf="port2" srcintfrole="lan" dstintf="port3" dstintfrole="lan" srcuuid="eb7a7402-4489-
51ef-4afd-ca286e50ca04" dstuuid="eb7a7402-4489-51ef-4afd-ca286e50ca04" proto=6
direction="incoming" filename="Sample_spreadsheet_personal.xlsx" filetype="msofficex"
url="http://172.16.200.204/sandbox/aip_labels/Sample_spreadsheet_personal.xlsx" profile="FSA_
IGNORE_MPIP_REMOTE" agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:142.0) Gecko/20100101
Firefox/142.0" httpmethod="GET" referralurl="http://172.16.200.204/sandbox/aip_labels/"
analyticscksum="7cdcd7bb2a50c16418c15258327ee33f46c9919ee82082ed0886b19236049eed"
analyticssubmit="true"
2: date=2025-10-06 time=15:39:55 eventtime=1759790394976252778 tz="-0700" logid="0201009238"
type="utm" subtype="virus" eventtype="analytics" level="information" vd="vdom1"
srcip=10.1.100.252 dstip=172.16.200.204 srcport=63711 dstport=80 action="monitored"
service="HTTP" filename="Sample_spreadsheet_personal.xlsx" fsaverdict="clean"
analyticscksum="7cdcd7bb2a50c16418c15258327ee33f46c9919ee82082ed0886b19236049eed"
dtype="fortisandbox"
```

<!-- page 2595 -->
### Use case 2

When a local MPIP label with a Globally Unique Identifier (GUID) is assigned for `analytics-ignore-mpip`, FortiGate bypasses sandbox submission for files carrying that label, keeping sensitive internal data within the network.

**1.** Configure a local MPIP label. See Sensitivity labels for a sample configuration. **2.** Configure an antivirus profile that uses the local label:

```
config antivirus profile
    edit "FSA_IGNORE_MPIP_REMOTE"
        set feature-set proxy
        set analytics-ignore-mpip "local_label"
        config http
            set av-scan monitor
            set fortisandbox monitor
        end
    next
end
```

**3.** Download a file from an HTTP server that matches a GUID defined in the local label. No logs are created, as the file is not submitted to FortiSandbox.

```
# execute log display
0 logs found.
0 logs returned.
```

**4.** Download a file from an HTTP server that does not matches any of GUID defined in the local label. Antivirus FortiSandbox submission logs are created:

```
# execute log display
2 logs found.
2 logs returned.
1: date=2025-10-06 time=16:19:46 eventtime=1759792785952026788 tz="-0700" logid="0201009238"
type="utm" subtype="virus" eventtype="analytics" level="information" vd="vdom1"
srcip=10.1.100.252 dstip=172.16.200.204 srcport=63811 dstport=80 action="monitored"
service="HTTP" filename="Fortigate_fsa_integration_general_anyone_unrestricted.docx"
fsaverdict="clean"
analyticscksum="e0fb1e820302e59cc1b501fc7b2841706705c0c6dcee943f746679044eadb37e"
dtype="fortisandbox"
2: date=2025-10-06 time=16:19:46 eventtime=1759792785952002181 tz="-0700" logid="0201009233"
type="utm" subtype="virus" eventtype="analytics" level="information" vd="vdom1" policyid=2
poluuid="2802b718-8c5a-51f0-0eaa-af53d454e7fc" policytype="policy" msg="File submitted to
Sandbox." action="analytics" service="HTTP" sessionid=146076 srcip=10.1.100.252
dstip=172.16.200.204 srcport=63811 dstport=80 srccountry="Reserved" dstcountry="Reserved"
srcintf="port2" srcintfrole="lan" dstintf="port3" dstintfrole="lan" srcuuid="eb7a7402-4489-
51ef-4afd-ca286e50ca04" dstuuid="eb7a7402-4489-51ef-4afd-ca286e50ca04" proto=6
direction="incoming" filename="Fortigate_fsa_integration_general_anyone_unrestricted.docx"
filetype="msofficex" url="http://172.16.200.204/sandbox/aip_labels/Fortigate_fsa_integration_
general_anyone_unrestricted.docx" profile="FSA_IGNORE_MPIP_REMOTE" agent="Mozilla/5.0 (Windows
NT 10.0; Win64; x64; rv:142.0) Gecko/20100101 Firefox/142.0" httpmethod="GET"
referralurl="http://172.16.200.204/sandbox/aip_labels/"
analyticscksum="e0fb1e820302e59cc1b501fc7b2841706705c0c6dcee943f746679044eadb37e"
analyticssubmit="true"
```

<!-- page 2596 -->
## Configuration examples

This section includes the following examples:

- Content disarm and reconstruction on page 2596

- FortiGuard outbreak prevention on page 2598

- External malware block list on page 2607

- Exempt list for files based on individual hash on page 2610

- Downloading quarantined files in archive format on page 2611

### Content disarm and reconstruction

In this example, a Microsoft Office document, such as a Microsoft OneNote file, with an embedded hyperlink (that redirects to an external website) is sent to the receiver. When the user receives the file, the hyperlink in the document is deactivated. See Content disarm and reconstruction on page 2539 for more information.

**To configure CDR:**

**1.** Go to *Security Profiles > AntiVirus*. **2.** Edit an antivirus profile, or create a new one. **3.** Set *Feature set* to *Proxy-based*. **4.** Under *Inspected Protocols*, enable one or more protocols to inspect. **5.** Enable *AntiVirus scan*. **6.** Under *APT Protection Options*, enable *Content Disarm and Reconstruction*.

<!-- page 2597 -->

**7.** Enable *Retain original file after CDR*, and select a quarantine location from the available options:

| Quarantine locally | Saves the original document file to disk (if possible) or a connected FortiAnalyzer based on the FortiGate log settings (`config log` `fortianalyzer setting`). |
|---|---|
| Send to FortiSandbox | Saves the original document file to a connected FortiSandbox. |

When *Retain original file after CDR* is disabled, the original document file is discarded. **8.** Click *OK*. **9.** Go to *Log & Report > Security Events* to view CDR events in Antivirus logs. In the following example, an AntiVirus log file includes a CDR event for an embedded hyperlink in an RTF file.

**To edit the CDR detection parameters:**

By default, stripping of all active Microsoft Office and PDF content types are enabled. In this example, stripping macros in Microsoft Office documents will be disabled.

```
config antivirus profile
    edit av
        config content-disarm
            set office-macro disable
            set detect-only {enable | disable}
            set cover-page {enable | disable}
        end
    next
end
```

<!-- page 2598 -->
Where:

| `detect-only` | Only detect disarmable files, do not alter content. Disabled by default. |
|---|---|
| `cover-page` | Attach a cover page to the file's content when the file has been processed by CDR. Enabled by default. |

### FortiGuard outbreak prevention

This example demonstrates how to enable FortiGuard Virus Outbreak Protection Service (VOS). See Virus outbreak prevention on page 2539 for more information.

**To verify FortiGuard antivirus license information:**

**1.** Go to *System > FortiGuard*. **2.** In the *Subscriptions > Licensed* tab, expand the *Advanced Malware Protection* entitlement section and locate the *Virus outbreak prevention with file checksum query* entry.

**3.** See the instructions in the video How to Purchase or Renew FortiGuard Services, if required.

**To enable FortiGuard outbreak prevention:**

**1.** Go to *Security Profiles > AntiVirus*. **2.** Edit an antivirus profile, or create a new one. **3.** Under *Virus Outbreak Prevention*, enable *Use FortiGuard outbreak prevention database* and select *Block* or *Monitor*.

<!-- page 2599 -->

**4.** Click *OK*.

**To verify FortiGuard antivirus license information:**

```
# diagnose debug rating
Locale
             : english
Service
             : Web-filter
Status
             : Enable
License
             : Contract
Service
             : Antispam
Status
             : Disable
Service
             : Virus Outbreak Prevention
Status
             : Enable
License
             : Contract
-=- Server List (Tue Feb 19 16:36:15 2019) -=-
IP
                       Weight
                                 RTT Flags
                                            TZ
                                                 Packets
                                                          Curr Lost Total Lost
Updated Time
192.168.100.185
                         -218
                                   2 DI
                                            -8
                                                     113
                                                                  0
                                                                             0 Tue Feb 19
16:35:55 2019
```

**To enable all scanunit debug categories:**

```
# diagnose sys scanunit debug all
Set meta-category: all(0xffffffff)
Enabled categories(0xffffffff): daemon job quarantine analytics outbreak-prevention dlp antispam
file-filter
# diagnose debug enable
# su 4739 open
su 4739 req vfid 1 id 1 ep 0 new request, size 313, policy id 1, policy type 0
su 4739 req vfid 1 id 1 ep 0 received; ack 1, data type: 0
su 4739 job 1 request info:
su 4739 job 1
                client 10.1.100.11:39412 server 172.16.200.44:80
su 4739 job 1
                object_name 'zhvo_test.com'
su 4739 file-typing NOT WANTED options 0x0 file_filter no
su 4739 enable databases 0b (core mmdb extended)
su 4739 job 1 begin http scan
su 4739 scan file 'zhvo_test.com' bytes 68
su 4739 job 1 outbreak-prevention scan, level 0, filename 'zhvo_test.com'
su 4739 scan result 0
su 4739 job 1 end http scan
su 4739 job 1 inc pending tasks (1)
su 4739 not wanted for analytics: analytics submission is disabled (m 0 r 0)
su 4739 job 1 suspend
su 4739 outbreak-prevention recv error
su 4739 ftgd avquery id 0 status 1
su 4739 job 1 outbreak-prevention infected entryid=0
su 4739 report AVQUERY infection priority 1
su 4739 insert infection AVQUERY SUCCEEDED loc (nil) off 0 sz 0 at index 0 total infections 1
error 0
su 4739 job 1 dec pending tasks 0
su 4739 job 1 send result
su 4739 job 1 close
su 4739 outbreak-prevention recv error
```

<!-- page 2600 -->
FortiGuard provides several sample files to test the AV configuration on the FortiGate, which are available to download from https://www.fortiguard.com/sample-files. Test the *Virus Outbreak Prevention* feature by downloading *VO Sample* file. See Example 3: VO sample file on page 2551.

### Zero-day malware stream scanning

Zero-day malware stream scanning enables real-time delivery of malware IOCs (Indicators of Compromise) to FortiGate devices using the `fortimq` daemon and AMQP (Advanced Message Queuing Protocol) notifications.

The `fortimq` daemon is the AMQP client on FortiGate that connects to Fortinet's cloud server (`fortimq-cloud`). It acts as a proxy for other FortiOS daemons to receive real-time, event-driven updates from Fortinet's cloud infrastructure, eliminating the need for polling or persistent HTTP connections. For zero-day malware stream scanning, `fortimq` receives push notifications that trigger the delivery of malware hash updates, allowing FortiGate to maintain an up-to-date malware hash database. See AMQP-powered subscription notifications for FortiGuard on page 4402 for more information about the `fortimq` daemon and AMQP.

FortiGate automatically maintains an up-to-date malware hash database, removing outdated entries and optimizing performance without manual intervention.

A FortiSandbox Advanced (FSAC) or FortiSandbox Advanced Plus (FSAP) license is required for FortiGate to receive malware hash updates.

This topic includes the following information:

- Enabling fortimq daemon and notifications on page 2600

- How FortiGate receives malware-hash updates on page 2601

- Example 1: blocking malicious files on HTTP protocol on page 2602

- Example 2: monitoring malicious files on MAPI protocol on page 2605

- Troubleshooting commands on page 2607

### Enabling fortimq daemon and notifications

The fortimq deamon can be enabled in the CLI and requires the following configuration:

<!-- page 2601 -->

- FortiGuard Anycast must be enabled.

- Cloud communications must be enabled.

- Notifications must be enabled.

**To enable fortimq daemon in the CLI:**

**1.** Enable fortimq daemon:

```
config system fortiguard
   set fortiguard-anycast enable
end
config system global
    set cloud-communication enable
end
```

**2.** Enable notifications:

```
config system fortiguard
   set subscribe-update notification enable
end
```

**3.** Confirm FortiGate is connected to fortimq daemon and able to receive messages:

```
# diagnose test application fortimq 1
connection status: connected
    acct: 901713
    fqdn: globalfortimq.fortinet.net
    port: 5671
    next-channel: 2
    msg count: 46266
    attempts: 0
```

### How FortiGate receives malware-hash updates

In this example, FGT_A is configured to use post-transfer scanning to FortiGate Cloud Sandbox to monitor for malware. FGT_B is configured to use zero-day malware stream scanning and receive messages through fortimq daemon.

This example uses a sample malicious file with the hash value 71e4d6a0cc41d47e49ac0eeb45a26b2afefdd920538078eeda89b0c8f01bf622.

<!-- page 2602 -->

The user on Client1, downloads a malicious file, and FGT_A submits the file to FortiGate Cloud Sandbox for analysis. FortiGate Cloud Sandbox determines the file is malicious, and sends the verdict to FGT_A. FGT_B also receives the malware-hash update from fortimg daemon. Following is a summary of this process:

**1.** FGT_A generates a log for the submission to FortiGate Cloud Sandbox:

```
1: date=2025-03-25 time=14:06:39 eventtime=1742936798824763123 tz="-0700" logid="0201009233"
type="utm" subtype="virus" eventtype="analytics" level="information" vd="vdom1" policyid=1
poluuid="f820fc12-f07d-51ef-10a7-9ce92adafc22" policytype="policy" msg="File submitted to
Sandbox." action="analytics" service="HTTP" sessionid=2176 srcip=10.1.100.201
dstip=192.241.205.137 srcport=33454 dstport=80 srccountry="Reserved" dstcountry="United
States" srcintf="port2" srcintfrole="lan" dstintf="port3" dstintfrole="lan" srcuuid="eb7a7402-
4489-51ef-4afd-ca286e50ca04" dstuuid="eb7a7402-4489-51ef-4afd-ca286e50ca04" proto=6
direction="incoming" filename="fsa_downloader_1bf622.exe" filetype="exe"
url="http://rb3.ftnt.io/downloader/0.21385215657678536" profile="fgt_a_analytics_submit"
agent="Wget/1.20.3 (linux-gnu)" httpmethod="GET"
analyticscksum="71e4d6a0cc41d47e49ac0eeb45a26b2afefdd920538078eeda89b0c8f01bf622"
analyticssubmit="true"
```

**2.** FGT_A receives the verdict from FortiGate Cloud Sandbox:

```
1: date=2025-03-25 time=14:12:13 eventtime=1742937133549596694 tz="-0700" logid="0201009238"
type="utm" subtype="virus" eventtype="analytics" level="notice" vd="vdom1" srcip=10.1.100.201
dstip=192.241.205.137 srcport=33454 dstport=80 action="monitored" service="HTTP"
filename="fsa_downloader_1bf622.exe" fsaverdict="high risk"
analyticscksum="71e4d6a0cc41d47e49ac0eeb45a26b2afefdd920538078eeda89b0c8f01bf622"
dtype="fortisandbox"
```

**3.** FGT_B receives the malware-hash update from fortimq daemon within one minute and adds the new value to the scanunit file-has list.

```
# diagnose sys scanunit file-hash query sha256
71e4d6a0cc41d47e49ac0eeb45a26b2afefdd920538078eeda89b0c8f01bf622
0-day malware-stream '71e4d6a0cc41d47e49ac0eeb45a26b2afefdd920538078eeda89b0c8f01bf622'
description 'FSA/RISK_HIGH|FSA3KET320000157|7609597837562012709'
```

### Example 1: blocking malicious files on HTTP protocol

In this example, zero-day malware stream scanning is enabled on FGT_B and set to block and log malicious files on the HTTP protocol. The configuration includes:

- Enabling fortimq daemon and notifications. See Enabling fortimq daemon and notifications on page 2600.

- Configuring an AntiVirus profile to use zero-day malware stream scanning to block malicious files

**To configure an AntiVirus profile in the GUI:**

**1.** Go to *Security Profiles > AntiVirus*, and click *Create New*. **2.** Set the following options:

- Enter a name, such as block_0_day.

- Enable *AntiVirus scan* and select *Monitor*.

- Set *Feature set* to *Proxy-based*.

<!-- page 2603 -->

- Enable *HTTP*.

- Enable *Use 0-day malware stream scanning* and select *Block*.

- Set the other options as desired.

**3.** Click *OK* to save the profile.

**To configure an AntiVirus profile in the CLI:**

```
config antivirus profile
    edit "block_0_day"
        set feature-set proxy
        config http
            set av-scan monitor
            set malware-stream block
        end
    next
end
```

When the user on Client2 attempts to download a malicious file, FGT_B blocks the file and displays the HTTP block replacement message:

<!-- page 2604 -->

FGT_B adds the *block* action to the security event logs:

- In the GUI, go to *Log & Report > Security Events*:

- In the CLI:

```
1: date=2025-03-25 time=14:14:40 eventtime=1742937280529792875 tz="-0700" logid="0210008244"
type="utm" subtype="virus" eventtype="0-day-malware-stream" level="warning" vd="vdom1"
policyid=1 poluuid="fdd6254c-09a5-51f0-537c-7cbbf7b452fa" policytype="policy" msg="Blocked by
0-day malware stream." action="blocked" service="HTTP" sessionid=5921 srcip=10.1.100.252
dstip=192.241.205.137 srcport=50448 dstport=80 srccountry="Reserved" dstcountry="United
States" srcintf="port1" srcintfrole="undefined" dstintf="port9" dstintfrole="undefined"
srcuuid="b97d1360-09a5-51f0-7394-2ac219c6ac54" dstuuid="b97d1360-09a5-51f0-7394-2ac219c6ac54"
proto=6 direction="incoming" filename="fsa_downloader_1bf622.exe" quarskip="Quarantine-
disabled" virus="FSA/RISK_HIGH|FSA3KET320000157|7609597837562012709" viruscat="File Hash"
dtype="0-day-malware-stream" itype="0-day-malware-stream"
filehash="71e4d6a0cc41d47e49ac0eeb45a26b2afefdd920538078eeda89b0c8f01bf622"
url="http://rb3.ftnt.io/downloader/0.21385215657678536" profile="block_0_day"
agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko)
Chrome/134.0.0.0 Safari/537.36 Edg/134.0.0.0" httpmethod="GET" analyticssubmit="false
```

<!-- page 2605 -->
### Example 2: monitoring malicious files on MAPI protocol

In this example, zero-day malware stream scanning is enabled on FGT_B and set to monitor and log malicious files on the MAPI protocol. The configuration includes:

- Enabling fortimq daemon and notifications. See Enabling fortimq daemon and notifications on page 2600.

- Configuring an AntiVirus profile to use zero-day malware stream scanning and monitor malicious files

**To configure an AntiVirus profile in the GUI:**

**1.** Go to *Security Profiles > AntiVirus*, and click *Create New*. **2.** Set the following options:

- Enter a name, such as monitor_0_day.

- Enable *AntiVirus scan* and select *Monitor*.

- Set *Feature set* to *Proxy-based*.

- Enable *MAPI*.

- Enable *Use 0-day malware stream scanning* and select *Monitor*.

- Set the other options as desired.

**3.** Click *OK* to save the profile.

<!-- page 2606 -->

**To configure FGT_B in the CLI:**

```
config antivirus profile
    edit "monitor_0_day"
        set feature-set proxy
        config mapi
            set av-scan monitor
            set malware-stream monitor
        end
    next
end
```

When the user on Client2 receives an email through MAPI protocol, FGT_B adds the *monitored* action to the security event logs:

- In the GUI, go to *Log & Report > Security Events*:

- In the CLI:

```
1: date=2025-03-25 time=14:53:50 eventtime=1742939630098052082 tz="-0700" logid="0210008245"
type="utm" subtype="virus" eventtype="0-day-malware-stream" level="notice" vd="vdom1"
policyid=1 poluuid="fdd6254c-09a5-51f0-537c-7cbbf7b452fa" policytype="policy" msg="Detected by
0-day malware stream." action="monitored" service="MAPI" sessionid=6797 srcip=10.1.100.252
dstip=172.16.200.200 srcport=50616 dstport=443 srccountry="Reserved" dstcountry="Reserved"
srcintf="port1" srcintfrole="undefined" dstintf="port9" dstintfrole="undefined"
srcuuid="b97d1360-09a5-51f0-7394-2ac219c6ac54" dstuuid="b97d1360-09a5-51f0-7394-2ac219c6ac54"
proto=6 direction="incoming" filename="malware_stream_sample" quarskip="Quarantine-disabled"
virus="FSA/RISK_HIGH|FSA3KET320000157|7609597837562012709" viruscat="File Hash" dtype="0-day-
malware-stream" itype="0-day-malware-stream"
filehash="71e4d6a0cc41d47e49ac0eeb45a26b2afefdd920538078eeda89b0c8f01bf622" profile="block_0_
day" from="\"av_user2@ftntqa.com\" <av_user2@ftntqa.com>" to="\"Antivirus
                                                                          User1\" <av_
user1@ftntqa.com>" sender="\"av_user2@ftntqa.com\" <av_user2@ftntqa.com>"
recipient="\"Antivirus
                        User1\" <av_user1@ftntqa.com>" subject="test Tue, 25 Mar 2025 21:53:44
+0000" attachment="yes" analyticssubmit="false"
```

<!-- page 2607 -->
### Troubleshooting commands

The following diagnose commands can be used for troubleshooting:

```
# diagnose test application fortimq <level>
```

| **Level** | **Description** |
|---|---|
| 1 | fortimq status |
| 2 | dump ipc links |
| 3 | dump bindings |
| 4 | dump queue info |
| 5 | dump dns info |
| 6 | dump state info |
| 7 | dump timer info |
| 8 | dump unbound payloads |
| 9 | dump amqp client errors |
| 99 | restart fortimq daemon |

### External malware block list

This example demonstrates creating and implementing an external malware block list. See External malware block list on page 2540 for more information.

**To create the external block list:**

**1.** Create the malware hash list. The malware hash list follows a strict format in order for its contents to be valid. Malware hash signature entries must be separated into each line. A valid signature needs to follow this format:

```
# MD5 Entry with hash description
aa67243f746e5d76f68ec809355ec234
                                  md5_sample1
# SHA1 Entry with hash description
a57983cb39e25ab80d7d3dc05695dd0ee0e49766
                                          sha1_sample2
# SHA256 Entry with hash description
ae9bc0b4c5639d977d720e4271da06b50f7c60d1e2070e9c75cc59ab30e49379
                                                                 sha256_sample1
# Entry without hash description
0289b0d967cb7b1fb1451339c7b9818a621903090e0020366ab415c549212521
# Invalid entries
7688499dc71b932feb126347289c0b8a_md5_sample2
7614e98badca10b5e2d08f8664c519b7a906fbd5180ea5d04a82fce9796a4b87sha256_sample3
```

<!-- page 2608 -->
**2.** Configure the external malware block list source: **a.** Go to *Security Fabric > External Connectors* and click *Create New*. **b.** Click *Malware Hash*. **c.** Configure the settings as needed. The URI must point to the malware hash list on the remote server. **d.** Click *OK*. **3.** To view entries inside the malware block list on the *External Connectors* page, hover over the malware hash card and click *View Entries*.

**To configure antivirus to use an external block list in the GUI:**

**1.** Go to *Security Profiles > AntiVirus* and edit the antivirus profile. **2.** In the *Virus Outbreak Prevention* section, enable *Use external malware block list* and click *Specify*. **3.** Click the *+* in the field and select an external feed. **4.** Optionally, enable *Quarantine*.

**5.** Configure the other settings as needed. **6.** Click *OK*.

**To configure antivirus to use an external block list in the CLI:**

```
config antivirus profile
    edit "Demo"
        set feature-set proxy
        set mobile-malware-db enable
        config http
            set av-scan disable
            set outbreak-prevention block
            set external-blocklist block
            set quarantine enable
            set emulator enable
            set content-disarm disable
        end
        config ftp
            set av-scan disable
            set outbreak-prevention block
            set external-blocklist block
            set quarantine enable
            set emulator enable
        end
        config imap
            set av-scan monitor
            set outbreak-prevention block
            set external-blocklist block
            set quarantine enable
            set emulator enable
            set executables default
            set content-disarm disable
        end
        config pop3
            set av-scan monitor
            set outbreak-prevention block
            set external-blocklist block
            set quarantine enable
            set emulator enable
            set executables default
            set content-disarm disable
        end
        config smtp
            set av-scan monitor
            set outbreak-prevention block
            set external-blocklist block
            set quarantine enable
            set emulator enable
            set executables default
            set content-disarm disable
        end
        config mapi
            set av-scan monitor
            set outbreak-prevention block
            set external-blocklist block
            set quarantine enable
            set emulator enable
            set executables default
        end
        config nntp
            set av-scan disable
            set outbreak-prevention disable
            set external-blocklist disable
            set quarantine disable
            set emulator enable
        end
        config cifs
            set av-scan monitor
            set outbreak-prevention block
            set external-blocklist block
            set quarantine enable
            set emulator enable
        end
        config ssh
            set av-scan disable
            set outbreak-prevention disable
            set external-blocklist disable
            set quarantine disable
            set emulator enable
        end
        set outbreak-prevention-archive-scan enable
        set external-blocklist-enable-all disable
        set external-blocklist "malhash1"
        set av-virus-log enable
        set av-block-log enable
        set extended-log disable
        set scan-mode default
    next
end
```

<!-- page 2610 -->
The quarantine setting is configured in each protocol (`set quarantine`). The malware external feed is also specified (`set external-blocklist-enable-all disable`) to the external connector, malhash1 (`set` `external-blocklist "malhash1"`).

**To verify the scanunit daemon updated itself with the external hashes:**

```
# diagnose sys scanunit malware-list list
md5 'aa67243f746e5d76f68ec809355ec234' profile 'malhash1' description 'md5_sample1'
sha1 'a57983cb39e25ab80d7d3dc05695dd0ee0e49766' profile 'malhash1' description 'sha1_sample2'
sha256 '0289b0d967cb7b1fb1451339c7b9818a621903090e0020366ab415c549212521' profile 'malhash1'
description ''
sha256 'ae9bc0b4c5639d977d720e4271da06b50f7c60d1e2070e9c75cc59ab30e49379' profile 'malhash1'
description 'sha256_sample1'
```

### Exempt list for files based on individual hash

The antivirus exempt list allows users to exempt known safe files that happen to be incorrectly classified as malicious by the AV signature and AV engine scan. Users can specify file hashes in MD5, SHA1, or SHA256 for matching, which are applied at a per-VDOM level. When matched, the FortiGate ignores the AV scan verdict so that the corresponding UTM behavior defined in the AV profile is not performed.

```
config antivirus exempt-list
    edit
<name>
        set hash-type {md5 | sha1 | sha256}
        set hash <string>
        set status {enable | disable}
    next
end
```

<!-- page 2611 -->
The exempt list does not apply to results from outbreak prevention, machine learning, FortiNDR, or FortiSandbox inline scans.

In this example, an antivirus exempt list is configured for the EICAR anti-malware test file. Although the antivirus profile is configured to block HTTP, the client is able to download the file.

**To configure an antivirus exempt list:**

**1.** Configure the antivirus profile:

```
config antivirus profile
    edit "av"
        set feature-set proxy
        config http
            set av-scan block
        end
    next
end
```

**2.** Configure the antivirus exempt list:

```
config antivirus exempt-list
    edit "test-hash"
        set comment "eicar.com"
        set hash-type md5
        set hash "44d88612fea8a8f36de82e1278abb02f"
        set status enable
    next
end
```

**3.** Get a client to access https://www.eicar.com/ and download the anti-malware test file. The FortiGate exempts the AV scan verdict and bypasses the file. The client can download the file and no replacement message is displayed.

### Downloading quarantined files in archive format

The FortiGate can download quarantined files in an archive format (.TGZ) instead of the original raw file. This allows for a more detailed analysis of the quarantined files and reduces the risk of malware infection.

The FortiGate must have a disk logging capacity or be connected to FortiAnalyzer for logging.

**To download a quarantined archive file:**

**1.** Ensure that quarantining files is enabled in the AV profile: **a.** Go to *Security Profiles > AntiVirus* and edit the AV profile. **b.** In the *APT Protection Options* section, verify that *Quarantine* is enabled. At least one protocol must be enabled in the AV profile for inspection, and *AntiVirus scan* must be enabled for the *Quarantine* option to work. **2.** Go to *Log & Report > Security Events* and select the *AntiVirus* card.

<!-- page 2612 -->

**3.** Select a log entry and click *Details*. The *Log Details* pane opens. **4.** Select the *Archived Data* tab and click the download icon (in the *AntiVirus* title bar).
