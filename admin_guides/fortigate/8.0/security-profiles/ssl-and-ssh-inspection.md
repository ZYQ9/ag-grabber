---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Security Profiles"
title: "SSL & SSH Inspection"
pages: [3064, 3108]
---

# SSL & SSH Inspection

<!-- page 3064 -->

Secure Sockets Layer (SSL) content scanning and inspection allows you to apply antivirus scanning, web filtering, and email filtering to encrypted traffic. You can apply SSL inspection profiles to firewall policies.

FortiOS includes four preloaded SSL/SSH inspection profiles, three of which are read-only and can be cloned:

- *certificate-inspection*

- *deep-inspection*

- *no-inspection*

The *custom-deep-inspection* profile can be edited, or you can create your own SSL/SSH inspection profiles.

Deep inspection (also known as SSL/SSH inspection) is typically applied to outbound policies where destinations are unknown. Depending on your policy requirements, you can configure the following:

- Which CA certificate will be used to decrypt the SSL encrypted traffic

- Which SSL protocols will be inspected

- Which ports will be associated with which SSL protocols for inspection

- Whether or not to allow invalid SSL certificates

- Whether or not SSH traffic will be inspected

- Which addresses or web category allowlists can bypass SSL inspection

The following topics provide information about SSL & SSH Inspection:

- Configuring an SSL/SSH inspection profile on page 3065

- Certificate inspection on page 3068

- Deep inspection on page 3071

- Protecting an SSL server on page 3074

- Handling SSL offloaded traffic from an external decryption device on page 3075

- SSH traffic file scanning on page 3077

- Redirect to WAD after handshake completion on page 3080

- HTTP/2 support in proxy mode SSL inspection on page 3080

- Define multiple certificates in an SSL profile in replace mode on page 3082

- Disabling the FortiGuard IP address rating on page 3084

- Block or allow ECH TLS connections on page 3085

<!-- page 3065 -->

- Configuring certificate probe failure option on page 3094

- Post-Quantum Cryptography support in SSL deep inspection on page 3095

- PQC-Classical TLS key exchange translation support in proxy mode SSL deep inspection on page 3102

## Configuring an SSL/SSH inspection profile

The *custom-deep-inspection* profile can be edited or new SSL/SSH inspection profiles can be configured to be used in firewall policies.

**To configure an SSL/SSH inspection profile in the GUI:**

**1.** Go to *Security Profiles > SSL/SSH Inspection* and click *Create New*. **2.** Configure the following settings:

| *Name* | Enter a unique name for the profile. |
|---|---|
| *Comments* | Enter a comment (optional). |

> *SSL Inspection Options*

| *Enable SSL* *Inspection of* | Enable SSL inspection of: • *Multiple Clients Connecting to Multiple Servers*: Use this option for generic policies where the destination is unknown. This is normally used when inspecting outbound internet traffic. Other *SSL* *Inspection Options* become available to configure if this option is selected. • *Protecting SSL Server*: Use this option when setting up a profile customized for a specific SSL server with a specific certificate. Define the certificate using the *Server certificate* field. See Protecting an SSL server on page 3074 for more information. |
|---|---|
| *Inspection method* | Define the inspection method: • *SSL Certificate Inspection*: Only inspects the certificate, by way of the headers up to the SSL/TLS layer, and not the contents of the traffic. Allows Encrypted Client Hello (ECH) to be allowed or blocked. • *Full SSL Inspection*: Inspects the SSL/TLS encrypted traffic payload. See Deep inspection on page 3071. |
| *CA certificate* | Use the dropdown menu to select one of the installed certificates for the inspection of the packets. Click *Download* to save the certificate. |
| *Blocked* *certificates* | Block or allow potentially malicious certificates. Select *View Blocked* *Certificates* for a detailed list of blocked certificates, including the listing reason and date. |
| *Untrusted SSL* *certificates* | Configure the action to take when a server certificate is not issued by a trusted CA. • *Allow*: Allow the untrusted server certificate. This is the default value. |
|  | • *Block*: Block the session. • *Ignore*: This option is for *Full SSL inspection* only. It re-signs the server certificate as trusted. When configured in the GUI for certificate inspection it has no effect and the setting is not saved. Click *View Trusted CAs List* to see a list of the factory bundled and user imported CAs that are trusted by the FortiGate. |
| *Server certificate* *SNI check* | Check the SNI in the hello message with the CN or SAN field in the returned server certificate: • *Enable*: If it is mismatched, use the CN in the server certificate for URL filtering. • *Strict*: If it is mismatched, close the connection. • *Disable*: Server certificate SNI check is disabled. |
| *Enforce SSL cipher* *compliance* | Enable/disable SSL cipher compliance. This option is for *Full SSL* *inspection* only. |
| *Enforce SSL* *negotiation* *compliance* | Enable/disable SSL negotiation compliance. This option is for *Full SSL* *inspection* only. |
| *RPC over HTTPS* | Enable/disable inspection of Remote Procedure Calls (RPC) over HTTPS traffic. This option is for *Full SSL inspection* only. |
| *MAPI over HTTPS* | Enable/disable inspection of Messaging Application Programming Interface (MAPI) over HTTPS traffic. |

> *Protocol Port Mapping*

| *Inspect all ports* | Inspect all ports with the IPS engine by enabling *Inspect all ports*. Choose whether to disable *DNS over TLS*. |
|---|---|
| *HTTPS, SMTPS,* *POP3S, IMAPS,* *FTPS* | If *Inspect all ports* is disabled, specify the port through which traffic will be inspected in the field next to the listed protocols. See Inspecting all ports on page 3068 for details. |
| *DNS over TLS* | Enable/disable inspection of DNS over TLS. |
| *Encrypted Client* *Hello* | Allow or block TLS connections that use Encrypted Client Hello (ECH). |
| *HTTP/3* | When *Inspection method* is set to *SSL Certificate Inspection* or *HTTPS* is disabled, *HTTP/3* is set to *Bypass* and cannot be changed. When *Inspection method* is set to *Full SSL Inspection*, choose whether to *Inspect*, *Bypass*, or *Block* HTTP/3. |
| *DNS over QUIC* | Available when *Inspection method* is set to *Full SSL Inspection*. Choose whether to *Inspect*, *Bypass*, or *Block* DNS over QUIC. |

| *Exempt from SSL Inspection* | These options are for *Full SSL inspection* only. Use the menus in this section to specify any reputable websites, FortiGuard Web Categories, or addresses that will be exempt from SSL inspection: • *Reputable Websites*: Enable this option to exempt any websites |
|---|---|
> identified by FortiGuard as reputable. • *Web Categories*: The categories of *Finance and Banking*, *Health and* *Wellness*, and *Personal Privacy* have been added by default. These categories are the most likely to have applications that will require a specific certificate. • *Addresses*: These can be any of the address objects that have an interface of *any*. • *Log SSL exemptions*: Enable this option to log all SSL exemptions. See Exempt web sites from deep inspection on page 3073 for more information.
> *SSH Inspection Options*

| *SSH deep scan* | Enable/disable SSH protocol packet deep scanning capabilities. *SSH* *port* will become available if *SSH deep scan* is enabled. |
|---|---|
| *SSH port* | Define what ports will search for SSH protocol packets: • *Any*: Select this option to search all traffic regardless of service or TCP/IP port for packets that conform to the SSH protocol. • *Specify*: Select this option and enter the port number to restrict the search for SSH protocol packets to the TCP/IP port number specified. This is not as comprehensive but it is easier on the performance of the firewall. |

> *Common Options*

| *Invalid SSL* *certificates* | Allow or block the passing of traffic in invalid certificates. Additional common options that provide more granularity with actions for different types of invalid SSL certificates will become available if *Invalid SSL* *certificates* is set to *Custom*: • *Expired certificates*: Action to take when the server certificate is expired. The default action is block. • *Revoked certificates*: Action to take when the server certificate is revoked. The default action is block. • *Validation timed-out certificates*: Action to take when the server certificate validation times out. For certificate inspection, the default action is allow. For deep inspection, the default action is Keep Untrusted & Allow. • *Validation failed certificates*: Action to take when the server certificate validation fails. The default action is block. For deep inspection, the above options have the following actions: • *Keep Untrusted & Allow*: Allow the server certificate and keep it untrusted. • *Block*: Block the certificate. • *Trust & Allow*: Allow the server certificate and re-sign it as trusted. |
|---|---|
| *Log SSL anomalies* | Enable this feature to record and log traffic sessions containing invalid certificates. |

<!-- page 3066 -->

<!-- page 3067 -->

<!-- page 3068 -->

> By default, SSL anomalies logging is enabled. Logs are generated in the UTM log type under the SSL subtype when invalid certificates are detected.

