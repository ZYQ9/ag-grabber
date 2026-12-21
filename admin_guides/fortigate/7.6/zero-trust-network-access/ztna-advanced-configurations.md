---
product: "FortiOS"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/14c24d37-e9b8-11f1-831c-8acd96f18539/FortiOS-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/7.6.9/administration-guide"
chapter: "Zero Trust Network Access"
title: "ZTNA advanced configurations"
pages: [1631, 1661]
---

# ZTNA advanced configurations

<!-- page 1631 -->

This section includes the following ZTNA advanced configurations:

- Access control of unmanageable and unknown devices on page 1631

- HTTP2 connection coalescing and concurrent multiplexing for ZTNA on page 1637

- Fabric integration with FortiGSLB on page 1640

- ZTNA agentless web-based application access on page 1645

- ZTNA domain matching on page 1654

## Access control of unmanageable and unknown devices

The ZTNA application gateway can determine whether a client device that does not have FortiClient installed is a mobile device that is considered unmanageable, or is not a mobile device that is considered unknown. The ZTNA application gateway tags the device as either `EMS_ALL_UNMANAGEABLE_CLIENTS` or `EMS_ALL_UNKNOWN_` `CLIENTS` respectively. The FortiGate WAD process achieves this by either matching device TLS fingerprints against a library or learning information from the HTTP User-Agent header if the `set user-agent-detect` setting is enabled.

### Configuring the ZTNA access proxy and proxy policy

The `EMS_ALL_UNMANAGEABLE_CLIENTS` and `EMS_ALL_UNKNOWN_CLIENTS` tags allow for ZTNA access control of unmanageable and unknown devices using a proxy policy. The `accept-unmanageable` option for the `empty-cert-action` setting allows unmanageable clients to continue ZTNA proxy rule processing.

```
config firewall vip
    edit <name>
        set type access-proxy
        set client-cert enable
        set user-agent-detect {enable | disable}
        set empty-cert-action {accept | block | accept-unmanageable}
    next
end
```

<!-- page 1632 -->
| `type access-proxy` | Configure an access proxy. |
|---|---|
| `client-cert enable` | Enable requesting client certificate. |
| `user-agent-detect {enable \|` `disable}` | Enable/disable detecting the device type by HTTP User-Agent if no client certificate is provided (default = enable). |
| `empty-cert-action {accept \|` `block \| accept-` `unmanageable}` | Set the action for an empty client certificate: • `accept`: accept the SSL handshake if the client certificate is empty. • `block`: block the SSL handshake if the client certificate is empty. • `accept-unmanageable`: accept the SSL handshake only if the end point is unmanageable. |

The `user-agent-detect` and `empty-cert-action` settings can only be configured in the CLI.

```
config firewall proxy-policy
    edit <id>
        set ztna-ems-tag {EMS_ALL_UNMANAGEABLE_CLIENTS | EMS_ALL_UNKNOWN_CLIENTS}
    next
end
```

| `ztna-ems-tag {EMS_ALL_` `UNMANAGEABLE_CLIENTS \|` `EMS_ALL_UNKNOWN_` `CLIENTS}` | Set the EMS tag names: • `EMS_ALL_UNMANAGEABLE_CLIENTS`: match any device that is unmanageable. • `EMS_ALL_UNKNOWN_CLIENTS`: match any device that is not recognized. |
|---|---|

Consider the following use cases.

- Case 1: if a client device sends a TLS client hello in a mobile pattern, then WAD will try to match its TLS fingerprint with a WAD original library and mark it with an `EMS_ALL_UNMANAGEABLE_CLIENTS` tag.

- Case 2: if WAD cannot match the TLS fingerprint with an original library but `user-agent-detect` is enabled (under `config firewall access-proxy`), WAD will try to learn the device type from client request's User-Agent header. If it matches a mobile device, then it is still marked with an `EMS_ALL_UNMANAGEABLE_CLIENTS` tag.

- Case 3: if WAD cannot match the TLS fingerprint with an existing original or temporary library, or cannot learn it from User-Agent header, or `user-agent-detect` is disabled, then it will mark the device as `EMS_ALL_` `UNKNOWN_CLIENTS`.

In the access proxy settings, if `empty-cert-action` is set to `accept-unmanageable`, then only case 1 and 2 would go through the proxy policy. Case 3 would be denied, and a replacement message page would appear.

<!-- page 1633 -->

**To configure ZTNA policy access control of unmanageable devices:**

**1.** Configure the client certificate actions:

```
config firewall vip
    edit “ztna_server”
        set client-cert enable
        set user-agent-detect enable
        set empty-cert-action accept
    next
end
```

**2.** Configure the proxy policy with the ZTNA EMS tag to control device access:

```
config firewall proxy-policy
    edit 1
        set proxy access-proxy
        set access-proxy "ztna_server"
        set srcintf "port2"
        set srcaddr "all"
        set dstaddr "all"
        set ztna-ems-tag "EMS_ALL_UNMANAGEABLE_CLIENTS"
    next
end
```

### Configuring dynamic address local tags

Like other security posture tags,`EMS_ALL_UNMANAGEABLE_CLIENTS` and `EMS_ALL_UNKNOWN_CLIENTS` are dynamic addresses on the FortiGate. The following diagnostic commands can be used to view local tag information:

- `diagnose firewall dynamic address`: a list of unmanageable and unknown clients’ IP addresses associated with the `EMS_ALL_MANAGEABLE_CLIENTS` and `EMS_ALL_UNKNOWN_CLIENTS` dynamic addresses, respectively, is displayed.

- `diagnose user-device-store device memory list`: when device detection is enabled on a FortiGate interface that has a layer 2 connection to unmanageable and unknown device clients, then a client’s device information is displayed.

**To verify the list of dynamic firewall addresses in the CLI:**

```
(vdom1) # diagnose firewall dynamic address
List all dynamic addresses:
IP dynamic addresses in VDOM vdom1(vfid: 1):
...
CMDB name: EMS_ALL_UNMANAGEABLE_CLIENTS
EMS_ALL_UNMANAGEABLE_CLIENTS: ID(101)
        ADDR(10.1.100.22)
Total IP dynamic range blocks: 1.
Total IP dynamic addresses: 1.
CMDB name: EMS_ALL_UNKNOWN_CLIENTS
EMS_ALL_UNKNOWN_CLIENTS: ID(154)
Total IP dynamic range blocks: 0.
Total IP dynamic addresses: 0.
...
```

