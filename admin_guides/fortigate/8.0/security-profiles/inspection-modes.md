---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Security Profiles"
title: "Inspection modes"
pages: [2495, 2513]
---

# Inspection modes

<!-- page 2495 -->

FortiOS supports flow-based and proxy-based inspection in firewall policies. You can select the inspection mode when configuring a policy.

Flow-based inspection takes a snapshot of content packets and uses pattern matching to identify security threats in the content.

Proxy-based inspection reconstructs content that passes through the FortiGate and inspects the content for security threats.

Certain security profiles allows users to display flow-based or proxy-based feature sets.

The following topics provide information about inspection modes for various security profile features:

- Flow mode inspection (default mode) on page 2495

- Proxy mode inspection on page 2495

- Inspection mode feature comparison on page 2496

See also Enhanced UTM protection with WebSocket traffic inspection on page 2500 and Proxy-based inspection for email protocols supported on models with 2 GB RAM on page 2507.

## Flow mode inspection (default mode)

When a firewall policy's inspection mode is set to flow, traffic flowing through the policy will not be buffered by the FortiGate. Unlike proxy mode, the content payload passing through the policy will be inspected on a packet by packet basis with the very last packet held by the FortiGate until the scan returns a verdict. If a violation is detected in the traffic, a reset packet is issued to the receiver, which terminates the connection and prevents the payload from being sent successfully.

Flow-based inspection identifies and blocks security threats in real time as they are identified. All applicable flow-based security modules are applied simultaneously in one single pass, using Direct Filter Approach (DFA) pattern matching to identify possible attacks or threats. Pattern matching is offloaded and accelerated by CP8 or CP9 processors.

Flow-based inspection typically requires lower processing resources than proxy-based inspection and does not change packets, unless a threat is found and packets are blocked. Flow-based inspection is selected by default on new firewall policies. It is the recommended inspection mode, unless proxy-specific features are required. For more information, see Inspection mode feature comparison on page 2496.

## Proxy mode inspection

When a firewall policy’s inspection mode is set to proxy, traffic flowing through the policy will be buffered by the FortiGate for inspection. This means that the packets for a file, email message, or web page will be held by the FortiGate until the entire payload is inspected for violations (virus, spam, or malicious web links). After FortiOS finishes the inspection, the payload is either released to the destination (if the traffic is clean) or dropped and replaced with a replacement message (if the traffic contains violations).

<!-- page 2496 -->

To optimize inspection, the policy can be configured to block or ignore files or messages that exceed a certain size. To prevent the receiving end user from timing out, you can apply client comforting. This allows small portions of the payload to be sent while it is undergoing inspection.

In proxy-based antivirus scanning, certain techniques are used to streamline scanning with either in-process or stream-based scanning. For more information, see Proxy mode stream-based scanning on page 2556.

Proxy mode provides some security profile capabilities that are not available to flow-based scanning:

- Video Filter

- Inline CASB

- Web Application Firewall (WAF)

- Content Disarm and Reconstruction (CDR)

- Web quota

- Sandbox Inline Scanning

For a complete list, see Inspection mode feature comparison on page 2496.

Some features are exclusively proxy-based:

- SSL Offloading

- Explicit Web Proxy

- ZTNA

Verify the capabilities that you need when deciding to use proxy-based or flow-based policy. Applying the same type of scan mode in all your policies also helps optimize your performance.

FortiOS supports the Zstandard (ZSTD) compression algorithm for web content. FortiOS can use proxy-based policies to decode ZSTD-encoded web content, scan it, and forward the web content to a browser. Then the web content can be passed to the user or blocked from the user based on UTM profile settings, ensuring a seamless and secure browsing experience.

Most proxy features are not supported on FortiGate models with 2 GB RAM or less. See Proxy-related features not supported on FortiGate 2 GB RAM models on page 133 and Proxy-based inspection for email protocols supported on models with 2 GB RAM on page 2507.