**3.** Click *OK*.

### Inspecting all ports

The behavior of inspecting all ports can be different between flow and proxy mode inspection when the inspection mode is configured in a firewall policy.

In proxy mode inspection, when deep inspection is enabled:

- If *Inspect all ports* is disabled, only the ports specified in the *Protocol Port Mapping* section will be scanned.

- If *Inspect all ports* is enabled, all ports will be scanned.

In flow mode inspection, when deep-inspection is enabled:

- All ports will be scanned, regardless of whether or not *Inspect all ports* is enabled or disabled.

When performing certificate inspection instead of deep inspection, flow and proxy mode inspection behave the same:

- If *Inspect all ports* is disabled, only the ports specified in the *Protocol Port Mapping* section will be scanned.

- If *Inspect all ports* is enabled, all ports will be scanned.

## Certificate inspection

FortiGate supports certificate inspection. The default configuration has a built-in *certificate-inspection* profile which you can use directly. When you use certificate inspection, the FortiGate only inspects the headers up to the SSL/TLS layer.

If you do not want to deep scan for privacy reasons but you want to control web site access, you can use *certificate-inspection*.

### Replacement messages for HTTPS connections

When using certificate inspection in a firewall policy, a user will encounter a block page served in HTTPS when accessing an HTTPS web page that triggers a replacement message.

<!-- page 3069 -->

The replacement message can display for many reasons, such as a page being blocked by a web filter category, a page displaying a warning for a web filter category, a page requiring authentication, and so on. If you examine the certificate, it shows that the replacement page is signed by the FortiGate CA.

For your clients to no longer see a warning message for an invalid certificate, install the respective CA certificate in the client's certificate store.

<!-- page 3070 -->

**To download the CA certificate:**

**1.** Go to *Security Profiles > SSL/SSH Inspection*. **2.** Edit the SSL/SSH inspection profile that is being used in the firewall policy. **3.** Beside the *CA Certificate* field, click *Download*. **4.** Share and install this certificate on the client endpoints devices.

By default, the SSL/SSH inspection profile uses the *Fortinet_CA_SSL* certificate. You can customize this certificate by changing the selection in the *CA Certificate* field to another certificate in the FortiGate's certificate store.

### Inspect non-standard HTTPS ports

The built-in *certificate-inspection* profile is read-only and only listens on port 443. If you want to make changes, you must create a new certificate inspection profile.

If you know the non-standard port that the web server uses, such as port 8443, you can add this port to the *HTTPS* field.

**To add a port to the inspection profile in the GUI:**

**1.** Go to *Security Profiles > SSL/SSH Inspection*. **2.** Create a new profile, or clone the default profile. **3.** If you do no know what port is used in the HTTPS web server, under *Protocol Port Mapping*enable *Inspect* *All Ports*. If you know the port, such as port 8443, then set *HTTPS* to *443,8443*.

<!-- page 3071 -->

**4.** Configure the remaining setting as needed. **5.** Click *OK*.

### Common options

Invalid SSL certificates can be blocked, allowed, or a different actions can be configured for the different invalid certificates types. See Configuring an SSL/SSH inspection profile on page 3065.

## Deep inspection

You can configure address and web category allowlists to bypass SSL deep inspection.

### Reasons for using deep inspection

While Hypertext Transfer Protocol Secure (HTTPS) offers protection on the Internet by applying Secure Sockets Layer (SSL) encryption to web traffic, encrypted traffic can be used to get around your network's normal defenses.

For example, you might download a file containing a virus during an e-commerce session, or you might receive a phishing email containing a seemingly harmless download that, when launched, creates an encrypted session to a command and control (C&C) server and downloads malware onto your computer. Because the sessions in these attacks are encrypted, they might get past your network's security measures.

<!-- page 3072 -->

When you use deep inspection, the FortiGate impersonates the recipient of the originating SSL session, then decrypts and inspects the content to find threats and block them. It then re-encrypts the content and sends it to the real recipient.

Deep inspection not only protects you from attacks that use HTTPS, it also protects you from other commonly-used SSL-encrypted protocols such as SMTPS, POP3S, IMAPS, and FTPS.

### Protocol port mapping

To optimize the FortiGate’s resources, the mapping and inspection of the following protocols can be enabled or disabled:

- HTTPS

- IMAPS

- SMTPS

- FTPS

- POP3S

- DNS over TLS

Each protocol has a default TCP port. The ports can be modified to inspect any port with flowing traffic. The packet headers indicate which protocol generated the packet.

Protocol port mapping only works with proxy-based inspection. Flow-based inspection inspects all ports regardless of the protocol port mapping configuration.

### Browser messages when using deep inspection

When the FortiGate re-encrypts the content, it uses a stored certificate, such as *Fortinet_CA_SSL*, *Fortinet_CA_* *Untrusted*, or your own CA certificate that you uploaded.

Because there is no *Fortinet_CA_SSL* in the browser trusted CA list, the browser displays an untrusted certificate warning when it receives a FortiGate re-signed server certificate. To stop the warning messages, trust the FortiGate-trusted CA *Fortinet_CA_SSL* and import it into your browser.

If you still get messages about untrusted certificates after importing *Fortinet_CA_SSL* into your browser, it is due to *Fortinet_CA_Untrusted*. Never import the *Fortinet_CA_Untrusted* certificate into your browser.

<!-- page 3073 -->

**To import Fortinet_CA_SSL into your browser:**

**1.** On the FortiGate, go to *Security Profiles > SSL/SSH Inspection* and edit the *deep-inspection* profile. The default *CA Certificate* is *Fortinet_CA_SSL*. **2.** Click *Download* and save the certificate to the management computer. **3.** On the client PC, use the *Certificate Import Wizard* to install the certificate into the *Trusted Root Certificate* *Authorities* store. If a security warning appears, select *Yes* to install the certificate.

You can upload and distribute CA certificates using a group policy on multiple Windows devices that are part of an Active Directory. See Distribute certificates to Windows devices by using Group Policy.

### Exempt web sites from deep inspection

If you do not want to apply deep inspection for privacy or other reasons, you can exempt the session by address, category, or allowlist.

If you know the address of the server you want to exempt, you can exempt that address. You can exempt specific address type including IP address, IP address range, IP subnet, FQDN, wildcard-FQDN, and geography.

If you want to exempt all bank web sites, an easy way is to exempt the *Finance and Banking* category, which includes all finance and bank web sites identified in FortiGuard. For information about creating and using custom local and remote categories, see Web rating override on page 3120 and External feeds on page 5299.

If you want to exempt commonly trusted web sites, you can bypass the SSL allowlist in the SSL/SSH profile by enabling *Reputable websites*. The allowlist includes common web sites trusted by FortiGuard.

<!-- page 3074 -->

### SSL version support

There are two ways to limit which SSL versions deep inspection is applied to.

- In the global attributes:

```
config system global
    set strong-crypto enable
end
```

- In the protocol configuration of a deep inspection profile:

```
config firewall ssl-ssh-profile
    edit <name>
        config {ssl | https | ftps}
            set min-allowed-ssl-version {ssl-3.0 | tls-1.0 | tls-1.1 | tls-1.2 | tls-1.3}
        end
    next
end
```

Enabling `strong-crypto` in the global attributes sets the `min-allowed-ssl-version` to `tls-1.1` by default.

When a session is attempted using an SSL version below the minimum allowed version, the session can be blocked (default) or allowed.

The setting `min-allowed-ssl-version` is not available when the inspection status in the profile is `certificate-inspection`. When performing certificate inspection, the proxy is unable to negotiate with the server on the version of SSL/TLS to use.

**To configure the action based on the SSL version used being unsupported:**

```
config firewall ssl-ssh-profile
    edit <name>
        config {ssl | https | ftps | imaps | pop3s | smtps | dot}
            set unsupported-ssl-version {allow | block}
        end
    next
end
```

HTTPS and DOT options can enable QUIC inspection using the `set quic inspect` command. See DNS over QUIC and DNS over HTTP3 for transparent and local-in DNS modes on page 2737 for more information.

## Protecting an SSL server

The *Protecting SSL Server* option of the SSL/SSH Inspection profile is typically applied to an inbound firewall policy for clients on the internet that access a server behind the FortiGate. FortiGate uses the server certificate of the protected server to simulate the real server, which enables FortiGate to decrypt and inspect traffic

<!-- page 3075 -->

destined to the real server. Therefore, a valid server certificate must be installed on the FortiGate to enable traffic inspection.

**To upload a server certificate into FortiGate and use that certificate in the SSL/SSH inspection profile:**