<!-- page 1634 -->
**To verify the client device information in the CLI:**

```
(vdom1) # diagnose user-device-store device memory list
Record #1:
         ...
        device_info
                ...
                'is_online' = 'true'
                'is_ems_registered' = 'false'
                'active_start_time' = '1668811449'
                'is_fortiguard_src' = 'false'
                'tags' = 'EMS_ALL_UNMANAGEABLE_CLIENTS'
                ...
        interface_info
        ...
```

**To view the local tag information in the GUI:**

**1.** Go to *Policy & Objects > ZTNA* and select the *Security Posture Tag* tab.

**2.** Hover over a tag to view the tooltip, which displays matched endpoints and resolved addresses.

**To apply a local tag in a full ZTNA policy:**

**1.** Go to *Policy & Objects > Proxy Policy*. **2.** Click *Create New*, or select and edit an existing entry. **3.** In the *Security Posture Tag* field, click the *+* to add tags. The local tags appear in the *IP* section. **4.** Configure the other settings as needed.

<!-- page 1635 -->

**5.** Click *OK*.

Local tag information is also available in the following GUI widgets and pages:

- *Dashboard > FortiClient* widget

- *Security Fabric > Asset Identity Center* page

### Viewing ZTNA traffic logs

ZTNA traffic logs include the following fields related to unmanageable and unknown devices.

<!-- page 1636 -->

- Client connection status with EMS server with possible values of unknown, offline, or online:

- CLI = `emsconnection`

- GUI = *EMS Connection*

- Device manageability status with possible values of unknown, manageable, or unmanageable:

- CLI = `clientdevicemanageable`

- GUI = *Client Device Manageable*

The device manageability status can have one of the following values:

- Unknown: traffic from a client with an unknown TLS fingerprint and where the user agent information is not available for learning.

- Manageable: traffic from a non-mobile device (platform or operating system), with a known TLS fingerprint, or where the user agent information is available for learning.

- Unmanageable: traffic from a mobile device with a known mobile TLS fingerprint or user agent information is available for learning.

**To view the ZTNA traffic logs in the CLI:**

```
  (vdom1)# execute log filter category 0
  (vdom1)# execute log filter field subtype ztna
  (vdom1)# execute log display
  1: date=2022-11-18 time=14:23:57 eventtime=1668810238188622828 tz="-0800" logid="0005000024"
  type="traffic" subtype="ztna" level="notice" vd="vdom1" srcip=10.1.100.22 srcport=41400
  srcintf="port2" srcintfrole="undefined" dstcountry="Reserved" srccountry="Reserved"
  dstip=172.16.200.207 dstport=443 dstintf="port1" dstintfrole="undefined" sessionid=12147
  service="HTTPS" proxyapptype="http" proto=6 action="accept" policyid=1 policytype="proxy-policy"
  poluuid="03a79dd2-6775-51ed-19a0-444a0314f1a0" policyname="ztna_rule_mobile" duration=0
  gatewayid=1 vip="ztna_server" accessproxy="ztna_server" clientdeviceid="pf-mobile;os-unknown;app-
  safari" clientdevicemanageable="unmanageable" clientdevicetags="EMS_ALL_UNMANAGEABLE_CLIENTS"
  emsconnection="unknown" wanin=1884 rcvdbyte=1884 wanout=833 lanin=960 sentbyte=960 lanout=3046
  fctuid="pf-mobile;os-unknown;app-safari" appcat="unscanned"
  3: date=2022-11-18 time=14:23:52 eventtime=1668810232937847134 tz="-0800" logid="0005000024"
  type="traffic" subtype="ztna" level="notice" vd="vdom1" srcip=10.1.100.22 srcport=46392
  srcintf="port2" srcintfrole="undefined" dstcountry="Reserved" srccountry="Reserved"
  dstip=172.16.200.209 dstport=443 dstintf="port1" dstintfrole="undefined" sessionid=12144
  service="HTTPS" proxyapptype="http" proto=6 action="accept" policyid=2 policytype="proxy-policy"
  poluuid="141b7db8-6785-51ed-32a5-58d696e60e2d" duration=0 gatewayid=1 vip="ztna_server2"
  accessproxy="ztna_server2" clientdeviceid="pf-pc;os-unknown;app-curl"
  clientdevicemanageable="manageable" clientdevicetags="EMS_ALL_UNKNOWN_CLIENTS"
  emsconnection="unknown" wanin=1907 rcvdbyte=1907 wanout=699 lanin=861 sentbyte=861 lanout=3089
  fctuid="pf-pc;os-unknown;app-curl" appcat="unscanned"
  5: date=2022-11-18 time=14:23:42 eventtime=1668810222897968134 tz="-0800" logid="0005000024"
  type="traffic" subtype="ztna" level="notice" vd="vdom1" srcip=10.1.100.22 srcport=46390
  srcintf="port2" srcintfrole="undefined" dstcountry="Reserved" srccountry="Reserved"
  dstip=172.18.62.68 dstport=4443 dstintf="vdom1" dstintfrole="undefined" sessionid=12134
  service="tcp/4443" proxyapptype="http" proto=6 action="deny" policyid=0 policytype="proxy-policy"
  duration=0 vip="ztna_server2" accessproxy="ztna_server2" clientdevicemanageable="unknown"
msg="Denied: failed to match a proxy-policy" wanin=0 rcvdbyte=0 wanout=0 lanin=806 sentbyte=806
lanout=2661 appcat="unscanned" crscore=30 craction=131072 crlevel="high"
```

<!-- page 1637 -->
**To view the ZTNA traffic logs in the GUI:**

**1.** Go to *Log & Report > ZTNA Traffic*. **2.** Select an entry and click *Details*. **3.** Check the *Client Device Manageable* and *EMS Connection* fields.

## HTTP2 connection coalescing and concurrent multiplexing for ZTNA

HTTP2 connection coalescing and concurrent multiplexing allows multiple HTTP2 requests to share the same TLS connection when the destination IP is the same, and the host names are compatible in the certificate. In ZTNA scenarios, the FortiGate application gateway may accept multiple HTTP2 requests to the same ZTNA server destined to different virtual hosts on the same real server. These HTTP2 requests can share the same TLS connection between the FortiGate and the real server so that the handshake does not need to be performed multiple times for multiple connections.