## Inspection mode feature comparison

The following table shows which UTM profile can be configured on a flow mode or proxy mode inspection policy.

Some UTM profiles are hidden in the GUI and can only be configured using the CLI. To configure profiles in a firewall policy in CLI, enable the `utm-status` setting.

Some profiles might have feature differences between flow-based and proxy-based Inspection. From the GUI and CLI, you can set the *Feature set* option to be *Flow-based* or *Proxy-based* to display only the settings for that mode.

Some profiles and features are not supported on FortiGate models with 2 GB RAM or less. See Proxy-related features not supported on FortiGate 2 GB RAM models on page 133 for the list of models. See also Proxy-based inspection for email protocols supported on models with 2 GB RAM on page 2507.

<!-- page 2497 -->

| **Flow Mode Inspection** **Policy** | **Proxy Mode Inspection Policy** | **Feature** **set** **option** |
|---|---|---|

| **UTM Profile** | **GUI** | **CLI** | **GUI** | **CLI** |
|---|---|---|---|---|

| AntiVirus** | Yes | Yes | Yes | Yes | GUI/CLI |
|---|---|---|---|---|---|
| Web Filter** | Yes | Yes | Yes | Yes | GUI/CLI |
| Video Filter* | No | No | Yes | Yes | N/A |
| DNS Filter*** | Yes | Yes | Yes | Yes | N/A |
| Application Control | Yes | Yes | Yes | Yes | N/A |
| Inline CASB* | No | No | Yes | Yes | N/A |
| Intrusion Prevention System | Yes | Yes | Yes | Yes | N/A |
| File Filter** | Yes | Yes | Yes | Yes | GUI/CLI |
| Email Filter** | Yes | Yes | Yes | Yes | GUI/CLI |
| VoIP | Yes | Yes | Yes | Yes | N/A |
| ICAP* | No | No | Yes | Yes | N/A |
| Web Application Firewall* | No | No | Yes | Yes | N/A |
| Data Loss Prevention** | No | Yes | Yes | Yes | CLI |
| Virtual Patching | Yes | Yes | Yes | Yes | N/A |
| SSL/SSH Inspection | Yes | Yes | Yes | Yes | N/A |
| SSH Filter* | No | No | No | Yes | N/A |
| WebSocket traffic inspection | No | No | No | Yes | N/A |

* Proxy-only UTM profiles are not supported on FortiGate models with 2 GB RAM or less.

** Feature set option is not available on FortiGate models with 2 GB RAM or less. Profile only supports flow mode.

*** The transparent conditional DNS forwarder feature only works with a proxy-based firewall policy. The feature uses DNS filters with `transparent-dns-database` enabled and is not available on FortiGate models with 2 GB RAM or less.

The following sections outline differences between flow-based and proxy-based inspection for a security profile.

<!-- page 2498 -->

### Feature comparison between Antivirus inspection modes

The following table indicates which Antivirus features are supported by their designated scan modes.

| **Part1** | **Replacement** **Message** | **Content** **Disarm** | **Mobile** **Malware** | **Virus** **Outbreak** | **Sandbox** **Post-** **Transfer** **Scanning** | **Sandbox** **Inline** **Scanning** | **NAC** **Quarantine** |
|---|---|---|---|---|---|---|---|
| Proxy (2) | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Flow | Yes (1) | No | Yes | Yes | Yes | Yes | Yes |

**1.** IPS Engine caches the URL and a replacement message is presented after the second attempt. **2.** Not available on FortiGate models with 2 GB RAM or less, except when the firewall policy inspects email protocols SMTP(s), POP3(s), IMAP(s), and NNTP.

| **Part 2** | **Archive** **Blocking** | **Emulator** | **Client** **Comforting** | **Infection** **Quarantine** | **Heuristics** | **Treat** **EXE as** **Virus** |
|---|---|---|---|---|---|---|
| Proxy (3) | Yes | Yes | Yes | Yes (1) | Yes | Yes (2) |
| Flow | Yes | Yes | No | Yes (1) | Yes | Yes (2) |