**1.** Go to *System > Certificates*. **2.** Select *Import > Local Certificate* and upload the certificate. **3.** Go to *Security Profiles > SSL/SSH Inspection* and edit or create a new profile. **4.** For *Enable SSL Inspection of*, select *Protecting SSL Server*. **5.** For *Server Certificate*, click the *+* and select the local certificate you imported.

**6.** Click *OK*.

When you apply the *Protecting SSL Server* profile in a policy, the FortiGate will send the server certificate to the client as your server does.

## Handling SSL offloaded traffic from an external decryption device

In scenarios where the FortiGate is sandwiched between load-balancers and SSL processing is offloaded on the external load-balancers, the FortiGate can perform scanning on the unencrypted traffic by specifying the `ssl-offloaded` option in firewall `profile-protocol-options`. This option is supported in proxy and flow mode (previous versions only supported proxy mode).

If the FortiGate receives an AUTH TLS, PBSZ, or PROT command before receiving plain text traffic from a decrypted device, by default, it will expect encrypted traffic, determine that the traffic belongs to an abnormal protocol, and bypass the traffic.

When the `ssl-offloaded` command is enabled, the AUTH TLS command is ignored, and the traffic is treated as plain text rather than encrypted data. SSL decryption and encryption are performed by the external device.

<!-- page 3076 -->

### Sample topology

In this example, the FortiGate is between two FortiADCs and in SSL offload sandwich mode. The FortiGate receives plain text from ADC1 and forwards plain text to ADC2. There is no encrypted traffic passing through the FortiGate.

The client sends HTTPS traffic to ADC1, which then decrypts the traffic and sends HTTP to the FortiGate. The FortiGate forwards HTTP to ADC2, and the ADC2 re-encrypts the traffic to HTTPS.

**To configure SSL offloading:**

```
config firewall profile-protocol-options
    edit "default-clone"
        config http
            set ports 80
            unset options
            unset post-lang
            set ssl-offloaded yes
        end
        config ftp
            set ports 21
            set options splice
            set ssl-offloaded yes
        end
        config imap
            set ports 143
            set options fragmail
            set ssl-offloaded yes
        end
        config pop3
            set ports 110
            set options fragmail
            set ssl-offloaded yes
        end
        config smtp
            set ports 25
            set options fragmail splice
            set ssl-offloaded yes
        end
    next
end
```

### Verifying the packet captures

The ADC1 incoming port capture shows that ADC1 receives HTTPS traffic:

<!-- page 3077 -->

The ADC1 outgoing port capture shows that ADC1 decrypts traffic and forwards HTTP traffic to the FortiGate:

The FortiGate's incoming and outgoing port captures show that HTTP traffic passes through the FortiGate:

The ADC2 incoming port capture shows that the ADC2 receives HTTP traffic:

The ADC2 outgoing port capture shows that ADC2 forwards HTTPS traffic to the server:

## SSH traffic file scanning

FortiGates can buffer, scan, log, or block files sent over SSH traffic (SCP and SFTP) depending on the file size, type, or contents (such as viruses or sensitive content).

<!-- page 3078 -->

This feature is supported in proxy-based inspection mode. It is currently not supported in flow-based inspection mode. This feature is not supported on FortiGate models with 2 GB RAM or less. See Proxy-related features not supported on FortiGate 2 GB RAM models on page 133 for more information.

You can configure the following SSH traffic settings in the CLI:

- Protocol options

- DLP profile

- Antivirus (profile and quarantine options)

**To configure SSH protocol options:**

```
config firewall profile-protocol-options
    edit <name>
        config ssh
           set options {oversize clientcomfort servercomfort}
           set comfort-interval <1 - 900>
           set comfort-amount <1 - 65535>
           set oversize-limit <1 - 798>
           set uncompressed-oversize-limit <0 - 798>
           set uncompressed-nest-limit <2 - 100>
           set scan-bzip2 {enable | disable}
        end
    next
end
```

**To configure SCP block and log options:**

```
config ssh-filter profile
    edit <name>
        set block scp
        set log scp
    next
end
```

**To configure the DLP profile:**

```
config dlp profile
    edit <name>
        set full-archive-proto ssh
        set summary-proto ssh
        config filter
            edit 1
                set proto ssh
            next
        end
    next
end
```

<!-- page 3079 -->
**To configure the antivirus profile options:**

```
config antivirus profile
    edit <name>
        config ssh
            set av-scan {disable | block | monitor}
            set outbreak-prevention {disable | block | monitor}
            set external-blocklist {disable | block | monitor}
            set fortindr {disable | block | monitor}
            set quarantine {enable | disable}
            set archive-block {encrypted corrupted partiallycorrupted multipart nested mailbomb
timeout unhandled}
            set archive-log {encrypted corrupted partiallycorrupted multipart nested mailbomb
timeout unhandled}
            set emulator {enable | disable}
        end
    next
end
```

**To configure the antivirus quarantine options:**

```
config antivirus quarantine
    set drop-infected ssh
    set store-infected ssh
    set drop-machine-learning ssh
    set store-machine-learning ssh
end
```

**To configure SCP block and log options:**

```
config ssh-filter profile
    edit <name>
        set block scp
        set log scp
    next
end
```

**To apply the ssh-filter to a policy:**

```
config firewall policy
    edit <id>
        set utm-status enable
        set inspection-mode proxy
        set ssh-filter-profile <ssh-filter profile>
    next
end
```

<!-- page 3080 -->
## Redirect to WAD after handshake completion

In a proxy-based policy, the TCP connection is proxied by the FortiGate. A TCP three-way handshake can be established with the client even though the server did not complete the handshake.

This option uses IPS to handle the initial TCP three-way handshake. It rebuilds the sockets and redirects the session back to proxy only when the handshake with the server is established.

**To enable proxy after a TCP handshake in an SSL/SSH profile:**

```
config firewall ssl-ssh-profile
    edit "test"
        config https
            set ports 443
            set status certificate-inspection
            set proxy-after-tcp-handshake enable
        end
   next
end
```

**To enable proxy after a TCP handshake in protocol options:**

```
config firewall profile-protocol-options
    edit "test"
        config http
            set ports 80
            set proxy-after-tcp-handshake enable
            unset options
            unset post-lang
        end
   next
end
```

## HTTP/2 support in proxy mode SSL inspection

Security profiles in proxy mode can perform SSL inspection on HTTP/2 traffic that is secured by TLS 1.2 or 1.3 using the Application-Layer Protocol Negotiation (ALPN) extension.

**To set the ALPN support:**

```
config firewall ssl-ssh-profile
    edit <profile>
        set supported-alpn {all | http1-1 | http2 | none}
    next
end
```

<!-- page 3081 -->
| `all` | The FortiGate forwards all ALPN extensions, except SPDY. This is the default value. |
|---|---|
| `http1-1` | The FortiGate only forwards ALPN extensions that use HTTP/1.1. If the ALPN extension uses HTTP/2 or SPDY, then the FortiGate strips the ALPN header from the Client Hello. |
| `http2` | The FortiGate only forwards ALPN extensions that use HTTP/2. If the ALPN extension uses HTTP/1.1 or SPDY, then the FortiGate strips the ALPN header from the Client Hello. |
| `none` | The FortiGate always strips the ALPN header from the Client Hello when forwarding. |

For example, if `supported-alpn` is set to `http2`, but the extension uses HTTP/1.1 or SPDY, the ALPN header is stripped from the Client Hello:

- Incoming packet capture:

- Outgoing packet capture:

<!-- page 3082 -->

## Define multiple certificates in an SSL profile in replace mode

Multiple certificates can be defined in an SSL inspection profile in replace mode (*Protecting SSL Server*). This allows multiple sites to be deployed on the same protected server IP address, and inspection based on matching the SNI in the certificate.

When the FortiGate receives the client and server hello messages, it will compare the server name identification (SNI) and the common name (CN) with the certificate list in the SSL profile, and use the matched certificate as a replacement. If there is no matched server certificate in the list, then the first server certificate in the list is used as a replacement.

### Example

**To configure an SSL profile in replace mode with multiple certificates:**

```
config firewall ssl-ssh-profile
    edit "multi-cert"
        set server-cert-mode replace
        set server-cert "bbb" "aaa"
    next
end
```

**To configure a policy that uses the SSL profile:**

```
config firewall policy
    edit 1
        set name "multi-cert"
        set srcintf "port6"
        set dstintf "port11"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set ssl-ssh-profile "multi-cert"
        set av-profile "default"
        set webfilter-profile "default"
        set logtraffic all
        set nat enable
    next
end
```

<!-- page 3083 -->
### Results

If the SNI matches the CN in the certificate list in the SSL profile, then the FortiGate uses the matched server certificate. In this example, when the client accesses *www.aaa.com*, the FortiGate will use the *aaa* certificate as a replacement.