In order for the FortiGate to match the SNI (Server Name Indication), this SNI value must appear under the SAN extension on the server certificate. Configuring the SNI value under the CN alone will not work.

**To configure the ZTNA access proxy:**

```
config firewall access-proxy
    edit <name>
        set svr-pool-multiplex {enable | disable}
        set svr-pool-ttl <integer>
        set svr-pool-server-max-request <integer>
    next
end
```

<!-- page 1638 -->
| `svr-pool-multiplex {enable \|` `disable}` | Enable/disable server pool multiplexing. When enabled, share the connected server in HTTP, HTTPS, and web portal API gateway. |
|---|---|
| `svr-pool-ttl <integer>` | Set the time-to-live in the server pool for idle connections to servers (in seconds, 0 - 2147483647, default = 15). |
| `svr-pool-server-max-request` `<integer>` | Set the maximum number of requests that servers in server pool handle before disconnecting (0 - 2147483647, default = 0). |

### Example

In this example, multiple clients submit requests in HTTP2. The requests hit the VIP address, and then FortiGate opens a session between itself (172.16.200.6) and the server (172.16.200.99). The coalescing occurs in this session as the multiple streams share the same TLS session to connect to the same destination server.

**To configure connection coalescing and concurrent multiplexing with ZTNA:**

**1.** Configure the VIP:

```
config firewall vip
    edit "vip-ztna"
        set type access-proxy
        set extip 10.1.100.223
        set extintf "port2"
        set server-type https
        set client-cert disable
        set h2-support enable
        set extport 443
        set ssl-certificate "Fortinet_SSL"
    next
end
```

**2.** Configure the ZTNA server and path mapping:

```
config firewall access-proxy
    edit "ztna"
        set vip "vip-ztna"
        set svr-pool-multiplex enable
        config api-gateway
            edit 1
                set url-map "/a"
                set virtual-host "a.ftnt.com"
                config realservers
                    edit 1
                        set ip 172.16.200.99
                    next
                end
            next
            edit 2
                set url-map "/b"
                set virtual-host "b.ftnt.com"
                config realservers
                    edit 1
                        set ip 172.16.200.99
                    next
                end
            next
        end
    next
end
```

<!-- page 1639 -->
**3.** Configure the ZTNA policy:

```
config firewall proxy-policy
    edit 3
        set proxy access-proxy
        set access-proxy "ztna"
        set srcintf "port2"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set logtraffic all
        set utm-status enable
        set ssl-ssh-profile "deep-inspection-clone"
        set av-profile "av"
    next
end
```

**4.** Get the clients to access a.ftnt.com and b.ftnt.com. The clients share access with the same real server and certificate (CN=*.ftnt.com). The FortiGate shares the first TLS connection with second TLS connection. **5.** Verify the sniffer packet capture on the FortiGate server side. There is one client hello.

<!-- page 1640 -->

**6.** Disable server pool multiplexing:

```
config firewall access-proxy
    edit "ztna"
        set vip "vip-ztna"
        set svr-pool-multiplex disable
    next
end
```

**7.** Verify the sniffer packet capture. This time, the FortiGate does not coalesce the TLS connection, so there are two client hellos.

## Fabric integration with FortiGSLB

Fabric integration between the FortiGate and FortiGSLB allows a FortiGate to publish custom host and domain names directly to FortiGSLB. This enables external IPs on VIPs used in ZTNA server objects to be published with the host and domain names directly to FortiGSLB, where its DNS service can provide nameserver lookups for the FQDNs.

In a basic use case, the hostname, domain name, and external IP of a ZTNA server can be published, and any subsequent updates to the address are immediately pushed to FortiGSLB.

In more advanced setup, an FQDN may map to different external IPs, which can be load balanced by FortiGSLB.

<!-- page 1641 -->

In addition, FortiGSLB can perform health checks on the external IPs, and then return the link with the better metrics. See How to add FortiGate SD-WAN Inbound Load Balancing to FortiGSLB in the FortiGSLB Handbook for more information.

This feature requires a valid FortiGSLB account contract (FGCS). If no valid FGCS contract is found, the CLI will return a warning message during configurations:

```
No license detected for FortiGSLB.
GSLB configuration and statistics will not be reported unless the account is
licensed.
```

**To enable VIP and ZTNA server integration with the FortiGSLB Cloud service:**

```
config system global
    set fortigslb-integration {enable | disable}
end
```

**To configure the FortiGSLB setting in the VIP:**

```
config firewall vip
    edit <name>
        set one-click-gslb-server {enable | disable}
        set gslb-hostname <string>
        set gslb-domain-name <string>
        config gslb-public-ips
            edit <id>
                set ip <IP_address>
            next
        end
    next
end
```

| `one-click-gslb-server` `{enable \| disable}` | Enable/disable integration with FortiGSLB. |
|---|---|
| `gslb-hostname <string>` | Enter the hostname portion of the FQDN that will be used within the configured FortiGSLB domain. |
| `gslb-domain-name <string>` | Enter the domain name of the FQDN that will be used within the configured FortiGSLB domain. |
| `ip <IP_address>` | Enter the custom publicly accessible IP address that overrides the external IP address (`extip`). This setting is optional. |

<!-- page 1642 -->

### Example

In this example, a FortiGate has three WAN interfaces, each configured with different VIPs that are used in ZTNA server objects that point to the same real server. These VIPs are configured with the same GSLB hostname and domain name. As a result, the hostname and domain name are mapped to three different addresses and sent to FortiGSLB. FortiGSLB’s default setting will perform load balancing and respond to DNS queries by returning the addresses in a round-robin fashion.

**To configure FortiGSLB integration:**

**1.** Enable integration with FortiGSLB in the global settings:

```
config system global
    set fortigslb-integration enable
end
```

**2.** Enable integration with FortiGSLB on each firewall VIP:

```
config firewall vip
    edit "ztna_vip1"
        set type access-proxy
        set server-type https
        set extip 172.18.62.66
        set extintf "port2"
        set one-click-gslb-server enable
        set gslb-hostname "qa.test"
        set gslb-domain-name "wangd.com"
        set extport 4443
        set ssl-certificate "default.test.com"
    next
    edit "ztna_vip2"
        set type access-proxy
        set server-type https
        set extip 172.18.62.67
        set extintf "port3"
        set one-click-gslb-server enable
        set gslb-hostname "qa.test"
        set gslb-domain-name "wangd.com"
        set extport 4443
        set ssl-certificate "default.test.com"
    next
    edit "ztna_vip3"
        set type access-proxy
        set server-type https
        set extip 172.18.62.68
        set extintf "port4"
        set one-click-gslb-server enable
        set gslb-hostname "qa.test"
        set gslb-domain-name "wangd.com"
        config gslb-public-ips
            edit 1
                set ip 172.18.62.69
            next
        end
        set extport 4443
        set ssl-certificate "default.test.com"
    next
end
```

<!-- page 1643 -->
**3.** Enable debugs:

```
# diagnose debug application cloudapid -1
# diagnose debug enable
```

A successful connection will produce output similar to the following:

```
<4234> 10 cloudapi_curl_debug()-19: CURL HEADER OUT: POST /api/v1.0/one-click-glb-
fgt/modifyconfig HTTP/2
Host: 1clickfgt.fortigslb-cloud.com
Accept: application/json
Content-Type: application/json
Content-Length: 553
<4234> 10 cloudapi_curl_debug()-19: CURL DATA OUT: {"members":[{"vdom_name":"vdom1","name_
key":"ztna_vip1","type":"ztna","ip_list":
["172.18.62.66"],"host":"qa.test","domain":"wangd.com"},{"vdom_name":"vdom1","name_key":"ztna_
vip2","type":"ztna","ip_list":["172.18.62.67"],"host":"qa.test","domain":"wangd.com"},{"vdom_
name":"vdom1","name_key":"ztna_vip3","type":"ztna","ip_list":
["172.18.62.69”],"host":"qa.test","domain":"wangd.com"}],"ha_cluster":
[{"sn":"FG181FTK22902632","host_name":"FGT1801F-ZTNA"},{"sn":"FG181FTK22902625","host_
name":"FGT1801F-ZTNA"}],"timestamp":"2023-11-23 00:28:43"}
```

### Verification

Upon successfully passing the hostname, domain name, and IP address mappings to FortiGSLB, clients that are using FortiGSLB’s DNS for DNS resolution can now get responses to their queries. Results on consecutive queries return the IP addresses in a round-robin fashion.

**First query:**

```
fosqa@ztna-client4:~/ztna_pytest$ dig @15.197.150.26 qa.test.wangd.com
; <<>> DiG 9.16.1-Ubuntu <<>> @15.197.150.26 qa.test.wangd.com
; (1 server found)
;; global options: +cmd
;; Got answer:
;; ->>HEADER<<- opcode: QUERY, status: NOERROR, id: 33860
;; flags: qr aa rd; QUERY: 1, ANSWER: 1, AUTHORITY: 1, ADDITIONAL: 2
;; WARNING: recursion requested but not available
;; OPT PSEUDOSECTION:
; EDNS: version: 0, flags:; udp: 4096
;; QUESTION SECTION:
;qa.test.wangd.com.
                                IN
                                        A
;; ANSWER SECTION:
qa.test.wangd.com.
                        5
                                IN
                                        A
                                                172.18.62.66
;; AUTHORITY SECTION:
wangd.com.
                        86400
                                IN
                                        NS
                                                defaultprimary.wangd.com.
;; ADDITIONAL SECTION:
defaultprimary.wangd.com. 86400 IN
                                        A
                                                15.197.150.26
;; Query time: 15 msec
;; SERVER: 15.197.150.26#53(15.197.150.26)
;; WHEN: Thu Nov 16 10:56:23 PST 2023
;; MSG SIZE
             rcvd: 107
```

<!-- page 1644 -->
**Second query:**

```
fosqa@ztna-client4:~/ztna_pytest$ dig @15.197.150.26 qa.test.wangd.com
; <<>> DiG 9.16.1-Ubuntu <<>> @15.197.150.26 qa.test.wangd.com
…
;; QUESTION SECTION:
;qa.test.wangd.com.
                                IN
                                        A
;; ANSWER SECTION:
qa.test.wangd.com.
                        5
                                IN
                                        A
                                                172.18.62.69
…
```

**Third query:**

```
fosqa@ztna-client4:~/ztna_pytest$ dig @15.197.150.26 qa.test.wangd.com
; <<>> DiG 9.16.1-Ubuntu <<>> @15.197.150.26 qa.test.wangd.com
…
;; QUESTION SECTION:
;qa.test.wangd.com.
                                IN
                                        A
;; ANSWER SECTION:
qa.test.wangd.com.
                        5
                                IN
                                        A
                                                172.18.62.67
…
```

<!-- page 1645 -->
## ZTNA agentless web-based application access

A ZTNA web portal is available to provide end-user access to applications without FortiClient or client certificate checks. The ZTNA portal handles authentication and authorization of traffic destined for the protected resources. It is implemented entirely in WAD.

When end-users connect to the ZTNA web portal, they are directed to a login page:

Once logged in, end-users can access bookmarks defined by the administrator:

<!-- page 1646 -->

For web applications, the client must resolve the FQDN to the ZTNA portal VIP. In addition, when accessing the web application, end users are presented with the certificate configured on the ZTNA portal VIP instead of the certificate on the end web server. Hence, the certificate requires the correct Subject Alternate Name(s) to avoid browser certificate errors.

### CLI syntax

Configure an access-proxy type of VIP. Disable `client-cert` so that it is not checked when an agentless client connects.

```
config firewall vip
    edit <name>
        set type access-proxy
        set server-type https
        set extip <ip address>
        set extintf <interface>
        set client-cert disable
        set extport <port>
        set ssl-certificate <certificate>
    next
end
```

Configure an access-proxy virtual host. End-users will connect to this destination to access the ZTNA web portal. Disable `client-cert` for this virtual host.

```
config firewall access-proxy-virtual-host
    edit "ztna-web-portal-fqdn"
        set host < web portal host name or ip >
        set client-cert disable
    next
end
```

Configure an authentication scheme. Then configure an authentication rule with `ztna-portal`.

```
config authentication rule
    edit <rule>
        set protocol ztna-portal
        set active-auth-method < auth scheme >
    next
end
```

Configure the ZTNA web portal:

```
config ztna web-portal
    edit <name>
        set vip <vip name>
        set host <virtual host name>
        set auth-portal {enable | disable}
        set vip6 <virtual IPv6 name>
        set auth-rule <rule>
    next
end
```

<!-- page 1647 -->
| **Command** | **Description** |
|---|---|
| `vip <vip name>` | The access-proxy VIP associated with this portal. |
| `host <virtual host name>` | The access-proxy virtual host object and FQDN defined for accessing this portal. This virtual host object should not conflict with other virtual host objects used in TCP forwarding and HTTP web services or with the SAML SP host. |
| `auth-portal {enable \|` `disable}` | Enable/disable the authentication portal. |
| `vip6 <virtual IPv6 name>` | The access-proxy VIP6 associated with the ZTNA server and applications that this portal is allowing. |

Create the web portal bookmarks:

```
config ztna web-portal-bookmark
    edit <name>
        set users <users>
        set groups <groups>
            config bookmarks
               edit <name>
               set apptype {ftp | rdp | sftp | smb | ssh | telnet | vnc | web}
               set url <string>
                set host <name or IP>
                set description <description>
                set port <remote port>
                set sso {enable | disable}
            next
       end
    next
end
```

| **Command** | **Description** |
|---|---|
| `users <users>` | The user(s) allowed to access the web-portal. |
| `groups <groups>` | The group(s) allowed to access the web-portal. |
| `apptype {ftp \| rdp \| sftp \|` `smb \| ssh \| telnet \|` `vnc \| web}` | Supported types of bookmarks: ftp, rdp, sftp, smb, ssh, telnet, vnc, web. |
| `url <url>` | For different types of applications, the URL used to define the destination. |
| `host <name or ip>` | For different types of applications, the host name or IP used to define the destination. |
| `port <remote port>` | Where applicable, define the port for the service. |
| `sso {enable \| disable}` | Enable/disable the SSO user login and credentials to connect to the application, where applicable. |

<!-- page 1648 -->

Not all options are listed. Some options are available only for certain types of applications.

Configure your proxy-policy to map to your web-portal.

```
config firewall proxy-policy
    edit <id>
        set proxy ztna-proxy
        set active-auth-method <authentication rule>
        set ztna-proxy <web-portal>
        …
    next
end
```

### Example

This example demonstrates connecting to a ZTNA web portal to gain access to protected resources. Authentication is performed with LDAP.

**Prerequisites:**

- The Client can resolve:

- The hostname web-portal.ztnademo.com to the VIP address 10.0.3.20

- The server s1.ztnademo.com to the VIP address 10.0.3.20

- The server s2.ztnademo.com to the VIP address 10.0.3.20

- The FortiGate resolves:

- s1.ztnademo.com to the real server IP of 10.88.0.7

- s2.ztnademo.com to the real server IP of 10.88.0.3

- The FortiGate has an LDAP connection and user group already created.

<!-- page 1649 -->

**To configure from the CLI:**

**1.** Configure a firewall VIP with external IP 10.0.3.20:

```
config firewall vip
    edit "ZTNA-web-proxy"
        set type access-proxy
        set server-type https
        set extip 10.0.3.20
        set extintf "port3"
        set client-cert disable
        set extport 443
        set ssl-certificate "ztna-wildcard"
    next
end
```

**2.** Configure an access-proxy virtual host: The configuration here defines the virtual host used to access the ZTNA web portal, as well as the server certificate for the portal. It overrides the settings in the VIP. Ensure that `client-cert` is disabled.

```
config firewall access-proxy-virtual-host
    edit "ztna-web-portal-fqdn"
        set host "web-portal.ztnademo.com"
        set client-cert disable
    next
end
```

**3.** Configure the authentication scheme and rule:

```
config authentication scheme
    edit "ztna-web-portal-ldap"
        set method basic
        set user-database "LDAP-fortiad"
    next
end
config authentication rule
    edit "ztna-web-portal-rule"
        set protocol ztna-portal
        set ip-based disable
        set active-auth-method "ztna-web-portal-ldap"
        set web-auth-cookie enable
    next
end
```

**4.** Configure the ZTNA web-portal: Map the portal to the VIP, virtual host, and authentication rule that were previously created.

```
config ztna web-portal
    edit "ztna-web-portal-ldap"
        set vip "ZTNA-web-proxy"
        set host "ztna-web-portal-fqdn"
        set auth-rule "ztna-web-portal-rule"
    next
end
```

<!-- page 1650 -->
**5.** Create web-portal bookmarks that will point to your internal resources: The `groups` setting defines the user group allowed access to the portal.

```
config ztna web-portal-bookmark
    edit "bookmark"
        set groups "LDAP-Remote-Allowed-Group"
        config bookmarks
            edit "Webserver"
                set url "https://s2.ztnademo.com:9043"
            next
            edit "Server-S1-Web"
                set sso enable
                set url "https://s1.ztnademo.com"
            next
            edit "Server-S1-SSh"
                set apptype ssh
                set sso enabled
                set host "10.88.0.7"
                set logon-user "admin"
                set logon-password <password>
            next
            edit "FortiGate-Internal-SSH"
                set apptype ssh
                set host "10.88.0.254"
            next
            edit "RDP"
                set apptype rdp
                set host "10.88.0.1"
                set port 3389
            next
        end
    next
end
```

**6.** Create a full ZTNA policy (`proxy-policy`) to allow access to the new VIP:

```
config firewall proxy-policy
    edit 0
        set name "ZTNA-web-portal"
        set proxy ztna-proxy
        set ztna-proxy "ztna-web-portal-ldap"
        set srcintf "any"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set logtraffic all
    next
end
```

<!-- page 1651 -->
**Verification:**

**1.** On the Client 10.0.3.2, access the portal on https://web-portal.ztnademo.com. **2.** When prompted, enter the LDAP user credentials. **3.** Once logged into the ZTNA Portal, choose the application bookmark to connect to.

**4.** Click *Webserver* to access *s2.ztnademo.com*. A new tab opens up to the web page. **5.** Check the certificate to confirm it is signed by the CA certificate used in the VIP configurations.

**6.** On the FortiGate, go to *Log & Report > ZTNA Traffic* to view the latest traffic log. Alternatively, use these commands to view the logs from CLI:

```
# execute log filter field subtype ztna
# execute log display
32 logs found.
10 logs returned.
1: date=2024-12-03 time=13:04:33 eventtime=1733259873399494172 tz="-0800" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=1629
srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.0.3.20
dstport=443 dstintf="port2" dstintfrole="dmz" sessionid=6761 srcuuid="b458a65a-f759-51ea-d7df-
ef2e750026d1" service="HTTPS" proxyapptype="ztna-proxy" proto=6 action="accept" policyid=2
policytype="proxy-policy" poluuid="b93f2588-b125-51ef-47b1-85fc99ba0ab1" policyname="ZTNA-web-
portal" trandisp="dnat" tranip=10.88.0.3 tranport=9043 appcat="unscanned" duration=421
gatewayid=1 vip="ZTNA-web-proxy" clientdevicemanageable="unknown" clientcert="no" wanin=303011
rcvdbyte=303011 wanout=5460 lanin=3202 sentbyte=3202 lanout=306669
```

<!-- page 1652 -->
**7.** On the ZTNA Portal, connect to RDP. When prompted enter the credentials. **8.** Once successfully connected, users can press F8 for additional controls.

**9.** Review the logs:

```
# execute log filter field subtype ztna
# execute log display
35 logs found.
10 logs returned.
1: date=2024-12-03 time=16:24:50 eventtime=1733271890886450548 tz="-0800" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=2540
srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.0.3.20
dstport=443 dstintf="port2" dstintfrole="dmz" sessionid=8146 srcuuid="b458a65a-f759-51ea-d7df-
ef2e750026d1" service="HTTPS" proxyapptype="ztna-proxy" proto=6 action="accept" policyid=2
policytype="proxy-policy" poluuid="b93f2588-b125-51ef-47b1-85fc99ba0ab1" policyname="ZTNA-web-
portal" trandisp="dnat" tranip=10.88.0.1 tranport=3389 appcat="unscanned" duration=0
gatewayid=1 vip="ZTNA-web-proxy" clientdevicemanageable="unknown" clientcert="no" wanin=0
rcvdbyte=0 wanout=0 lanin=3242 sentbyte=3242 lanout=1726
```

<!-- page 1653 -->
**Additional troubleshooting and debugs:**

If an issue occurs, you can troubleshoot by running these commands:

```
# diagnose wad debug enable category all
# diagnose wad debug enable level verbose
# diagnose debug enable
```

A working connection will output the debugs indicating the web-portal matched the proper gateway. Then accessing the bookmark will output debugs for matching the bookmark.

```
GET /XX/YY/ZZ/webservice?bmgroup=bookmark&bmname=Webserver&cookie=9DC408DF3F32C8805385A1204DED7F81
HTTP/1.1
Host: s2.ztnademo.com
upgrade-insecure-requests: 1
user-agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko)
Chrome/131.0.0.0 Safari/537.36
accept:
text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,a
pplication/signed-exchange;v=b3;q=0.7
sec-fetch-site: same-site
sec-fetch-mode: navigate
sec-fetch-user: ?1
sec-fetch-dest: document
sec-ch-ua: "Google Chrome";v="131", "Chromium";v="131", "Not_A Brand";v="24"
sec-ch-ua-mobile: ?0
sec-ch-ua-platform: "Windows"
referer: https://web-portal.ztnademo.com/
accept-encoding: gzip, deflate, br, zstd
accept-language: en-US,en;q=0.9
cookie: ZTPORTAL-EP-w8ICkTaqA8_EMoSCNDe_gyTAXEUw=430AAAAAAIAAAAAAAAAKF1h1WrrQAbAnodk0tYbtu1vnZZ-
qlaOhL_y-UZIXxPCwqIplM3ujQ==DAAAAFB0iNTviC6zS6nUx9VNZ3yWCbkG
priority: u=0, i
[V][p:3472][s:6905][r:815] wad_http_marker_uri
                                                            :1533
                                                                   path=/XX/YY/ZZ/webservice
len=20
[V][p:3472][s:6905][r:815] wad_http_parse_host
                                                            :1911
                                                                   host_len=15
[I][p:3472][s:6905][r:815] wad_http_parse_host
                                                            :1948
                                                                   host=[15]s2.ztnademo.com
[I][p:3472][s:6905][r:815] wad_http_str_canonicalize
                                                            :2468
                                                                   enc=0
path=/XX/YY/ZZ/webservice len=20 changes=0
[I][p:3472][s:6905][r:815] wad_http_str_canonicalize
                                                            :2470
                                                                   end=5
path=bmgroup=bookmark&bmname=Webserver&cookie=9DC408DF3F32C8805385A1204DED7F81 len=
73 changes=0
[V][p:3472][s:6905][r:815] wad_http_normalize_uri
                                                            :2643
                                                                   host_len=15 path_len=20 query_
len=73
[I][p:3472][s:6905][r:815] wad_http_req_detect_special
                                                            :14025 captive_portal detected:
false, preflight=(null)
[I][p:3472][s:6905][r:815] wad_vs_proxy_match_gwy
                                                            :4534
                                                                   16059:ZTNA-web-proxy: matching
gwy with vhost(_def_virtual_host_)
[V][p:3472][s:6905][r:815] wad_vs_proxy_match_vhost
                                                            :4653
                                                                   16059:ZTNA-web-proxy: matching
vhost by: s2.ztnademo.com
[V][p:3472][s:6905][r:815] wad_vs_proxy_match_vhost
                                                            :4656
                                                                   16059:ZTNA-web-proxy: no host
matched.
[V][p:3472][s:6905][r:815] wad_vs_web_portal_cookie_lookup
                                                            :8784
                                                                   decode cookie_
str=9DC408DF3F32C8805385A1204DED7F81 as cookie_val=1870837449, vd_id=0, vs_
id=16059, gwy_id=1
[I][p:3472][s:6905][r:815] wad_vs_proxy_match_gwy
                                                            :4578
                                                                   16059:ZTNA-web-proxy: Matched
gwy(1) type(ztna-portal) via cookie in query 0x7fdeabcd2448
.
…
[I][p:3472][s:6905][r:815] wad_ztna_portal_match_user
                                                            :79
                                                                   matched cached grp:LDAP-
Remote-Allowed-Group
…
[V][p:3472][s:6905][r:815] wad_http_req_exec_act
                                                            :13264 response is ready!
[V][p:3472][s:6905][r:815] wad_http_msg_start_setup_proc
                                                            :2280
                                                                   msg(0x7fdeaa161048) proc-setup
started from: req_resp_ready.
[V][p:3472][s:6905][r:815] wad_http_def_proc_msg_plan
                                                            :2242
                                                                   msg(0x7fdeaa161048) setting up
processor(req_resp_ready)
[V][p:3472][s:6905][r:815] wad_http_msg_start_setup_proc
                                                            :2280
                                                                   msg(0x7fdeaa4f4cf0) proc-setup
started from: resp_forward.
[V][p:3472][s:6905][r:815] wad_http_def_proc_msg_plan
                                                            :2242
                                                                   msg(0x7fdeaa4f4cf0) setting up
processor(resp_forward)
[I][p:3472][s:6905][r:815] wad_dump_fwd_http_resp
                                                            :3040
                                                                   hreq=0x7fdeaa161048 Forward
response from Internal:
HTTP/1.1 303 See Other
X-Content-Type-Options: nosniff
X-Frame-Options: SAMEORIGIN
X-XSS-Protection: 1; mode=block
Strict-Transport-Security: max-age=31536000
Content-Security-Policy: frame-ancestors 'self'; object-src 'self'; script-src 'self' https:
'unsafe-eval' 'unsafe-inline' blob:;
Connection: close
Content-Type: text/html
Cache-Control: no-cache
Location: https://s2.ztnademo.com:443
Content-Length: 133
Set-Cookie: ZTNAWebPortal=9DC408DC3F32C8805385A1204DED7F81; Max-Age=3600; Path=/; HTTPOnly; Secure
Set-Cookie: ZTNAWEB=bmgroup=bookmark&bmname=Webserver; Path=/; HTTPOnly; Secure
```