**1.** Only available on FortiGate models with HDD or when FortiAnalyzer or FortiGate Cloud is connected and enabled. **2.** Only applies to inspection on IMAP, POP3, SMTP, and MAPI protocols. **3.** Not available on FortiGate models with 2 GB RAM or less, except when the firewall policy inspects email protocols SMTP(s), POP3(s), IMAP(s), and NNTP.

| **Part 3** | **External Blocklist** | **EMS External** **Feed** | **AI/ML Based** **Detection** | **FortiNDR Inline** **Detection** |
|---|---|---|---|---|
| Proxy (1) | Yes | Yes | Yes | Yes |
| Flow | Yes | Yes | Yes | No |

**1.** Not available on FortiGate models with 2 GB RAM or less, except when the firewall policy inspects email protocols SMTP(s), POP3(s), IMAP(s), and NNTP.

<!-- page 2499 -->

### Feature comparison between Web Filter inspection modes

The following table indicates which Web Filter features are supported by their designated inspection modes.

|  | **FortiGuard** **Category-** **Based** **Filter** | **Category** **Usage** **Quota** | **Override** **Blocked** **Categories** | **Search** **Engines** | **Static** **URL** **Filter** | **Rating** **Option** | **Proxy** **Option** | **Web** **Profile** **Override** |
|---|---|---|---|---|---|---|---|---|
| Proxy (4) | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Flow | Yes (1) | No | Yes (2) | Yes | Yes (5) | Yes | Limited (3) | No |

**1.** Local Category and Remote Category filters do not support the warning and authenticate actions. **2.** Local Category and Remote Category filters cannot be overridden. **3.** Only HTTP POST Action and Remove Cookies are supported. **4.** Not available on FortiGate models with 2 GB RAM or less. **5.** File filter is not supported. See Configuring web filter to exempt URLs from other security profiles on page 2687.

### Feature comparison between Email Filter inspection modes

The following tables indicate which Email Filters are supported by the specified inspection modes for local filtering and FortiGuard-assisted filtering.