If the SNI does not match the CN in the certificate list in the SSL profile, then the FortiGate uses the first server certificate in the list. In this example, when the client accesses *www.ccc.com*, because there is no certificate for *www.ccc.com*, the FortiGate will use the *bbb* certificate as a replacement.

<!-- page 3084 -->

## Disabling the FortiGuard IP address rating

The FortiGuard IP address rating for SSL exemptions and proxy addresses can be disabled using the `ssl-exemption-ip-rating` and `address-ip-rating` options.

**To disable using the FortiGuard IP address rating for SSL exemptions:**

```
config firewall ssl-ssh-profile
    edit <name>
        set ssl-exemption-ip-rating {enable | disable}
    next
end
```

**To disable using the FortiGuard IP address rating for proxy addresses:**

```
config firewall profile-protocol-options
    edit <name>
        config http
            set address-ip-rating {enable | disable}
        end
    next
end
```

The `ssl-exemption-ip-rating` and `address-ip-rating` options are enabled by default, so when both a website domain and its IP address return different categories after being rated by FortiGuard, the IP address category takes precedence when evaluating SSL exemptions associated with the SSL inspection profile and proxy addresses associated with the proxy protocol options profile. SSL exemptions and the `ssl-exemption-ip-rating` option work in both inspection modes (proxy and flow).

When the categories associated with the website domain and IP address are different, disabling the FortiGuard IP rating ensures that the FortiGuard domain category takes precedence when evaluating the preceding objects. For most websites, the domain category is valid when its IP address is unrated by FortiGuard. Since being unrated is considered as not having a category, the FortiGate uses the domain category as the website category.

A website might have an IP category that differs from its domain category. If they are different, the FortiGate uses the rating weight of the IP address or domain name to determine the rating result and decision. The rating weight is hard-coded in the FortiGate and depending on the relative category weights, the FortiGate may use the IP category instead of the website category. If the `ssl-exemption-ip-rating` option is disabled in the SSL inspection profile, then the FortiGate uses the domain category as the website category, which ensures SSL exemption operation as intended.

The `address-ip-rating` option in a proxy protocol options profile functions the same way as the `ssl-exemption-ip-rating` option. If the `address-ip-rating` option is disabled in a profile that is used in an explicit proxy policy that also uses a web filter profile, for HTTP or HTTPS traffic to a website that has different IP and domain categories and that matches the policy, the FortiGate will use the domain category when it evaluates categories for the web filter.

<!-- page 3085 -->

## Block or allow ECH TLS connections

Encrypted Client Hello (ECH) is an extension to TLS that allows TLS to effectively hide information that is exposed in the unencrypted TLS ClientHello message. The ClientHello is one of the first messages sent in a TLS handshake, containing information inside the Server Name Indication (SNI) field about the destination host. By encrypting the ClientHello, this information is not exposed in plaintext.

Using the ECH extension, the client queries DNS for the DNS record of the destination host containing the ECH configuration and public key for encrypting the ClientHello message. To prevent the identity from being exposed within the DNS query, clients usually use DoH or DoT to encrypt the DNS packets.

With the public key returned from the DNS server, the client can encrypt the ClientHello message, now called the inner ClientHello. An outer, unencrypted ClientHello must still be present to route to the server, often a CDN, that can unpack and reroute the traffic to the final destination.

support for inspecting TLS connections that utilize ECH is supported in both proxy and flow mode.

### Impact on the firewall

When a FortiGate does certificate inspection, for example for web category filtering, the FortiGate relies on the SNI field in the ClientHello to accurately determine the hostname of the server it is connecting to, and then performs category filtering based on this hostname. When ECH is used, this is equivalent to looking up the encrypted SNI field in the inner ClientHello. This means that applying ECH can break certificate inspection.

If the FortiGate is performing deep inspection, it always strips the ECH extension from an ECH, effectively forcing the client browser to use a non-ECH TLS connection.

### Prevent ECH from affecting certificate inspection

By preventing the use of ECH, the destination hostname is not encrypted and certificate inspection can be performed accurately on the SNI on the unencrypted ClientHello. There are two ways to do this:

**1.** Blocking the ClientHello that uses ECH, allowing TLS to fallback to using a plaintext ClientHello. **2.** Stripping the ECH response that is returned from the DNS server, preventing TLS from receiving the ECH encryption key to encrypt the ClientHello.

This feature is supported in both proxy and flow inspection mode.

### Configuration

**To configure blocking/allowing ECH and filtering on the SNI string in the TLS connection in the CLI:**

```
config firewall ssl-ssh-profile
    edit <name>
        config https
            set status certificate-inspection
            set encrypted-client-hello {block | allow}
        end
        config ech-outer-sni
            edit <name>
                set sni <string>
            next
        end
    next
end
```

<!-- page 3086 -->
| `encrypted-client-hello` `{block \| allow}` | Block/allow session based on existence of encrypted-client-hello. |
|---|---|
| `ech-outer-sni` | Filtering on the ClientHelloOuter Server Name Indications (SNIs) to be blocked. |
| `sni <string>` | ClientHelloOuter SNI to be blocked. |

**To configure stripping ECH information from DNS responses in the CLI:**

```
config dnsfilter profile
    edit <name>
        set strip-ech {enable | disable}
    next
end
```

| `strip-ech {enable \| disable}` | Enable/disable removal of the ECH service parameter from supporting DNS RRs. |
|---|---|

**To configure blocking/allowing ECH and filtering on the SNI string in the TLS connection GUI:**

Blocking/allowing ECH is only configurable in an SSL/SSH inspection profile with *Inspection method* set to *SSL Certificate Inspection*.

**1.** Go to *Security Profiles > SSL/SSH Inspection* and edit an existing profile or click *Create New*. **2.** Set *Inspection method* to *SSL Certificate Inspection*. **3.** Set *Encrypted Client Hello* to *Block*.

<!-- page 3087 -->

**4.** Click *OK*. SNIs cannot be configured in the GUI.

**To configure stripping ECH information from DNS responses in the GUI:**

**1.** Go to *Security Profiles > DNS Filter* and edit an existing profile or click *Create New*. **2.** Enable *Strip Encrypted Client Hello service parameters*.

**3.** Click *OK*.

### Examples

- Blocking TLS connections with certificate inspection when ECH is used in the TLS handshake through the FortiGate on page 3088

<!-- page 3088 -->

- Allowing TLS connections with certificate inspection when ECH is used in the TLS handshake through the FortiGate on page 3090

- Stripping ECH information from DoH responses on page 3092

### Blocking TLS connections with certificate inspection when ECH is used in the TLS handshake through the FortiGate

In this example, an SSL/SSH inspection profile is configured to block TLS connections from some SNIs when ECH is used in the TLS handshake. Client messages with the outer SNI `public.tls-ech.dev` are blocked.

A webfilter block message will be shown when trying to connect directly to public.tls-ech.dev. Accessing the webpage tls-ech.dev, which uses public.tls-ech.dev in its outer SNI, will show that the client is not using ECH.

**To configure blocking a TLS connection that uses ECH:**

**1.** Configure an SSL/SSH inspection profile to block ECH and set the SNIs to match the outer SNI in the ECH message during the TLS handshake:

```
config firewall ssl-ssh-profile
    edit "block-ech"
        config https
            set status certificate-inspection
            set encrypted-client-hello block
        end
        config ech-outer-sni
            edit "cloudflare"
                set sni "cloudflare-ech.com"
            next
            edit "tls-ech"
                set sni "public.tls-ech.dev"
            next
            edit "defo.ie"
                set sni "cover.defo.ie"
            next
        end
    next
end
```

**2.** Apply the profile in a firewall policy:

```
config firewall policy
    edit 1
        set ssl-ssh-profile "block-ech"
    next
end
```

<!-- page 3089 -->
**To check the results:**

**1.** In a browser, enable DNS over HTTPS. For example, in Firefox go to *Settings > Privacy & Security* and under *DNS over HTTPS* enable *Max Protection*.

**2.** Visit a website, such as *https://public.tls-ech.dev*. Because ECH is blocked and the outer SNI matches one of the configured SNIs, the ECH initiated by the browser is blocked. In this case, the browser shows a replacement message:

**3.** An SSL log shows the blocked connection:

```
  2: date=2024-04-24 time=11:35:12 eventtime=1713983712769767807 tz="-0700" logid="1702062101"
  type="utm" subtype="ssl" eventtype="ssl-negotiation" level="warning" vd="vdom1"
  action="blocked" policyid=1 poluuid="52bd500a-01cb-51ef-2e99-70fcf0e1da3b" policytype="policy"
  sessionid=120849 service="HTTPS" profile="block-ech" srcip=10.1.100.143 srcport=63253
  srccountry="Reserved" dstip=34.138.246.121 dstport=443 dstcountry="United States"
  srcintf="port1" srcintfrole="undefined" dstintf="port3" dstintfrole="undefined"
  srcuuid="fbd0def6-01ca-51ef-496f-08c90cb6b123" dstuuid="fbd0def6-01ca-51ef-496f-08c90cb6b123"
proto=6 eventsubtype="encrypted-client-hello" hostname="public.tls-ech.dev" msg="SSL
connection is blocked."
```

<!-- page 3090 -->
**4.** Try to visit a different website, such as *tls-ech.dev*, that does not match a default SNI to be blocked. The browser will initially try to establish an ECH-enabled TLS connection to *public.tls-ech.dev*, but that will be blocked, forcing the browser to connect to the actual website without ECH. In this case, the browser will load the actual website and not the replacement message:

### Allowing TLS connections with certificate inspection when ECH is used in the TLS handshake through the FortiGate

In this example, an SSL/SSH inspection profile is configured to allow TLS connections when ECH is used in the TLS handshake.

**To configure allowing a TLS connection that uses ECH in the GUI:**

**1.** Go to *Security Profiles > SSL/SSH Inspection* and edit an existing profile or click *Create New*. **2.** Set *Inspection method* to *SSL Certificate Inspection*. **3.** Set *Encrypted Client Hello* to *Allow*. **4.** Click *OK*. **5.** Go to *Policy & Objects > Firewall Policy* and edit an existing policy or click *Create New*. **6.** Set *SSL inspection* to the SSL/SSH Inspection profile.

<!-- page 3091 -->

**7.** Click *OK*.

**To configure allowing a TLS connection that uses ECH in the CLI:**

**1.** Configure an SSL/SSH inspection profile to block ECH and set the SNIs to match the outer SNI in the ECH message during the TLS handshake:

```
config firewall ssl-ssh-profile
    edit "allow-ech"
        config https
            set status certificate-inspection
            set encrypted-client-hello allow
        end
    next
end
```

**2.** Apply the profile in a firewall policy:

```
config firewall policy
    edit 1
        set ssl-ssh-profile "allow-ech"
    next
end
```

**To check the results:**

**1.** In a browser, enable DNS over HTTPS. For example, in Firefox go to *Settings > Privacy & Security* and under *DNS over HTTPS* enable *Max Protection*. **2.** Visit a website, such as *https://public.tls-ech.dev*. The ECH-enabled TLS connection is allowed through the firewall policy and the website opens:

<!-- page 3092 -->

**3.** An SSL log shows the allowed connection:

```
2: date=2024-04-24 time=11:13:31 eventtime=1713982410688781760 tz="-0700" logid="1702062103"
type="utm" subtype="ssl" eventtype="ssl-negotiation" level="information" vd="vdom1"
action="info" policyid=1 poluuid="52bd500a-01cb-51ef-2e99-70fcf0e1da3b" policytype="policy"
sessionid=118528 service="HTTPS" profile="allow-ech" srcip=10.1.100.143 srcport=63232
srccountry="Reserved" dstip=34.138.246.121 dstport=443 dstcountry="United States"
srcintf="port1" srcintfrole="undefined" dstintf="port3" dstintfrole="undefined"
srcuuid="fbd0def6-01ca-51ef-496f-08c90cb6b123" dstuuid="fbd0def6-01ca-51ef-496f-08c90cb6b123"
proto=6 eventsubtype="encrypted-client-hello" hostname="public.tls-ech.dev"
```

### Stripping ECH information from DoH responses

DNS filters are used to strip ECH information from DNS responses, and force the browser to not use ECH for TLS connections. The browser relies on the ECH information from DNS over HTTPS (DoH) for ECH-enabled TLS connections.

In this example, a client sends a DoH query to a Cloudflare DNS server. The ECH information in the DNS response is stripped.

**1.** Policy 3 performs deep inspection on DoH traffic between the browser and the DoH server (mozilla.cloudflare-dns.com). A DNS filter profile is applied that strips the ECH information from the DoH response, forcing the browser to use a non-ECH TLS connection. **2.** The browser then establishes a TLS connection through policy 1. Although policy 1 has an SSL/SSH inspection profile applied that allows ECH, ECH is not used because the ECH information from the DoH response was stripped by policy 3.

<!-- page 3093 -->

**To configure and test stripping ECH information from DoH responses:**

**1.** Configure the DNS filter profile that removes the ECH information:

```
config dnsfilter profile
    edit "strip-ech-enable"
        set strip-ech enable
    next
end
```

**2.** Configure a firewall address:

```
config firewall address
    edit "mozilla.cloudflare-dns.com"
        set type fqdn
        set fqdn "mozilla.cloudflare-dns.com."
    next
end
```

**3.** Configure the policies:

```
config firewall policy
    edit 3
        set srcintf "port1"
        set dstintf "port3"
        set action accept
        set srcaddr "all"
        set dstaddr "mozilla.cloudflare-dns.com"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set inspection-mode proxy
        set ssl-ssh-profile "deep-inspection"
        set dnsfilter-profile "strip-ech-enable"
        set logtraffic all
        set nat enable
    next
    edit 1
        set srcintf "port1"
        set dstintf "port3"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set inspection-mode proxy
        set ssl-ssh-profile "allow-ech"
        set logtraffic all
        set nat enable
    next
end
```

**4.** In a browser, go to *https://public.tls-ech.dev* to see that ECH is not being used:

<!-- page 3094 -->

**5.** The debug log will show that the ECH service parameter was removed:

```
# diagnose debug application dnsproxy -1
...
[worker 0] dns_secure_filter_ech()-2166: Found ECH key=5
...
[worker 0] dns_secure_filter_ech()-2203: Removed ECH service parameter
```

**6.** If the DNS filter profile is changed to disable stripping the ECH information, then the website will show that ECH is being used:

```
config dnsfilter profile
    edit "strip-ech-enable"
        set strip-ech disable
    next
end
```

## Configuring certificate probe failure option

The `cert-probe-failure` command is not available for FortiGate models with 2 GB RAM or less, including FortiGate/FortiWiFi 40F and 60F series of devices and their variants, and FortiGate-Rugged 60F (2 GB versions only). See Proxy-related features not supported on FortiGate 2 GB RAM models on page 133.

With an SSL inspection profile configured for either certificate or deep inspection, the FortiGate performs certificate probing where it checks a server certificate before a client-server HTTPS connection is established. Certificate probe failures can occur due to issues like TCP or TLS handshake failures, misrouted traffic, or untrusted root or intermediate CA certificates. If a certificate is invalid, untrusted, or mismatched, then the FortiGate flags a certificate probe failure in the logs.

Certificate probe failure can be allowed or blocked for HTTPS and SSL:

```
config firewall ssl-ssh-profile
    edit <name>
        config https
            set cert-probe-failure {allow | block}
        end
        config ssl
            set cert-probe-failure {allow | block}
        end
    next
end
```

<!-- page 3095 -->
| **Option** | **Description** |
|---|---|
| `allow` | Bypass the session when unable to retrieve server's certificate for inspection. |
| `block` | Block the session when unable to retrieve server's certificate for inspection. |

For cases that have increased security requirements or stringent organization security policy, certificate probe failure may need to be configured to block. `cert-probe-failure` is available for custom SSL deep inspection profiles. This option applies to flow mode policies and is available when inspecting all ports is disabled (`set` `inspect-all disable`).

## Post-Quantum Cryptography support in SSL deep inspection

FortiGate supports TLS 1.3 Post-Quantum Cryptography (PQC) in SSL deep inspection (proxy and flow mode), enabling secure traffic inspection. This ensures compatibility with modern browsers and PQC-enabled servers that use hybrid PQC algorithms, such as X25519MLKEM768.

SSL deep inspection supports both PQC key exchange and post-quantum TLS authentication technologies:

- Hybrid PQC key exchange algorithms:

- X25519MLKEM768 (0x11EC)

- SecP256r1MLKEM768 (0x11EB)

- SecP384r1MLKEM1024 (0x11ED)

- Pure PQC key exchange algorithms:

- MLKEM512 (0x1302)

- MLKEM768 (0x1302)

- MLKEM1024 (0x1302)

- ML-DSA post-quantum signature algorithms for TLS authentication in flow-based inspection:

- ML-DSA-44

- ML-DSA-65

- ML-DSA-87

This enables FortiGate to inspect TLS traffic that uses quantum-resistant cryptographic mechanisms for both key establishment and certificate authentication.

<!-- page 3096 -->

### Proxy mode

FortiGate can perform SSL deep inspection and allow clients to access PQC-enabled web servers in proxy mode.