<!-- page 1654 -->
## ZTNA domain matching

A domain filter can be used within ZTNA real server object definitions in the absence of an address, or when you need to match multiple servers in a domain that are not defined in an address or address group. Domain matching is helpful when used with TCP forwarding, where the destinations are configured on the FortiClient but they are not individually configured on the FortiGate ZTNA server configurations. When using domain matching, the destination must be resolvable by the FortiGate.

```
config firewall access-proxy
    edit <name>
        config api-gateway
            edit <ID>
                config realservers
                    edit 1
                        set domain <domain>
                    next
                end
            next
        end
    next
end
```

<!-- page 1655 -->
Where `<domain>` can be a substring of the actual domain. For example, `st.com` will match `test.com` or `first.com`, but will not match `trait.com`.

### Example 1: Wildcard domain match ztnademo.com

In this example, several TCP forwarding entries have been added on the EMS server and pushed to the FortiClient endpoint:

- finserver.ztnademo.com

- web1.ztnademo.com

- web2.ztnademo.com

<!-- page 1656 -->

All 3 servers are resolvable on the FortiGate.

On the ZTNA real server definition on the FortiGate, a wildcard domain filter is used to match everything under `ztnademo.com`. No address object is defined.

```
config firewall access-proxy
    edit "ZTNA-server"
        set vip "ZTNA-server"
        config api-gateway
            edit 1
                set url-map "/tcp"
                set service tcp-forwarding
                config realservers
                    edit 1
                        set domain "ztnademo.com"
                        set mappedport 9043
                    next
                end
            next
        end
    next
end
```

<!-- page 1657 -->
When accessing these servers from the remote endpoint, each of these can be accessed.

```
# execute log filter field subtype ztna
# execute log display
164 logs found.
10 logs returned.
1: date=2025-07-29 time=15:37:59 eventtime=1753828678973202823 tz="-0700" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=62031
srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.0.3.10
dstport=9043 dstintf="port2" dstintfrole="dmz" sessionid=15859 srcuuid="b458a65a-f759-51ea-d7df-
ef2e750026d1" service="tcp/9043" proxyapptype="ztna-proxy" proto=6 action="accept" policyid=17
policytype="policy" poluuid="8caee736-6cc5-51f0-837b-5bc10419a710" policyname="ZTNA-traffic"
trandisp="dnat" tranip=10.88.0.4 tranport=9043 appcat="unscanned" duration=87 gatewayid=1
vip="ZTNA-server" accessproxy="ZTNA-server" clientdevicemanageable="manageable" clientcert="yes"
wanin=303035 rcvdbyte=303035 wanout=2964 lanin=4943 sentbyte=4943 lanout=306164
2: date=2025-07-29 time=15:35:20 eventtime=1753828520045168898 tz="-0700" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=62016
srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.0.3.10
dstport=9043 dstintf="port2" dstintfrole="dmz" sessionid=15807 srcuuid="b458a65a-f759-51ea-d7df-
ef2e750026d1" service="tcp/9043" proxyapptype="ztna-proxy" proto=6 action="accept" policyid=17
policytype="policy" poluuid="8caee736-6cc5-51f0-837b-5bc10419a710" policyname="ZTNA-traffic"
trandisp="dnat" tranip=10.88.0.5 tranport=9043 appcat="unscanned" duration=21 gatewayid=1
vip="ZTNA-server" accessproxy="ZTNA-server" clientdevicemanageable="manageable" clientcert="yes"
wanin=31581 rcvdbyte=31581 wanout=3699 lanin=5683 sentbyte=5683 lanout=34710
3: date=2025-07-29 time=15:35:20 eventtime=1753828520046436756 tz="-0700" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=62019
srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.0.3.10
dstport=9043 dstintf="port2" dstintfrole="dmz" sessionid=15812 srcuuid="b458a65a-f759-51ea-d7df-
ef2e750026d1" service="tcp/9043" proxyapptype="ztna-proxy" proto=6 action="accept" policyid=17
policytype="policy" poluuid="8caee736-6cc5-51f0-837b-5bc10419a710" policyname="ZTNA-traffic"
trandisp="dnat" tranip=10.88.0.3 tranport=9043 appcat="unscanned" duration=6 gatewayid=1
vip="ZTNA-server" accessproxy="ZTNA-server" clientdevicemanageable="manageable" clientcert="yes"
wanin=302887 rcvdbyte=302887 wanout=2896 lanin=4875 sentbyte=4875 lanout=306016
```

<!-- page 1658 -->
### Example 2: Wildcard domain match server.ztnademo.com

In this example, the same servers are pushed to the FortiClient endpoint. However, a more specific domain filter is applied to only allow `*server.ztnademo.com`.