| **Local Filtering** | **Banned** **Word** **Check** | **Block/Allow** **List** | **HELO/** **EHLO** **DNS** **Check** | **Return** **Address** **DNS** **Check** | **DNSBL/** **ORBL** **Check** | **MIME** **Header** **Check** |
|---|---|---|---|---|---|---|
| Proxy | Yes | Yes | Yes | Yes | Yes | Yes |
| Flow | Yes | Yes | No | No | No | Yes |

| **FortiGuard-** **Assisted Filtering** | **Phishing** **URL Check** | **Anti-Spam IP** **Check** | **Submit Spam** **to FortiGuard** | **Spam Email** **Checksum** **Check** | **Spam** **URL Check** |
|---|---|---|---|---|---|
| Proxy | Yes | Yes | Yes | Yes | Yes |
| Flow | No | No | No | No | No |

<!-- page 2500 -->

### Feature comparison between DLP inspection modes

The following table indicates which DLP filters are supported by their designated inspection modes.

|  | **Credit** **Card** **Filter** | **SSN** **Filter** | **Regex** **Filter** | **File-** **Type** **Filter** | **File-** **Pattern** **Filter** | **Fingerprint** **Filter** | **Watermark** **Filter** | **Encrypted** **Filter** | **File-** **Size** **Filter** |
|---|---|---|---|---|---|---|---|---|---|
| Proxy (2) | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Flow | Yes | Yes | Yes | Yes | Yes | No | No | Yes | Yes (1) |

**1.** File-size filtering only works if file size is present in the protocol exchange. **2.** Not available on FortiGate models with 2 GB RAM or less, except when the firewall policy inspects email protocols SMTP(s), POP3(s), IMAP(s), and NNTP.

Inspection of SMBv3 multichannel is not supported. To inspect SMBv3 traffic, it is advisable to disable multichannel support first. See the vendor specific documentation for more information on disabling multichannel support.

## Enhanced UTM protection with WebSocket traffic inspection

WebSocket traffic inspection support allows UTM modules, including DLP, antivirus, IPS, and File filter, to detect and block sensitive data, malware, and restricted files sent over WebSocket. With the growing adoption of WebSocket-based applications, this provides essential security coverage that was previously unavailable.

This allows UTM to scan message transmissions inside chatbots that use WebSocket, such as Microsoft Copilot. Files that are transferred over WebSocket in other usage scenarios can also now be scanned.

WebSocket protocol options are added in `profile-protocol-options`, allowing users to specify WebSocket protocol settings, such as oversize control, uncompressed-nest-limit, bzip2 scan, and others.

This feature is only supported in proxy mode.

### Example configuration

In this example, WebSocket profile protocol is enabled, and DLP, antivirus, and file filter profiles are configured and used in a proxy mode firewall policy.

For comparisons of the results with and without WebSocket traffic inspection, see:

- DLP scan over Microsoft Copilot chatbot on page 2503

- Antivirus blocks viruses sent over WebSocket on page 2505

<!-- page 2501 -->

- File filter blocks matching file type sent over WebSocket on page 2506

**To enable WebSocket profile protocol and configure profiles:**

**1.** Enable the WebSocket profile protocol option:

```
config firewall profile-protocol-options
    edit "protocol"
        config websocket
            set status enable
        end
    next
end
```

**2.** Configure the DLP dictionary and sensors:

```
config dlp dictionary
    edit "ssn"
        config entries
            edit 1
                set type "g-ssn-us"
                set repeat enable
            next
        end
    next
end
config dlp sensor
    edit "genai"
        config entries
            edit 1
                set dictionary "fortinet"
            next
            edit 2
                set dictionary "ssn"
            next
            edit 3
                set dictionary "credit"
            next
        end
    next
end
```

**3.** Configure a DLP profile:

```
config dlp profile
    edit "genai"
        set feature-set proxy
        config rule
            edit 1
                set proto smtp pop3 imap http-get http-post ftp nntp mapi ssh cifs websocket
                set filter-by sensor
                set sensor "genai"
                set action block
            next
        end
    next
end
```

<!-- page 2502 -->
**4.** Configure an antivirus profile:

```
config antivirus profile
    edit "av"
        set feature-set proxy
        config websocket
            set av-scan block
        end
    next
end
```

**5.** Configure a file filter profile:

```
config file-filter profile
    edit "filefilter"
        set feature-set proxy
        config rules
            edit "1"
                set protocol http ftp smtp imap pop3 mapi cifs ssh websocket
                set action block
                set file-type "msoffice" "pdf"
            next
        end
    next
end
```

**6.** Configure a policy that uses the profiles:

```
config firewall policy
    edit 1
        set name "test"
        set srcintf "port1"
        set dstintf "port3"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set srcaddr6 "all"
        set dstaddr6 "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set inspection-mode proxy
        set profile-protocol-options "protocol"
        set ssl-ssh-profile "ssl"
        set av-profile "av"
        set dlp-profile "genai"
        set file-filter-profile "filefilter"
        set nat enable
    next
end
```

<!-- page 2503 -->
### DLP scan over Microsoft Copilot chatbot

In previous versions, user configured keywords and sensitive data entered in the Microsoft Copilot chatbot were not blocked or logged by DLP.

In this version, DLP scan works on Copilot and blocks and logs traffic based on the user configuration. When keywords or sensitive data are matched, the Copilot user does not receive a response because the message is not sent successfully.

**Keyword not blocked**

<!-- page 2504 -->

**Keyword blocked**

**Sensitive data not blocked**

<!-- page 2505 -->

**Sensitive data blocked**

**DLP UTM log:**

```
2: date=2026-02-11 time=15:18:31 eventtime=1770851910062236983 tz="-0800" logid="0954024576"
type="utm" subtype="dlp" eventtype="dlp" level="warning" vd="vdom1" ruleid=1 dlpextra="Sensor
'genai' matching any: ('fortinet'=1) >= 1; match." filtertype="sensor" filtercat="file"
severity="medium" policyid=1 poluuid="53f43e62-fae3-51f0-a25e-3d6e8df10c42" policytype="policy"
sessionid=4776 epoch=730271499 eventid=0 srcip=10.1.100.195 srcport=51283 srccountry="Reserved"
srcintf="port1" srcintfrole="undefined" srcuuid="34bf29b2-fae3-51f0-b9a0-dc1e6936a985"
dstip=104.18.22.222 dstport=443 dstcountry="United States" dstintf="port3" dstintfrole="undefined"
dstuuid="34bf29b2-fae3-51f0-b9a0-dc1e6936a985" proto=6 service="WEBSOCKET" subservice="WEBSOCKET"
filetype="genscript" direction="outgoing" action="block" profile="genai"
1: date=2026-02-11 time=15:19:26 eventtime=1770851966412491870 tz="-0800" logid="0954024576"
type="utm" subtype="dlp" eventtype="dlp" level="warning" vd="vdom1" ruleid=1 dlpextra="Sensor
'genai' matching any: ('fortinet'=0) >= 1; ('ssn'=1) >= 1; match." filtertype="sensor"
filtercat="file" severity="medium" policyid=1 poluuid="53f43e62-fae3-51f0-a25e-3d6e8df10c42"
policytype="policy" sessionid=4787 epoch=730271642 eventid=0 srcip=10.1.100.195 srcport=51298
srccountry="Reserved" srcintf="port1" srcintfrole="undefined" srcuuid="34bf29b2-fae3-51f0-b9a0-
dc1e6936a985" dstip=104.18.22.222 dstport=443 dstcountry="United States" dstintf="port3"
dstintfrole="undefined" dstuuid="34bf29b2-fae3-51f0-b9a0-dc1e6936a985" proto=6 service="WEBSOCKET"
subservice="WEBSOCKET" filetype="unknown" direction="outgoing" action="block" profile="genai"
```

### Antivirus blocks viruses sent over WebSocket

In previous versions, virus content cannot be blocked when sent over WebSocket.

In this version, virus content can be blocked when sent over WebSocket.

<!-- page 2506 -->

**Virus content not blocked**

**Virus content blocked**

**AV UTM log:**

```
1: date=2026-02-11 time=15:32:10 eventtime=1770852730506964187 tz="-0800" logid="0211008192"
type="utm" subtype="virus" eventtype="infected" level="warning" vd="vdom1" policyid=1
poluuid="53f43e62-fae3-51f0-a25e-3d6e8df10c42" policytype="policy" msg="File is infected."
action="blocked" service="WEBSOCKET" subservice="WEBSOCKET" sessionid=5208 srcip=10.1.100.195
dstip=66.241.124.119 srcport=51497 dstport=443 srccountry="Reserved" dstcountry="United States"
srcintf="port1" srcintfrole="undefined" dstintf="port3" dstintfrole="undefined" srcuuid="34bf29b2-
fae3-51f0-b9a0-dc1e6936a985" dstuuid="34bf29b2-fae3-51f0-b9a0-dc1e6936a985" proto=6
direction="outgoing" quarskip="Quarantine-disabled" virus="EICAR_TEST_FILE" viruscat="Virus"
dtype="av-engine" itype="infected" ref="https://fortiguard.com/encyclopedia/virus/2172"
virusid=2172 profile="av"
analyticscksum="275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f"
analyticssubmit="false" crscore=50 craction=2 crlevel="critical"
```

### File filter blocks matching file type sent over WebSocket

In previous versions, matching files cannot be blocked when sent over WebSocket.

In this version, matching files can be blocked when sent over WebSocket.

<!-- page 2507 -->

**Matching files not blocked**

**Matching files blocked**

**File filter UTM log:**

```
1: date=2026-02-11 time=15:48:38 eventtime=1770853718415697143 tz="-0800" logid="1900064000"
type="utm" subtype="file-filter" eventtype="file-filter" level="warning" vd="vdom1" policyid=1
poluuid="53f43e62-fae3-51f0-a25e-3d6e8df10c42" policytype="policy" sessionid=5548
srcip=10.1.100.194 srcport=53666 srccountry="Reserved" srcintf="port1" srcintfrole="undefined"
srcuuid="34bf29b2-fae3-51f0-b9a0-dc1e6936a985" dstip=172.16.200.180 dstport=443
dstcountry="Reserved" dstintf="port3" dstintfrole="undefined" dstuuid="34bf29b2-fae3-51f0-b9a0-
dc1e6936a985" proto=6 service="WEBSOCKET" subservice="WEBSOCKET" profile="filefilter"
direction="outgoing" action="blocked" rulename="1" filesize=19456 filetype="msoffice" msg="File
was blocked by file filter."
```

## Proxy-based inspection for email protocols supported on models with 2 GB RAM

Previously in FortiOS 7.4.4, proxy-related features were disabled on FortiGate models with 2 GB RAM or less. See Proxy-related features no longer supported on FortiGate 2 GB RAM models for more information.

FortiOS 7.6.5 and later supports proxy-based inspection for email protocols on FortiGate models with 2 GB RAM for the following services:

- SMTP(s)

- POP3(s)

- IMAP(s)

- NNTP

Firewall policies support proxy-based inspection mode when you select one or more of the supported services in a firewall policy.

When configuring a firewall policy in the GUI, a warning is displayed when the selected services, protocol options, and SSL inspection profile contain non-mail protocols. Therefore, at least one of the services, protocol options, and SSL inspection profile must contain strictly mail protocols.

Even if you select a non-mail protocol as a service and FortiOS allows the configuration, traffic hitting the policy for the non-mail protocol is dropped. Therefore, it is recommended to define only the mail protocols that you want to inspect in the proxy-based inspection policy under the services field.

Furthermore, the following proxy-based UTM profiles are not supported in either proxy-based or flow-based policies:

<!-- page 2508 -->

- casb-profile

- waf-profile

- videofilter-profile

- icap-profile

- ssh-filter-profile

The following profiles are not supported in proxy-based policies, but are supported in flow-based policies:

- dnsfilter-profile

- webfilter-profile

- voip-profile

Other UTM profiles, such as AV, IPS, application control, file filter, DLP, and so on have no restrictions.

Finally, if `inspect-all` is enabled in an SSL inspection profile, then the profile cannot be used in a proxy-based firewall policy.

These changes impact the FortiGate/FortiWiFi 40F, 60E, 60F, 80E, and 90E series of devices and their variants and FortiGate-Rugged 60F (2 GB versions only).

The following screen shot shows a firewall policy correctly configured with email/NNTP services, proxy-based inspection mode, and a proxy UTM profile:

- *Service* is set to *SMTP_POP3_IMAP_NNTP*.

- *Inspection mode* is set to *Proxy-based*.

- *Protocol Options* is set to the *default* profile.

- Under *Security Profiles*, *AntiVirus* is enabled, and the *av* profile is selected.

- *SSL Inspection* is set to the *deep-inspection* profile.

Conclusion: Because the *Service* defined contains only mail protocols, this configuration is accepted.

<!-- page 2509 -->

The following GUI example shows the warning message that displays with an unsupported firewall policy configuration:

- *Service* is set to *ALL*. The *ALL* setting includes ports, such as 80 and 443, that are used for protocols other than the supported email protocols of SMTP, POP3, IMAP, and NNTP.

- *Inspection mode* is set to *Proxy-based*.

- *Protocol Options* is set to the *default-clone* profile, which inspects HTTP.

- Under *Security Profiles*, *AntiVirus* is enabled, and the *av* profile is selected.

- *SSL Inspection* is set to the *deep-inspection-clone* profile, which inspects HTTP.

Conclusion: Between the *Service* selected, the *Protocol Options*, and *SSL Inspection* profile, all three include inspection on non-mail protocols.

### Example

In this example, a firewall policy is configured to scan email traffic sent from an email client through FortiGate to an email server. The firewall policy is configured with a proxy-based inspection mode and mail services and profiles. The FortiGate 61F has less than 2 GB RAM.

**To configure a firewall policy:**

**1.** Configure the service to include mail protocols in the TCP port range:

```
config firewall service custom
    edit "SMTP_POP3_IMAP_NNTP"
        set uuid 8fa0520e-afcd-51f0-ecf3-f5bc0e446b3b
        set category "General"
        set tcp-portrange 25 110 143 119 465 995 993
    next
end
```

<!-- page 2510 -->
**2.** Configure the protocol profile:

```
config firewall profile-protocol-options
    edit "default-clone"
        set comment "All default services."
        config http
            set ports 80 8080
            unset options
            unset post-lang
        end
        config ftp
            set ports 21
            set options splice
        end
        config imap
            set ports 143
            set options fragmail
        end
        config pop3
            set ports 110
            set options fragmail
        end
        config smtp
            set ports 25
            set options fragmail splice
        end
        config nntp
            set ports 119
            set options splice
        end
        config dns
            set ports 53
        end
        config cifs
            set ports 445
            unset options
        end
    next
end
```

**3.** Configure an SSL inspection profile: This example uses the default `deep-inspection-clone` profile.

```
config firewall ssl-ssh-profile
    edit "deep-inspection-clone"
        set comment "Read-only deep inspection profile."
        config https
            set ports 443
            set status deep-inspection
        end
        config ftps
            set ports 990
            set status deep-inspection
        end
        config imaps
            set ports 993
            set status deep-inspection
        end
        config pop3s
            set ports 995
            set status deep-inspection
        end
        config smtps
            set ports 465
            set status deep-inspection
        end
        config dot
            set status disable
        end
        set ssl-exemption-log enable
        set ssl-server-cert-log enable
        set ssl-handshake-log enable
    next
end
```

<!-- page 2511 -->
**4.** Configure an antivirus profile with proxy-only feature and content-disarm:

```
config antivirus profile
    edit "av"
        set feature-set proxy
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
        config content-disarm
            set analytics-suspicious disable
        end
    next
end
```

<!-- page 2512 -->
**5.** Configure the firewall policy:

```
config firewall policy
    edit 1
        set name "1"
        set uuid a85736ea-79dd-51ef-103d-0791ae4d6152
        set srcintf "internal"
        set dstintf "wan1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "SMTP_POP3_IMAP_NNTP"
        set utm-status enable
        set inspection-mode proxy
        set profile-protocol-options "default-clone"
        set ssl-ssh-profile "deep-inspection-clone"
        set av-profile "av"
        set logtraffic all
        set nat enable
    next
end
```

When email traffic of SMTP(s), POP3(s), or IMAP(s) contains a virus and is sent through the firewall policy, the antivirus profile blocks the traffic. Following are examples of the generated utm-av logs for SMTP(s), POP3(s), and IMAP(s):

- SMTP(s):

```
3: date=2025-10-23 time=12:21:34 eventtime=1761178894206730660 tz="+1200" logid="0211008194"
type="utm" subtype="virus" eventtype="infected" level="warning" vd="vdom1" policyid=1
poluuid="a85736ea-79dd-51ef-103d-0791ae4d6152" policytype="policy" msg="MIME data detected to
have a virus and blocked by Antivirus." action="blocked" service="SMTPS" sessionid=849
srcip=10.1.100.11 dstip=172.16.200.44 srcport=52746 dstport=465 srccountry="Reserved"
dstcountry="Reserved" srcintf="internal" srcintfrole="lan" dstintf="wan1" dstintfrole="wan"
srcuuid="427663be-79dd-51ef-b8ee-20c97371a015" dstuuid="427663be-79dd-51ef-b8ee-20c97371a015"
proto=6 direction="outgoing" filename="eicar.com" quarskip="Quarantine-disabled" virus="EICAR_
TEST_FILE" viruscat="Virus" dtype="av-engine" itype="infected"
ref="https://fortiguard.com/encyclopedia/virus/2172" virusid=2172 profile="av"
from="pc1smtp@kunal.com" to="pc4@kunal.com" sender="pc4user2@qa.fortinet.com"
recipient="pc4user1@qa.fortinet.com" messageid="<46095C0D.5000203@kunal.com>"
subject="attachment with eicar.com" attachment="yes"
analyticscksum="275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f"
analyticssubmit="false" crscore=50 craction=2 crlevel="critical"
```

- POP3(s):

```
2: date=2025-10-23 time=12:21:48 eventtime=1761178908394447280 tz="+1200" logid="0211008194"
type="utm" subtype="virus" eventtype="infected" level="warning" vd="vdom1" policyid=1
poluuid="a85736ea-79dd-51ef-103d-0791ae4d6152" policytype="policy" msg="MIME data detected to
have a virus and blocked by Antivirus." action="attachment-removed" service="POP3S"
sessionid=850 srcip=10.1.100.11 dstip=172.16.200.44 srcport=40020 dstport=995
srccountry="Reserved" dstcountry="Reserved" srcintf="internal" srcintfrole="lan"
dstintf="wan1" dstintfrole="wan" srcuuid="427663be-79dd-51ef-b8ee-20c97371a015"
dstuuid="427663be-79dd-51ef-b8ee-20c97371a015" proto=6 direction="incoming"
filename="eicar.com" quarskip="Quarantine-disabled" virus="EICAR_TEST_FILE" viruscat="Virus"
dtype="av-engine" itype="infected" ref="https://fortiguard.com/encyclopedia/virus/2172"
virusid=2172 profile="av" from="test1@qa.fortinet.com" to="test1@qa.fortinet.com"
recipient="pc4user2" messageid="<1426193044.8910.11.camel@nan-desktop>" subject="eicar file"
attachment="yes"
analyticscksum="275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f"
analyticssubmit="false" crscore=50 craction=2 crlevel="critical"
```

<!-- page 2513 -->
- IMAP(s):

```
1: date=2025-10-23 time=12:22:04 eventtime=1761178923814916760 tz="+1200" logid="0211008194"
type="utm" subtype="virus" eventtype="infected" level="warning" vd="vdom1" policyid=1
poluuid="a85736ea-79dd-51ef-103d-0791ae4d6152" policytype="policy" msg="MIME data detected to
have a virus and blocked by Antivirus." action="attachment-removed" service="IMAPS"
sessionid=854 srcip=10.1.100.11 dstip=172.16.200.44 srcport=45458 dstport=993
srccountry="Reserved" dstcountry="Reserved" srcintf="internal" srcintfrole="lan"
dstintf="wan1" dstintfrole="wan" srcuuid="427663be-79dd-51ef-b8ee-20c97371a015"
dstuuid="427663be-79dd-51ef-b8ee-20c97371a015" proto=6 direction="incoming"
filename="eicar.com" quarskip="Quarantine-disabled" virus="EICAR_TEST_FILE" viruscat="Virus"
dtype="av-engine" itype="infected" ref="https://fortiguard.com/encyclopedia/virus/2172"
virusid=2172 profile="av" from="test1@qa.fortinet.com" to="test1@qa.fortinet.com"
recipient="pc4user2" messageid="<1426193044.8910.11.camel@nan-desktop>" subject="eicar file"
attachment="yes"
analyticscksum="275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f"
analyticssubmit="false" crscore=50 craction=2 crlevel="critical"
```