Support is provided for DNS over TLS, HTTPS (1.0, 2.0, 3.0), POP3, IMAPS, and SMTPS with deep inspection to negotiate hybrid+ML-KEM. Hybrid+ML-KEM and ML-KEM are also supported when these protocols are used in a virtual server or explicit-proxy modes.

Although SIP over TLS and the urlfilter TLS connection to FortiGuard use the same TLS implementation as HTTPS, POP3, IMAPS, and SMTPS, they do not currently support hybrid PQC and ML-KEM.

### Example

This example demonstrates the following scenarios:

- How clients can connect to a web server that uses PQC encryption.

- How clients can access through a DNS connection to Cloudflare a web server using hybrid PQC key exchange.

First configure the FortiGate for testing, and use the same configuration to test both scenarios.

**To configure FortiGate for testing:**

**1.** Clone a deep-inspection profile and add port 6000-6005 to HTTPS: **a.** Go to *Security Profiles > SSL/SSH Inspection*. **b.** Select a deep-inspection profile, and click *Clone*. **c.** Leave *Name* set to *Clone of deep-inspection*. **d.** Under *Protocol Port Mapping*, enable *HTTPS*, and enter *443,6000,6001,6002,6003,6004,6005*. **e.** Click *OK* to save the changes to *Clone of deep-inspection*. **2.** Add Port Range 6000–6005 to the HTTPS Service: **a.** Go to *Policy & Objects > Service*. **b.** Locate the service named HTTPS and click *Edit*. **c.** In the *Edit Service* window, scroll to the *Protocol Options* section. **d.** Under *Destination Port*, click *+* to add a new port entry. **e.** Set the second entry to:

- *Protocol*: TCP

- *Low*: 6000

- *High*: 6005 **f.** Confirm the configuration and click *OK* to save the service. **3.** Configure a policy and select the *Clone of deep-inspection* profile.

```
config firewall policy
   edit 1
       set srcintf "port2"
       set dstintf "port1"
       set action accept
       set srcaddr "all"
       set dstaddr "all"
       set schedule "always"
       set service "ALL"
       set utm-status enable
       set inspection-mode proxy
       set ssl-ssh-profile "Clone of deep-inspection"
       set av-profile "av"
       set logtraffic all
       set nat enable
  next
end
```

<!-- page 3097 -->
**4.** Test the following scenarios:

- Connect to a web server that uses PQC encryption on page 3097

- Send DNS to a Cloudflare DNS server that uses PQC encryption on page 3097

**Connect to a web server that uses PQC encryption**

`test.openquantumsafe.org:6000` supports the X25519MLKEM768 key exchange algorithm. Previously, hybrid PQC algorithm was downgraded to non-ML-KEM encryption, and the site would be unreachable. Now, the client can access the web server using hybrid PQC key exchange.

**Send DNS to a Cloudflare DNS server that uses PQC encryption**

**To test the example:**

**1.** In a browser, enable secure DNS connection with Cloudflare (1.1.1.1) to force DNS over TLS.

<!-- page 3098 -->

**2.** Packet capture shows that the Client Hello sent to the Cloudflare DNS server uses X25519MLKEM768.

### Flow mode

FortiGate also supports TLS 1.3 PQC in SSL deep inspection in flow mode, enabling secure traffic inspection.

In previous IPS Engine versions, clients could not access web servers that used hybrid PQC key exchanges. With the updated IPS Engine, clients can successfully access servers that use hybrid PQC algorithms such as X25519MLKEM768.

### Example: Deep inspection on a PQC-enabled servers

`test.openquantumsafe.org:6003` supports the X25519MLKEM768 key exchange algorithm.

On a version of IPS Engine that supports PQC key exchanges, clients can now successfully access web servers using hybrid PQC key exchange.

<!-- page 3099 -->

When using TLS 1.3 with the X25519MLKEM768 (hybrid PQC) key exchange, we can confirm that the IPS SSL Status displays the supported groups and their trigger counters in the `TLS 1.3 (EC)DHE Named Groups` section.

The following shows the status of IPS SSL when X25519MLKEM768 hybrid PQC was triggered once:

```
# diagnose ips ssl status
---------------------------------------------------------
TLS 1.3 (EC)DHE Named Groups:
   secp256r1:
               0
   secp384r1:
               0
   secp521r1:
               0
      x25519:
               0
        x448:
               0
   ffdhe2048:
               0
   ffdhe3072:
               0
   ffdhe4096:
               0
   ffdhe6144:
               0
   ffdhe8192:
               0
    mlkem512:
               0
    mlkem768:
               0
   mlkem1024:
               0
  secp256r1mlkem768:
                      0
  x25519mlkem768:
                   1
  secp384r1mlkem1024:
                       0
---------------------------------------------------------
```

### Post-quantum TLS authentication support

FortiGate supports ML-DSA post-quantum signature algorithms (ML-DSA-44, ML-DSA-65, and ML-DSA-87) in TLS deep inspection when using flow-based inspection. This enhancement enables TLS connections that require post-quantum authentication while protecting against quantum-era threats.

Clients can now establish TLS 1.3 connections that use ML-DSA signatures for certificate authentication during the TLS handshake when SSL deep inspection is enabled.

**Example: TLS authentication using ML-DSA**

In this example, a deep-inspection profile is created with HTTPS service enabled for ports 443 and 6182. The deep-inspection profile is used in a firewall policy.

<!-- page 3100 -->

The additional port 6182 is configured only to support the test scenario demonstrated in this example. In production deployments, HTTPS services typically operate on the default port (443), and adding an additional port is not required, unless explicitly needed for custom applications or testing purposes.

The configuration is tested using an Open Quantum Safe (OQS) enabled curl client. The client establishes a TLS 1.3 connection using the ML-DSA-44 signature algorithm for TLS authentication through a FortiGate firewall with SSL deep inspection enabled.

https://test.openquantumsafe.org:6182 is a public URL often used for testing PQ TLS authentication.

**To configure FortiGate for testing:**

**1.** Clone a deep-inspection profile and add port 6182 to HTTPS: **a.** Go to *Security Profiles > SSL/SSH Inspection*. **b.** Select a deep-inspection profile, and click *Clone*. **c.** Leave *Name* set to *Clone of deep-inspection*. **d.** Under *Protocol Port Mapping*, enable *HTTPS*, and enter *443* and *6182*. **e.** Click *OK* to save the changes to *Clone of deep-inspection*. **2.** Add port 6182 to the HTTPS Service: **a.** Go to *Policy & Objects > Service*. **b.** Locate the service named *HTTPS* and click *Edit*. **c.** In the *Edit Service* window, scroll to the *Protocol Options* section. **d.** Under *Destination Port*, click *+* to add a new port entry. **e.** Set the second entry to:

- Protocol: TCP

- Low: 6182 **f.** Confirm the configuration, and click *OK* to save the service. **3.** Configure a firewall policy, and select the `Cloned of deep-inspection` profile. For example:

```
config firewall policy
    edit 1
        set srcintf "port1"
        set dstintf "port3"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set ssl-ssh-profile "Clone of deep-inspection"
        set logtraffic all
        set nat enable
    next
end
```

<!-- page 3101 -->
**To test:**

**1.** Use a version of the curl client that supports Open Quantum Safe (OQS) to establish a TLS 1.3 connection using the ML-DSA-44 signature algorithm for TLS authentication in the TLS handshake through a FortiGate firewall with SSL Deep Inspection enabled. For example, with SSL deep inspection applied in a flow-mode firewall policy, use this command to send an HTTPS request and require PQ TLS authentication by ML-DSA-44. The connection should succeed and indicate that TLS 1.3 is using the X25519MLKEM768 key exchange algorithm with the ML-DSA-44 signature algorithm:

```
# /snap/bin/curl -vk --curves X25519MLKEM768 --sigalgs "mldsa44"
https://test.openquantumsafe.org:6182
*
    Trying 158.177.245.197:6182...
* Host test.openquantumsafe.org:6182 was resolved.
* IPv6: (none)
* IPv4: 158.177.245.197
* ALPN: curl offers h2,http/1.1
* TLSv1.3 (OUT), TLS handshake, Client hello (1):
* SSL Trust: peer verification disabled
* TLSv1.3 (IN), TLS handshake, Server hello (2):
* TLSv1.3 (IN), TLS change cipher, Change cipher spec (1):
* TLSv1.3 (IN), TLS handshake, Encrypted Extensions (8):
* TLSv1.3 (IN), TLS handshake, Certificate (11):
* TLSv1.3 (IN), TLS handshake, CERT verify (15):
* TLSv1.3 (IN), TLS handshake, Finished (20):
* TLSv1.3 (OUT), TLS change cipher, Change cipher spec (1):
* TLSv1.3 (OUT), TLS handshake, Finished (20):
* SSL connection using TLSv1.3 / TLS_AES_256_GCM_SHA384 / X25519MLKEM768 / id-ml-dsa-44
* ALPN: server accepted http/1.1
* Server certificate:
*
    subject: CN=test.openquantumsafe.org
*
    start date: Dec 11 21:10:09 2025 GMT
*
    expire date: Dec 11 21:10:09 2026 GMT
*
    issuer: C=US; ST=California; L=Sunnyvale; O=Fortinet; OU=Certificate Authority;
CN=Fortinet Untrusted CA; emailAddress=support@fortinet.com
*
    Certificate level 0: Public key type ML-DSA-44 (10496/128 Bits/secBits), signed using
sha256WithRSAEncryption
* OpenSSL verify result: 14
*
   SSL certificate verification failed, continuing anyway!
* Established connection to test.openquantumsafe.org (158.177.245.197 port 6182) from
10.1.100.13 port 60292
* using HTTP/1.x
> GET / HTTP/1.1
> Host: test.openquantumsafe.org:6182
> User-Agent: curl/8.20.0
> Accept: */*
>
* Request completely sent off
* TLSv1.3 (IN), TLS handshake, Newsession Ticket (4):
* TLSv1.3 (IN), TLS handshake, Newsession Ticket (4):
< HTTP/1.1 200 OK
< Server: nginx/1.27.4
< Date: Fri, 26 Jun 2026 03:39:50 GMT
< Content-Type: text/html
< Transfer-Encoding: chunked
< Connection: close
<
<!DOCTYPE html>
<html>
<head>
<title>Open Quantum Safe interop test server for quantum-safe cryptography</title>
</head>
<body>
<h1 align=center>
Successfully connected using
mldsa44-X25519MLKEM768!
</h1>
Client-side KEM algorithm(s) indicated:
X25519MLKEM768
</body>
</html>
```

<!-- page 3102 -->
**2.** View the utm-ssl handshake log:

```
2: date=2026-06-25 time=20:27:12 eventtime=1782444432006830965 tz="-0700" logid="1703062200"
type="utm" subtype="ssl" eventtype="ssl-server-cert-info" level="information" vd="vdom1"
action="info" policyid=1 poluuid="1976d466-6e6a-51f1-d953-1a73ed88acb1" policytype="policy"
sessionid=27593 service="SSL" profile="deep-inspection-clone" srcip=10.1.100.13 srcport=55416
srccountry="Reserved" dstip=158.177.245.197 dstport=6182 dstcountry="Germany" srcintf="port1"
srcintfrole="undefined" dstintf="port3" dstintfrole="undefined" srcuuid="a5d3ffca-6e69-51f1-
148d-6763447910eb" dstuuid="a5d3ffca-6e69-51f1-148d-6763447910eb" proto=6
sni="test.openquantumsafe.org" eventsubtype="server-cert-info"
hostname="test.openquantumsafe.org" notbefore="2025-12-11T21:10:09Z" notafter="2026-12-
11T21:10:09Z" issuer="oqstest_intermediate_mldsa44" cn="test.openquantumsafe.org"
san="test.openquantumsafe.org" sn="3ac7a1c029dd653e21ee0d0b29ea6378edeb9796"
ski="975c309467cccc774d20512d9174c738a557f3ed"
certhash="0ff31633509e2f765ecee6cf08187b9059290c99" keyalgo="unknown" keysize=10496
```

## PQC-Classical TLS key exchange translation support in proxy mode SSL deep ins...

Support has been added for TLS key exchange translation between PQC and classical algorithms in SSL Deep Inspection (proxy mode). This enables seamless interoperability between PQC-enabled and legacy services while preserving full inspection and supporting gradual adoption of quantum-safe cryptography without service disruption.

**To configure the TLS handshake negotiation behavior:**

```
config firewall ssl-ssh-profile
    edit <name>
        config ssl
            set inspect-all deep-inspection
            set tls-handshake-mode {sync | dual}
        end
        config {https | ftps | dot}
            set status deep-inspection
            set tls-handshake-mode {sync | dual}
        end
    next
end
```

<!-- page 3103 -->
| **Parameter** | **Description** |
|---|---|
| `tls-handshake-mode {sync \|` `dual}` | Proxy-mode TLS handshake negotiation behaviour. • `sync`: Version, key exchange, and signature algorithm negotiated according to server. • `dual`: Version, key exchange, and signature algorithm negotiated independently between client-to-proxy and proxy-to-server. When configured under `config ssl`, the setting overrides the protocol- specific settings (https, ftps, dot) and the configuration is hidden for each individual protocol. |

### Example configuration

Use this FortiGate configuration for the examples.

**To configure FortiGate for testing:**

**1.** On FortiGate, clone a deep-inspection profile and add ports 6003 and 1012 to HTTPS: **a.** Go to *Security Profiles > SSL/SSH Inspection*. **b.** Select a deep-inspection profile, and click *Clone*. **c.** Leave *Name* set to *Clone of deep-inspection*. **d.** Under *Protocol Port Mapping*, enable HTTPS, and enter *443, 6003, 1012*. **e.** Click *OK* to save the changes to *Clone of deep-inspection*. **f.** Edit the *Clone of deep-inspection* in the CLI and enter the following command:

```
config firewall ssl-ssh-profile
    edit "Clone of deep-inspection"
        config https
            set tls-handshake-mode dual
        end
    next
end
```

**2.** Add ports 6003 and 1012 to the HTTPS service: **a.** Go to *Policy & Objects > Service*. **b.** Edit the *HTTPS* service. **c.** In the *Edit Service* window, scroll to the *Protocol Options* section.

<!-- page 3104 -->

**d.** Add a *Destination Port* entry and set it to:

- *Protocol*: TCP

- *Low*: 6003 **e.** Add another Destination Port entry and set it to:

- *Protocol*: TCP

- *Low*: 1012 **f.** Confirm the configuration and click *OK* to save the service. **3.** Configure a policy and select the *Clone of deep-inspection* profile.

```
config firewall policy
    edit 1
       set srcintf "port2"
       set dstintf "port1"
       set action accept
       set srcaddr "all"
       set dstaddr "all"
       set schedule "always"
       set service "ALL"
       set utm-status enable
       set inspection-mode proxy
       set ssl-ssh-profile "Clone of deep-inspection"
       set logtraffic all
       set nat enable
    next
end
```

### Example 1 - SSL forward proxy for mixed PQC and classical environments

In this example, an enterprise network includes a mix of cryptographic capabilities, where some internal clients or legacy endpoints use classical TLS key exchange (X25519), while external SaaS applications and modern services support or prefer PQC/hybrid algorithms (for example, X25519MLKEM768). This mismatch can lead to failed TLS negotiations or inconsistent connectivity when direct communication occurs.

With SSL Deep Inspection enabled in proxy mode, FortiGate independently negotiates TLS sessions on both sides of the connection. It establishes a secure session with the client using the best supported algorithm (classical or PQC), and separately negotiates with the destination server using its supported capabilities. Traffic is decrypted, inspected, and re-encrypted between the two sessions. As a result, organizations maintain seamless access to both PQC-enabled and legacy external services while preserving full security inspection. This approach enables gradual adoption of quantum-safe cryptography without disrupting existing workflows or requiring immediate upgrades across all clients and services.

<!-- page 3105 -->

**To disable ML-KEM support in Firefox:**

**1.** Open Firefox and enter *about:config* into the address bar then press *Enter*. **2.** You will see a warning screen that says *Proceed with Caution*. Click *Accept the Risk and Continue*. **3.** Use the search box to find *security.tls.enable_kyber*. Its default value should be set to *true*. **4.** Click the toggle button on the far right of the row to change its value to *false*. **5.** Optionally, to ensure that it is completely disabled across all protocols, use the search box to find *network.http.http3.enable_kyber* and, if it exists, toggle its value to *false* as well. **6.** Optionally, to test TLS 1.2, use the search box to find *security.tls.version.max* and set its value to *3*. For TLS 1.3, set it's value to *4*. **7.** Restart Firefox to ensure that the changes take effect completely.

**To check the results:**

test.openquantumsafe.org:6003 supports X25519MLKEM768 as the supported key exchange algorithm.

Previously, the client could not access the web server that only supports PQC using classic X25519:

With this new feature, the client can access the web server with classic X25519 with TLS 1.2 or TLS 1.3:

<!-- page 3106 -->

The SSL-UTM logs show the tls-handshake:

```
1: date=2026-07-02 time=10:15:08 eventtime=1783012507477072122 tz="-0700" logid="1704062220"
type="utm" subtype="ssl" eventtype="ssl-handshake" level="information" vd="vdom1" action="info"
policyid=1 poluuid="5bb7deaa-6a92-51f1-e149-189d437f1d49" policytype="policy" sessionid=4049
service="HTTPS" profile="deep-inspection-clone" srcip=10.1.100.111 srcport=57268
srccountry="Reserved" dstip=158.177.245.197 dstport=6003 dstcountry="Germany" srcintf="port1"
srcintfrole="undefined" dstintf="port2" dstintfrole="undefined" srcuuid="fc4e1eca-6a91-51f1-5150-
b5b5e1b46560" dstuuid="fc4e1eca-6a91-51f1-5150-b5b5e1b46560" proto=6 tlsver="tls1.3"
sni="test.openquantumsafe.org" cipher="0x1302" kxproto="hybrid" kxcurve="X25519MLKEM768"
armtype="proxy-to-server" eventsubtype="handshake-done" hostname="test.openquantumsafe.org"
handshake="full" mitm="yes"
2: date=2026-07-02 time=10:15:08 eventtime=1783012507477044874 tz="-0700" logid="1704062220"
type="utm" subtype="ssl" eventtype="ssl-handshake" level="information" vd="vdom1" action="info"
policyid=1 poluuid="5bb7deaa-6a92-51f1-e149-189d437f1d49" policytype="policy" sessionid=4049
service="HTTPS" profile="deep-inspection-clone" srcip=10.1.100.111 srcport=57268
srccountry="Reserved" dstip=158.177.245.197 dstport=6003 dstcountry="Germany" srcintf="port1"
srcintfrole="undefined" dstintf="port2" dstintfrole="undefined" srcuuid="fc4e1eca-6a91-51f1-5150-
b5b5e1b46560" dstuuid="fc4e1eca-6a91-51f1-5150-b5b5e1b46560" proto=6 tlsver="tls1.2"
sni="test.openquantumsafe.org" cipher="0xc02b" authalgo="ecdsa" kxproto="ecdhe" kxcurve="x25519"
armtype="client-to-proxy" eventsubtype="handshake-done" hostname="test.openquantumsafe.org"
handshake="full" mitm="yes"
```

### Example 2 - Enabling PQC clients to access legacy applications

In this example, an organization hosts a web application that only supports classical TLS key exchange (X25519), while external clients such as modern browsers or API tools negotiate or enforce PQC/hybrid algorithms (for example, X25519MLKEM768). Due to this mismatch, direct TLS negotiation fails and clients cannot establish a secure session with the server.

<!-- page 3107 -->

With SSL Deep Inspection enabled in proxy mode, FortiGate acts as a translation proxy. It terminates the incoming PQC-based TLS session from the client, decrypts and inspects the traffic, and then establishes a new TLS connection to the backend application using a classical key exchange supported by the server. This allows seamless communication between PQC-capable clients and legacy applications without requiring changes to the server infrastructure. As a result, organizations can adopt quantum-safe client connectivity while maintaining compatibility with existing applications, ensuring uninterrupted access, consistent security inspection, and a smooth transition toward PQC adoption.

The curl command is used to force the use of PQC.

Previously, the client could not use PQC to access the web server that does not support PQC:

```
root@PQC-Client:/home/fosqa# curl -vk --curves X25519MLKEM768 https://tls-v1-2.badssl.com:1012 -I
-4 --tlsv1.3
* Host tls-v1-2.badssl.com:1012 was resolved.
* IPv6: (none)
* IPv4: 104.154.89.105
*
    Trying 104.154.89.105:1012...
* ALPN: curl offers h2,http/1.1
* TLSv1.3 (OUT), TLS handshake, Client hello (1):
* TLSv1.3 (OUT), TLS alert, decode error (562):
* TLS connect error: error:0A000126:SSL routines::unexpected eof while reading
* closing connection #0
curl: (35) TLS connect error: error:0A000126:SSL routines::unexpected eof while reading
```

With this new feature, the client can use PQC to access the web server that does not support PQC:

```
root@PQC-Client:/home/fosqa# curl -vk --curves X25519MLKEM768 https://tls-v1-2.badssl.com:1012 -I
-4* Host tls-v1-2.badssl.com:1012 was resolved.
* IPv6: (none)
* IPv4: 104.154.89.105
*
    Trying 104.154.89.105:1012...
* ALPN: curl offers h2,http/1.1
* TLSv1.3 (OUT), TLS handshake, Client hello (1):
* TLSv1.3 (IN), TLS handshake, Server hello (2):
* TLSv1.3 (IN), TLS change cipher, Change cipher spec (1):
* TLSv1.3 (IN), TLS handshake, Encrypted Extensions (8):
* TLSv1.3 (IN), TLS handshake, Certificate (11):
* TLSv1.3 (IN), TLS handshake, CERT verify (15):
* TLSv1.3 (IN), TLS handshake, Finished (20):
* TLSv1.3 (OUT), TLS change cipher, Change cipher spec (1):
* TLSv1.3 (OUT), TLS handshake, Finished (20):
* SSL connection using TLSv1.3 / TLS_AES_256_GCM_SHA384 / X25519MLKEM768 / id-ecPublicKey
* ALPN: server accepted http/1.1
* Server certificate:
*
   subject: CN=*.badssl.com
*
   start date: May 26 20:02:50 2026 GMT
*
   expire date: Jul
                     6 18:05:27 2026 GMT
*
   issuer: C=US; ST=California; L=Sunnyvale; O=Fortinet; OU=Certificate Authority;
CN=FG121GTK25001885; emailAddress=support@fortinet.com
*
   SSL certificate verify result: self-signed certificate in certificate chain (19), continuing
anyway.
*
    Certificate level 0: Public key type EC/prime256v1 (256/128 Bits/secBits), signed using
sha256WithRSAEncryption
*
    Certificate level 1: Public key type RSA (2048/112 Bits/secBits), signed using
sha256WithRSAEncryption
* Connected to tls-v1-2.badssl.com (104.154.89.105) port 1012
* using HTTP/1.x
> HEAD / HTTP/1.1
> Host: tls-v1-2.badssl.com:1012
> User-Agent: curl/8.14.1
> Accept: */*
>
* Request completely sent off
< HTTP/1.1 200 OK
HTTP/1.1 200 OK
[...]
* Connection #0 to host tls-v1-2.badssl.com left intact
```

<!-- page 3108 -->
The SSL-UTM logs show the tls-handshake:

```
1: date=2026-07-02 time=11:05:27 eventtime=1783015527227730412 tz="-0700" logid="1704062220"
type="utm" subtype="ssl" eventtype="ssl-handshake" level="information" vd="vdom1" action="info"
policyid=1 poluuid="5bb7deaa-6a92-51f1-e149-189d437f1d49" policytype="policy" sessionid=6163
service="HTTPS" profile="deep-inspection-clone" srcip=10.1.100.151 srcport=37780
srccountry="Reserved" dstip=104.154.89.105 dstport=1012 dstcountry="United States" srcintf="port1"
srcintfrole="undefined" dstintf="port2" dstintfrole="undefined" srcuuid="fc4e1eca-6a91-51f1-5150-
b5b5e1b46560" dstuuid="fc4e1eca-6a91-51f1-5150-b5b5e1b46560" proto=6 tlsver="tls1.2" sni="tls-v1-
2.badssl.com" cipher="0xc030" authalgo="rsa" kxproto="ecdhe" kxcurve="secp256r1" armtype="proxy-
to-server" eventsubtype="handshake-done" hostname="tls-v1-2.badssl.com" handshake="full"
mitm="yes"
2: date=2026-07-02 time=11:05:27 eventtime=1783015527227727465 tz="-0700" logid="1704062220"
type="utm" subtype="ssl" eventtype="ssl-handshake" level="information" vd="vdom1" action="info"
policyid=1 poluuid="5bb7deaa-6a92-51f1-e149-189d437f1d49" policytype="policy" sessionid=6163
service="HTTPS" profile="deep-inspection-clone" srcip=10.1.100.151 srcport=37780
srccountry="Reserved" dstip=104.154.89.105 dstport=1012 dstcountry="United States" srcintf="port1"
srcintfrole="undefined" dstintf="port2" dstintfrole="undefined" srcuuid="fc4e1eca-6a91-51f1-5150-
b5b5e1b46560" dstuuid="fc4e1eca-6a91-51f1-5150-b5b5e1b46560" proto=6 tlsver="tls1.3" sni="tls-v1-
2.badssl.com" cipher="0x1302" kxproto="hybrid" kxcurve="X25519MLKEM768" armtype="client-to-proxy"
eventsubtype="handshake-done" hostname="tls-v1-2.badssl.com" handshake="full" mitm="yes"
```