```
config firewall access-proxy
    edit "ZTNA-server"
        set vip "ZTNA-server"
        config api-gateway
            edit 1
                set url-map "/tcp"
                set service tcp-forwarding
                config realservers
                    edit 1
                        set domain "server.ztnademo.com"
                        set mappedport 9043
                    next
                end
            next
        end
    next
end
```

When accessing these servers, only `finserver.ztnademo.com` can be accessed. Other servers will return with an error.

<!-- page 1659 -->

```
# execute log filter field subtype ztna
# execute log display
189 logs found.
10 logs returned.
1: date=2025-07-29 time=15:46:20 eventtime=1753829180317849279 tz="-0700" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=62060
srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.0.3.10
dstport=9043 dstintf="port2" dstintfrole="dmz" sessionid=15987 srcuuid="b458a65a-f759-51ea-d7df-
ef2e750026d1" service="tcp/9043" proxyapptype="ztna-proxy" proto=6 action="accept" policyid=17
policytype="policy" poluuid="8caee736-6cc5-51f0-837b-5bc10419a710" policyname="ZTNA-traffic"
trandisp="dnat" tranip=10.88.0.5 tranport=9043 appcat="unscanned" duration=95 gatewayid=1
vip="ZTNA-server" accessproxy="ZTNA-server" clientdevicemanageable="manageable" clientcert="yes"
wanin=31581 rcvdbyte=31581 wanout=3624 lanin=5608 sentbyte=5608 lanout=34710
2: date=2025-07-29 time=15:45:56 eventtime=1753829155650041262 tz="-0700" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=62122
srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.0.3.10
dstport=9043 dstintf="root" dstintfrole="undefined" sessionid=16026 srcuuid="b458a65a-f759-51ea-
d7df-ef2e750026d1" service="tcp/9043" proxyapptype="http" proto=6 action="deny" policyid=17
policytype="policy" poluuid="8caee736-6cc5-51f0-837b-5bc10419a710" policyname="ZTNA-traffic"
trandisp="dnat" tranip=10.0.3.10 tranport=9043 appcat="unscanned" duration=0 vip="ZTNA-server"
accessproxy="ZTNA-server" clientdevicemanageable="manageable" clientcert="yes" msg="Traffic denied
because failed to find a server: reason: Cannot find the real server in the API gateway.,
hostname: 10.0.3.10" wanin=0 rcvdbyte=0 wanout=0 lanin=1963 sentbyte=1963 lanout=3014 crscore=30
craction=131072 crlevel="high"
```

<!-- page 1660 -->
### Example 3: Domain match precedence

In this example, an address group is specified in the real server definition, which includes all three server’s FQDN. A domain filter is configured to only filter on `web`.

```
config firewall addrgrp
    edit "ztnademo-group"
        set member "web1.ztnademo.com" "web2.ztnademo.com" "finserver.ztnademo.com"
    next
end
config firewall access-proxy
    edit "ZTNA-server"
        set vip "ZTNA-server"
        config api-gateway
            edit 1
                set url-map "/tcp"
                set service tcp-forwarding
                config realservers
                    edit 1
                        set address "ztnademo-group"
                        set domain "web"
                        set mappedport 9043
                    next
                end
            next
        end
    next
end
```

When accessing `web1.ztnademo.com` or `web2.ztnademo.com`, wad debug shows that domain matching takes precedence over address matching:

```
# diagnose wad debug enable category all
Debug messages will be on for 30 minutes.
# diagnose wad debug enable level verbose
Debug messages will be on for 30 minutes.
# diagnose debug enable
GET /tcp?address=web1.ztnademo.com&port=9043&tls=0 HTTP/1.1
Host: 10.0.3.10:9043
User-Agent: Forticlient
Accept: */*
Authorization:
Connection: Upgrade
Cookie:
Upgrade: tcp-forwarding/1.0
X-Fos-Auth:
…
[I][p:2195][s:1334][r:10] wad_vs_gwy_tcp_dst_ovrd
                                                           :3392
                                                                  16363:ZTNA-server:1: req
(0x7f4122a79048) found real server by matching domain(web).
[W][p:2195][s:1334][r:10] wad_vs_proxy_dns_resolve
                                                           :3280
                                                                  req(0x7f4122a79048) vs DNS
request name=web1.ztnademo.com len=17 type/pref=0/0
[I][p:2195][s:1334][r:10] __wad_dns_send_query
                                                           :863
                                                                  0:0: sending DNS request for
remote peer web1.ztnademo.com id=0 IPv4
…
[I][p:2195][s:1334][r:10] wad_vs_proxy_dns_request_done
                                                           :3229
                                                                  req(0x7f4122a79048) vs DNS
resolved: 10.88.0.3
…
The following debug indicates DNS was able to resolve the requested destination, and domain
matching was successful. Address matching was not attempted.
[I][p:2195][s:1334][r:10] wad_http_req_exec_on_vs_dns_ready :12216 req(0x7f4122a79048) vs DNS
ready: dns_resolved(1), domain_matched(1), addr_matched(0)
[V][p:2195][s:1334][r:10] wad_get_dst_intf_idx2
                                                           :174
                                                                  Matched route cache.local=0,
oif=4
[V][p:2195][s:1334][r:10] wad_http_req_get_dst_intf
                                                           :11982 vd=0 dst=10.88.0.3 ifidx=4
On the other hand, when accessing finserver.ztnademo.com, domain matching is unsuccessful, but
address matching was successful.
GET /tcp?address=finserver.ztnademo.com&port=9043&tls=0 HTTP/1.1
Host: 10.0.3.10:9043
User-Agent: Forticlient
Accept: */*
Authorization:
Connection: Upgrade
Cookie:
Upgrade: tcp-forwarding/1.0
X-Fos-Auth:
…
[I][p:2195][s:1347][r:11] wad_http_req_exec_on_vs_dns_ready :12216 req(0x7f4122a79048) vs DNS
ready: dns_resolved(1), domain_matched(0), addr_matched(1)
[V][p:2195][s:1347][r:11] wad_get_dst_intf_idx2
                                                           :174
                                                                  Matched route cache.local=0,
oif=4
[V][p:2195][s:1347][r:11] wad_http_req_get_dst_intf
                                                           :11982 vd=0 dst=10.88.0.5 ifidx=4
```

<!-- page 1661 -->
