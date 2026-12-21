---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Zero Trust Network Access"
title: "ZTNA advanced configurations"
pages: [1893, 1938]
---

# ZTNA advanced configurations

<!-- page 1893 -->

This section includes the following ZTNA advanced configurations:

- Access control of unmanageable and unknown devices on page 1893

- HTTP2 connection coalescing and concurrent multiplexing for ZTNA on page 1899

- Fabric integration with FortiGSLB on page 1903

- ZTNA agentless web-based application access on page 1907

- ZTNA domain matching on page 1919

- ZTNA service connector on page 1925

- ZTNA connector - reverse gateway and forwarder on page 1932

- ZTNA reverse-connector relay-chain auto-registration on page 1934

## Access control of unmanageable and unknown devices

The ZTNA application gateway can determine whether a client device that does not have FortiClient installed is a mobile device that is considered unmanageable, or is a non-mobile device that is considered unknown. The ZTNA application gateway tags the device as either `EMS_ALL_UNMANAGEABLE_CLIENTS` or `EMS_ALL_UNKNOWN_` `CLIENTS` respectively. The FortiGate WAD process achieves this by either matching device TLS fingerprints against a library or learning information from the HTTP User-Agent header if the `set user-agent-detect` setting is enabled.

### Configuring the ZTNA access proxy and proxy policy

The `EMS_ALL_UNMANAGEABLE_CLIENTS` and `EMS_ALL_UNKNOWN_CLIENTS` tags allow for ZTNA access control of unmanageable and unknown devices using a proxy policy. The `accept-unmanageable` option for the `empty-cert-action` setting allows unmanageable clients to continue ZTNA proxy rule processing.

<!-- page 1894 -->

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

| **Command** | **Description** |
|---|---|
| `type access-proxy` | Configure an access proxy. |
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

| **Command** | **Description** |
|---|---|
| `ztna-ems-tag {EMS_ALL_` `UNMANAGEABLE_CLIENTS \|` `EMS_ALL_UNKNOWN_` `CLIENTS}` | Set the EMS tag names: • `EMS_ALL_UNMANAGEABLE_CLIENTS`: match any device that is unmanageable. • `EMS_ALL_UNKNOWN_CLIENTS`: match any device that is not recognized. |

Consider the following use cases.

- Case 1: if a client device sends a TLS client hello in a mobile pattern, then WAD will try to match its TLS fingerprint with a WAD original library and mark it with an `EMS_ALL_UNMANAGEABLE_CLIENTS` tag.

- Case 2: if WAD cannot match the TLS fingerprint with an original library but `user-agent-detect` is enabled (under `config firewall access-proxy`), WAD will try to learn the device type from client request's User-Agent header. If it matches a mobile device, then it is still marked with an `EMS_ALL_UNMANAGEABLE_CLIENTS` tag.

- Case 3: if WAD cannot match the TLS fingerprint with an existing original or temporary library, or cannot learn it from User-Agent header, or `user-agent-detect` is disabled, then it will mark the device as `EMS_ALL_` `UNKNOWN_CLIENTS`.

<!-- page 1895 -->

In the access proxy settings, if `empty-cert-action` is set to `accept-unmanageable`, then only case 1 and 2 would go through the proxy policy. Case 3 would be denied, and a replacement message page would appear.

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
        set proxy ztna-proxy
        set ztna-proxy "ztna_server"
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

<!-- page 1896 -->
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

<!-- page 1897 -->

**5.** Click *OK*.

Local tag information is also available in the following GUI widgets and pages:

- *Dashboard > FortiClient* widget

- *Security Fabric > Asset Identity Center* page

<!-- page 1898 -->

### Viewing ZTNA traffic logs

ZTNA traffic logs include the following fields related to unmanageable and unknown devices.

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

<!-- page 1899 -->
**To view the ZTNA traffic logs in the GUI:**

**1.** Go to *Log & Report > ZTNA Traffic*. **2.** Select an entry and click *Details*. **3.** Check the *Client Device Manageable* and *EMS Connection* fields.

## HTTP2 connection coalescing and concurrent multiplexing for ZTNA

HTTP2 connection coalescing and concurrent multiplexing allows multiple HTTP2 requests to share the same TLS connection when the destination IP is the same, and the host names are compatible in the certificate. In ZTNA scenarios, the FortiGate application gateway may accept multiple HTTP2 requests to the same ZTNA server destined to different virtual hosts on the same real server. These HTTP2 requests can share the same TLS connection between the FortiGate and the real server so that the handshake does not need to be performed multiple times for multiple connections.

In order for the FortiGate to match the SNI (Server Name Indication), this SNI value must appear under the SAN extension on the server certificate. Configuring the SNI value under the CN alone will not work.

Server pool multiplexing is configured on the ZTNA access proxy VIP. Because more than one ZTNA web proxy server can reference the same VIP, the multiplexing settings apply to all ZTNA web proxy servers that use that VIP.

<!-- page 1900 -->

The server pool multiplexing and blocked-traffic logging settings were moved from `config ztna` `web-proxy` (and `config ztna traffic-forward-proxy`) to `config firewall vip` in FortiOS 8.0. The `svr-pool-multiplex`, `svr-pool-ttl`, `svr-pool-server-max-request`, and `svr-pool-server-max-concurrent-request` commands in `ztna web-proxy` no longer exist; they map to the `http-multiplex`, `http-multiplex-ttl`, `http-multiplex-max-request`, and `http-multiplex-max-concurrent-request` VIP commands below. `log-blocked-traffic` is likewise configured on the VIP rather than on the ZTNA web proxy or traffic forward proxy. If you are upgrading from 7.6, re-create these settings under `config firewall vip`.

**To configure multiplexing on the ZTNA access proxy VIP:**

```
config firewall vip
    edit <name>
        set type access-proxy
        set http-multiplex {enable | disable}
        set http-multiplex-ttl <integer>
        set http-multiplex-max-request <integer>
        set http-multiplex-max-concurrent-request <integer>
        set log-blocked-traffic {enable | disable}
    next
end
```

| **Command** | **Description** |
|---|---|
| `http-multiplex {enable \|` `disable}` | Enable/disable HTTP multiplexing (default = disable). When enabled, the connected server is shared by the HTTP, HTTPS, and web portal API gateways of all ZTNA web proxy servers that use this VIP. |
| `http-multiplex-ttl <integer>` | Set the time-to-live for idle connections to servers (in seconds, 0 - 2147483647, default = 15). |
| `http-multiplex-max-request` `<integer>` | Set the maximum number of requests that a multiplex server can handle before disconnecting sessions (0 - 2147483647, default = 0 (unlimited)). |
| `http-multiplex-max-` `concurrent-request` `<integer>` | Set the maximum number of concurrent requests that a multiplex server can handle (0 - 2147483647, default = 0 (unlimited)). |
| `log-blocked-traffic {enable` `\| disable}` | Enable/disable logging of blocked traffic (default = enable). |

For a load-balanced virtual server example using the same `http-multiplex` commands, see Virtual server load balance multiplexing on page 2226.

### Example

In this example, multiple clients submit requests in HTTP2. The requests hit the VIP address, and then FortiGate opens a session between itself (172.16.200.6) and the server (172.16.200.99). The coalescing occurs in this session as the multiple streams share the same TLS session to connect to the same destination server.

<!-- page 1901 -->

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
        set http-multiplex enable
        set extport 443
        set ssl-certificate "Fortinet_SSL"
        set log-blocked-traffic enable
    next
end
```

**2.** Configure the ZTNA server and path mapping:

```
config ztna web-proxy
    edit "ztna"
        set vip "vip-ztna"
        set host “a.ftnt.com”
        config api-gateway
            edit 1
                set url-map "/a"
                config realservers
                    edit 1
                        set ip 172.16.200.99
                    next
                end
            next
        end
    next
end
config ztna web-proxy
    edit "ztna_b"
        set vip "vip-ztna"
        set host “b.ftnt.com”
        config api-gateway
            edit 1
                set url-map "/b"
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

<!-- page 1902 -->
Both ZTNA web proxy servers reference the same VIP (`vip-ztna`), so both use the multiplexing settings configured on that VIP. The (vip, host) tuple must be unique; multiple web proxy entries may share one VIP as long as each uses a different host. **3.** Configure the ZTNA policy:

```
config firewall proxy-policy
    edit 3
        set proxy ztna-proxy
        set ztna-proxy "ztna" "ztna_b"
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

**6.** Disable HTTP multiplexing on the VIP:

```
config firewall vip
    edit "vip-ztna"
        set http-multiplex disable
    next
end
```

<!-- page 1903 -->
**7.** Verify the sniffer packet capture. This time, the FortiGate does not coalesce the TLS connection, so there are two client hellos.

## Fabric integration with FortiGSLB

Fabric integration between the FortiGate and FortiGSLB allows a FortiGate to publish custom host and domain names directly to FortiGSLB. This enables external IPs on VIPs used in ZTNA server objects to be published with the host and domain names directly to FortiGSLB, where its DNS service can provide nameserver lookups for the FQDNs.

In a basic use case, the hostname, domain name, and external IP of a ZTNA server can be published, and any subsequent updates to the address are immediately pushed to FortiGSLB.

In more advanced setup, an FQDN may map to different external IPs, which can be load balanced by FortiGSLB.

In addition, FortiGSLB can perform health checks on the external IPs, and then return the link with the better metrics. See How to add FortiGate SD-WAN Inbound Load Balancing to FortiGSLB in the FortiGSLB Handbook for more information.

<!-- page 1904 -->

This feature requires a valid FortiGSLB account contract (FGCS). If no valid FGCS contract is found, the CLI will return a warning message during configurations:

```
No license detected for FortiGSLB.
GSLB configuration and statistics will not be reported unless the account is licensed.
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

| **Command** | **Description** |
|---|---|
| `one-click-gslb-server` `{enable \| disable}` | Enable/disable integration with FortiGSLB. |
| `gslb-hostname <string>` | Enter the hostname portion of the FQDN that will be used within the configured FortiGSLB domain. |
| `gslb-domain-name <string>` | Enter the domain name of the FQDN that will be used within the configured FortiGSLB domain. |
| `ip <IP_address>` | Enter the custom publicly accessible IP address that overrides the external IP address (`extip`). This setting is optional. |

### Example

In this example, a FortiGate has three WAN interfaces, each configured with different VIPs that are used in ZTNA server objects that point to the same real server. These VIPs are configured with the same GSLB hostname and domain name. As a result, the hostname and domain name are mapped to three different addresses and sent to FortiGSLB. FortiGSLB’s default setting will perform load balancing and respond to DNS queries by returning the addresses in a round-robin fashion.

<!-- page 1905 -->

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

**3.** Enable debugs:

<!-- page 1906 -->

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

<!-- page 1907 -->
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

## ZTNA agentless web-based application access

A ZTNA web portal is available to provide end-user access to applications without FortiClient or client certificate checks. The ZTNA portal handles authentication and authorization of traffic destined for the protected resources. It is implemented entirely in WAD.

When end-users connect to the ZTNA web portal, they are directed to a login page:

<!-- page 1908 -->

Once logged in, end-users can access bookmarks defined by the administrator:

For web applications, the client must resolve the FQDN to the ZTNA portal VIP. In addition, when accessing the web application, end users are presented with the certificate configured on the ZTNA portal VIP instead of the certificate on the end web server. Hence, the certificate requires the correct Subject Alternate Name(s) to avoid browser certificate errors.

<!-- page 1909 -->

If the ZTNA web portal is enabled without any configured bookmarks, the CLI displays the following warning, and users who access the portal will see a generic portal page with no bookmarks available:

```
Warning: Please ensure at least one bookmark is set in config ztna web-portal-bookmark
for ZTNA Web Portal to be functional.
```

### Configuration

**To configure a ZTNA port in the GUI:**

**1.** Go to *Policy & Objects > ZTNA*, select the *Ports* tab, and click *Create New*. **2.** Configure the port:

| **Option** | **Description** |
|---|---|
| *Name* | Name of the ZTNA port |
| *Interface* | Listening interface |
| *IP address* | External address for the ZTNA Gateway |
| *Port* | External port for the ZTNA Gateway |
| *Default certificate* | Certificate used for the web portal |

**3.** Click *OK*.

**To configure a ZTNA port in the CLI:**

Disable `client-cert` to disable the requirement for a client certificate so that agentless clients can connect.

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

**To create a web portal object in the GUI:**

**1.** Go to *Policy & Objects > ZTNA*, select the *Servers & Portals* tab, select *Web Portal*, and click *Create New*. **2.** Configure the web portal:

<!-- page 1910 -->

| **Option** | **Description** |
|---|---|
| *Name* | Name of the web portal |
| *Host* | Virtual host name that end-users will connect to to access the ZTNA web portal |
| *ZTNA port* | Use existing. Select the ZTNA port created in the previous steps. |
| *Authentication scheme* | Enable. Create a new authentication scheme that applies to the web portal. |
| *IP-based authentication* | Enable to authenticate users per IP |

**3.** Click *OK*.

**To create a web portal object in the CLI:**

**1.** Configure an access-proxy virtual host. Disable `client-cert` to allow agentless clients to connect to this destination to access the ZTNA web portal.

```
config firewall access-proxy-virtual-host
    edit "ztna-web-portal-fqdn"
        set host <web portal host name or ip>
        set client-cert disable
    next
end
```

**2.** After an authentication scheme is created, the authentication rule for the `ztna-portal` is created automatically.

```
config authentication rule
    edit <rule>
        set protocol ztna-portal
        set active-auth-method <auth scheme>
    next
end
```

**3.** ZTNA web portal settings:

```
config ztna web-portal
    edit <name>
        set vip <vip name>
        set host <virtual host name>
        set vip6 <virtual IPv6 name>
        set auth-rule <rule>
    next
end
```

| **Command** | **Description** |
|---|---|
| `vip <vip name>` | The access-proxy VIP associated with this portal. |
| **Command** | **Description** |
| `host <virtual host name>` | The access-proxy virtual host object and FQDN defined for accessing this portal. This virtual host object should not conflict with other virtual host objects used in Traffic forwarding and ZTNA web proxy or with the SAML SP host. |
| `vip6 <virtual IPv6 name>` | The access-proxy VIP6 associated with the ZTNA server and applications that this portal is allowing. |

<!-- page 1911 -->

**To create a web portal bookmark:**

```
config ztna web-portal-bookmark
    edit <name>
        set users <users>
        set groups <groups>
        config bookmarks
            edit <name>
                set apptype {ftp | rdp | sftp | smb | ssh | telnet | vnc | web}
                set url <string>
                set verify-cert {enable | disable}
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
| `verify-cert {enable \|` `disable}` | Enable/disable certificate verification of the real server. |
| `host <name or ip>` | For different types of applications, the host name or IP used to define the destination. |
| `port <remote port>` | Where applicable, define the port for the service. |
| `sso {enable \| disable}` | Enable/disable the SSO user login and credentials to connect to the application, where applicable. |

Not all options are listed. Some options are available only for certain types of applications.

<!-- page 1912 -->

**To configure your proxy-policy to map to your web-portal:**

```
config firewall proxy-policy
    edit <id>
        set proxy ztna-proxy
        set ztna-proxy <web-portal>
        …
    next
end
```

### Example

This example demonstrates connecting to a ZTNA web portal to gain access to protected resources. Authentication is performed with LDAPS.

**Prerequisites:**

- The Client can resolve:

- The hostname web-portal.ztnademo.com to the VIP address 10.0.3.20

- The server s1.ztnademo.com to the VIP address 10.0.3.20

- The server s2.ztnademo.com to the VIP address 10.0.3.20

- The FortiGate resolves:

- s1.ztnademo.com to the real server IP of 10.88.0.7

- s2.ztnademo.com to the real server IP of 10.88.0.3

- The FortiGate has an LDAPS connection and user group already created.

**To configure from the GUI and CLI:**

**1.** Configure a ZTNA port: **a.** Go to *Policy & Objects > ZTNA >Ports* and click *Create New*. **b.** Configure the port:

| **Option** | **Description** |
|---|---|
| *Name* | ZTNA-web-proxy |
| **Option** | **Description** |
| *Interface* | port3 |
| *IP address* | 10.0.3.20 |
| *Port* | 443 |
| *Default certificate* | ztna-wildcard |

<!-- page 1913 -->

**c.** Click *OK*. **d.** Disable client-cert in the CLI:

```
config firewall vip
    edit "ZTNA-web-proxy"
        set client-cert disable
    next
end
```

**2.** Create a Web Portal object: **a.** Go to *Policy & Objects > ZTNA > Servers & Portals > Web Portal* and click *Create New*. **b.** Configure the web portal:

| **Option** | **Description** |
|---|---|
| *Name* | ztna-web-portal-ldap |
| *Host* | web-portal.ztnademo.com |
| *ZTNA port* | ZTNA-web-proxy |

**c.** Enable *Authentication scheme* and, from the drop-down, click the *Create* button. **d.** Configure the authentication scheme:

| **Option** | **Description** |
|---|---|
| *Name* | ztna-web-portal-ldap |
| *Method* | Basic |
| *User database* | Other Select *LDAP-fortiad* from the options. |

**e.** Click *OK*. **f.** Set *IP-based authentication* to *Enabled* to authenticate users per IP. **g.** Click *OK* to save the Web Portal. **3.** Update the access-proxy virtual host to disable client-cert: The configuration here defines the virtual host used to access the ZTNA web portal, as well as the server certificate for the portal. It overrides the settings in the VIP.

```
config firewall access-proxy-virtual-host
    edit "web-portal_vh_mkrbnyua"
        set host "web-portal.ztnademo.com"
        set client-cert disable
    next
end
```

<!-- page 1914 -->
**4.** Go to *Policy & Objects > Authentication > Authentication Rules* and note that a new authentication rule was automatically created with the same prefix as the authentication scheme.

**5.** In the CLI, create web-portal bookmarks that will point to your internal resources:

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
                set sso enable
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

The `groups` setting defines the user group allowed access to the portal. **6.** Create a full ZTNA policy to allow access to the new VIP: **a.** Go to *Policy & Object > Proxy Policy* and click *Create New*. **b.** Configure the policy:

<!-- page 1915 -->

| **Option** | **Description** |
|---|---|
| *Name* | ZTNA-web-portal |
| *Type* | ZTNA |
| *Incoming Interface* | port3 |
| *Source* | all |
| *Destination* | all |
| *ZTNA Server* | ztna-web-portal-ldap |
| *Schedule* | always |
| *Action* | Accept |
| *Log Allowed Traffic* | All Sessions |

**c.** Click *OK*.

**Verification:**

**1.** On the Client 10.0.3.2, access the portal on https://web-portal.ztnademo.com. **2.** When prompted, enter the LDAP user credentials. **3.** Once logged into the ZTNA Portal, choose the application bookmark to connect to.

**4.** Click *Webserver* to access *s2.ztnademo.com*. A new tab opens up to the web page. **5.** Check the certificate to confirm it is signed by the CA certificate used in the VIP configurations.

<!-- page 1916 -->

**6.** On the FortiGate, go to *Log & Report > ZTNA Traffic* to view the latest traffic log. Alternatively, use these commands to view the logs from CLI:

```
# execute log filter field subtype ztna
# execute log display
32 logs found.
10 logs returned.
1: date=2026-02-18 time=19:30:46 eventtime=1771471846623889083 tz="-0800" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=51677
srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.88.0.3
dstport=9043 dstintf="port2" dstintfrole="dmz" sessionid=175737 srcuuid="b458a65a-f759-51ea-
d7df-ef2e750026d1" dstuuid="b458a65a-f759-51ea-d7df-ef2e750026d1" service="tcp/9043"
proxyapptype="ztna-proxy" proto=6 action="accept" policyid=2 policytype="proxy-policy"
poluuid="3d457470-f899-51f0-a91f-9e9a2262cd66" policyname="ZTNA-web-portal" appcat="unscanned"
duration=165 user="tsmith" authserver="LDAP-fortiad" gatewayid=1 vip="ZTNA-web-proxy"
vipincomingip=10.0.3.20 clientdevicemanageable="unknown" clientcert="no" wanin=302808
rcvdbyte=302808 wanout=4720 lanin=10315 sentbyte=10315 lanout=1942557
```

**7.** On the ZTNA Portal, connect to RDP. When prompted enter the credentials. **8.** Once successfully connected, users can press F8 for additional controls.

<!-- page 1917 -->

**9.** Review the logs:

```
# execute log filter field subtype ztna
# execute log display
35 logs found.
10 logs returned.
1: date=2026-02-18 time=19:36:32 eventtime=1771472192179627219 tz="-0800" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=51692
srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.88.0.1
dstport=3389 dstintf="port2" dstintfrole="dmz" sessionid=175964 srcuuid="b458a65a-f759-51ea-
d7df-ef2e750026d1" dstuuid="b458a65a-f759-51ea-d7df-ef2e750026d1" service="RDP"
proxyapptype="ztna-proxy" proto=6 action="accept" policyid=2 policytype="proxy-policy"
poluuid="3d457470-f899-51f0-a91f-9e9a2262cd66" policyname="ZTNA-web-portal" appcat="unscanned"
duration=0 gatewayid=1 vip="ZTNA-web-proxy" vipincomingip=10.0.3.20
clientdevicemanageable="unknown" clientcert="yes" wanin=0 rcvdbyte=0 wanout=0 lanin=3306
sentbyte=3306 lanout=463
```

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

<!-- page 1919 -->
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

Where `<domain>` can be a substring of the actual domain. For example, `st.com` will match `test.com` or `first.com`, but will not match `trait.com`.

<!-- page 1920 -->

### Example 1: Wildcard domain match ztnademo.com

In this example, several TCP forwarding entries have been added on the EMS server and pushed to the FortiClient endpoint:

- finserver.ztnademo.com

- web1.ztnademo.com

- web2.ztnademo.com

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

<!-- page 1921 -->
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

<!-- page 1922 -->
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

<!-- page 1923 -->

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

<!-- page 1924 -->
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

<!-- page 1925 -->
## ZTNA service connector

In certain environments, we may want to prevent users from accessing the FortiGate ZTNA access proxy directly or expose ports and services on the FortiGate to the public. In these scenarios, another layer of ZTNA proxy may be required to serve as the ZTNA Edge.

The FortiGate can act as a ZTNA service connector to reverse proxy service connections upstream to the ZTNA Edge. In this scenario, the ZTNA Edge may be a FortiPAM or FortiProxy which acts as the ZTNA access proxy to the end users. The FortiGate, as the ZTNA service connector, forms a persistent control connection with ZTNA Edge. The ZTNA Edge forwards connection requests through the control tunnel to the FortiGate ZTNA service connector, which proxies the request to the protected server.

<!-- page 1926 -->

The ZTNA Edge in this scenario completes the ZTNA checks and enforces the ZTNA policy. If the connection is allowed, the request is forwarded to the ZTNA service connector.

The ZTNA service connector is responsible for proxying the connection and establishing a data connection back to the ZTNA Edge to forward the response. This effectively forms a proxy chain where the FortiGate service connector provides reverse proxy connection back to the ZTNA Edge.

### Usage

### CLI syntax

The following CLI settings configure the connection with the ZTNA Edge:

```
config ztna reverse-connector
    edit <name>
        set address <IP or FQDN address>
        set port <port number>
        set certificate <local certificate>
        set trusted-server-ca <ca certificate>
        set source-ip IP address <ip address>
        set source-ip-interface interface <interface>
        set interface-select-method {auto | sdwan | specify}
        set vrf-select <integer>
    next
end
```

| **Field** | **Description** |
|---|---|
| address <IP or FQDN address> | Address of the ZTNA Edge |
| port <port number> | The port number for connecting to the ZTNA Edge |
| certificate <local certificate> | The local client certificate used for mTLS negotiation |
| trusted-server-ca <ca certificate> | The root CA certificate to authenticate the mTLS connection |
| source-ip <ip address> | FortiGate IPv4 address to be used for ZTNA reverse-connector connection. |
| source-ip-interface <interface> | Source interface to be used for ZTNA reverse-connector connection. |
| interface-select-method {auto \| sdwan \| specify} | Specify how to select outgoing interface to reach server. |
| vrf-select <integer> | VRF ID used for connection to server (0 - 511). |

<!-- page 1927 -->

### GUI settings

**1.** Go to *System > Feature Visibility*. Search for and enable *Zero Trust Network Access* and *ZTNA Reverse* *Proxy Connector*. **2.** Go to *Policy & Objects > ZTNA* and select the *Traffic Forwarding* tab. **3.** Select the *Reverse Proxy Connector* sub-menu and click *Create New*. **4.** Configure the following, then click *OK*:

| **Field** | **Description** |
|---|---|
| Name | Name of the connector |
| Address | IP or FQDN Address of the ZTNA Edge |
| Port | The port number for connecting to the ZTNA Edge |
| CA certificate | The root CA certificate to authenticate the mTLS connection |
| Default certificate | The local client certificate used for mTLS negotiation |

### Example

In the example topology shown in the introduction, we will configure a TCP forwarding destination on the FortiGate service connector to allow RDP connection to the Server (172.18.62.213). We will also configure a ZTNA reverse-connector to connect to the upstream FortiPAM.

The FortiPAM will follow the FortiPAM server (ZTNA Edge) configuration as illustrated in the Configuring FortiPAM/FortiGate as reverse gateway example. We will configure a secret on the FortiPAM server to allow users to RDP into the Server.

Alternatively, if deploying using a FortiProxy on the ZTNA Edge, follow the FortiProxy as reverse proxy to service connector example in the FortiProxy admin guide.

**To configuring the reverse proxy connection in the FortiOS GUI:**

**1.** Go to *System > Feature Visibility*. Search for and enable *Zero Trust Network Access* and *ZTNA Reverse* *Proxy Connector*. **2.** Go to *Policy & Objects > ZTNA* and select the *Traffic Forwarding* tab. **3.** Select the *Reverse Proxy Connector* sub-menu and click *Create New*. **4.** Configure the following:

<!-- page 1928 -->

| **Field** | **Description** |
|---|---|
| Name | Fpam |
| Address | 172.16.200.234 |
| Port | 8443 |
| CA certificate | CSF_CA_Cert_2 |
| Default certificate | mTLS_rev_conn |

**5.** Click *OK*

**To configure the ZTNA reverse-connector in the FortiOS CLI:**

```
config ztna reverse-connector
    edit "fpam"
        set address "172.16.200.234"
        set port 8443
        set certificate "mTLS_rev_conn"
        set trusted-server-ca "CSF_CA_Cert__2"
    next
end
```

**To configure the TCP forwarding proxy, destination, and rules in the FortiOS CLI:**

```
config firewall vip
    edit "vip"
        set type access-proxy
        set server-type https
        set extip 10.1.100.2
        set extintf "port2"
        set client-cert disable
        set extport 4443
        set ssl-certificate "Fortinet_SSL"
    next
end
config ztna traffic-forward-proxy
    edit "ztfp"
        set vip "vip"
    next
end
config firewall address
    edit "to_server_213"
        set subnet 172.18.62.213 255.255.255.255
    next
end
config ztna destination
    edit "RDP_213"
        set address "to_server_213"
        set mappedport 3389
    next
end
config firewall proxy-policy
    edit 1
        set proxy ztna-proxy
        set ztna-proxy "ztfp"
        set ztna-destination "RDP_213"
        set srcintf "any"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set logtraffic all
        set srcaddr6 "all"
        set dstaddr6 "all"
        set utm-status enable
        set profile-protocol-options "protocol"
    next
end
```

<!-- page 1929 -->
**To configure the FortiPAM ZTNA Edge:**

**1.** On the FortiPAM, go to *Network > Secret Gateway > Reverse Service*. **2.** Enable the service and enter the server settings.

**3.** Click *Save*. **4.** Under *Network > Secret Gateway*, create a new *Gateway*. **5.** Enter the settings below and input the FortiGate VIP address to identify the desired gateway. For the *Gateway ID*, enter the CN string from the FortiGate client certificate (mTLS_rev_conn in this example).

<!-- page 1930 -->

**6.** Save and view the *Gateway* from the *Gateway List*.

**7.** Go to *Secrets > Targets* and define a *Target* using this *Gateway*. Enter the address of the *Server* as the *Domain-Controller* and select the *Gateway* that was created earlier.

<!-- page 1931 -->

**8.** Go to *Secrets > Secrets* and define a *Secret* using this *Target*.

**9.** Save the settings.

**To access the server through RDP:**

On the Windows Client, you can login to the FortiPAM as a user, then access a secret from the FortiPAM portal. The client itself will not directly connect to the server itself. In fact, the FortiPAM will not initiate a connection to the server or the ZTNA service connector. It is the FortiGate ZTNA service connector which initiates the control channel and data channel to the FortiPAM to facilicate the communications.

On the client, use the Web RDP button from the FortiPAM GUI to RDP to the server.

<!-- page 1932 -->

## ZTNA connector - reverse gateway and forwarder

Continuing on from the ZTNA service connector example, a FortiGate can be used as the ZTNA edge device in place of the FortiPAM. When acting as the edge device, the FortiGate may act as a reverse gateway just as the FortiPAM did, or it may function as a ZTNA query forwarder, directly forward client’s ZTNA query to next hop.

### FortiGate as a reverse gateway

**To configure the ZTNA Edge FortiGate as a reverse gateway:**

```
config ztna connector-edge
    set status enable
    set interface "port2"
    set port 8443
    set server-cert "mTLS_rev_conn"
    set trusted-client-ca "CSF_CA_Cert_7edfcd73755d4c909d8057433329ef2b_1"
end
config ztna service-connector
    edit "svc-conn"
        set connection-mode reverse
        set forward-address "10.1.100.2"
        set forward-port 4443
        set certificate "Fortinet_Factory"
        set trusted-ca "Fortinet_Sub_CA"
        set relay-dev-info enable
        set relay-user-info enable
        set health-check-interval 300
        set forward-destination-cn "mtls_gw"
    next
end
config ztna traffic-forward-proxy
    edit "ztfp"
        set vip "ztna2"
        set host "qa.ftnttest.com"
        config url-route
            edit "route"
                set service-connector "svc-conn"
            next
        end
    next
end
config firewall vip
    edit "ztna2"
        set vip-id 1
        set type access-proxy
        set server-type https
        set extip 172.18.62.86
        set extintf "port3"
        set extport 4443
        set ssl-certificate "Fortinet_SSL"
    next
end
```

<!-- page 1933 -->
### FortiGate as a forwarder

<!-- page 1934 -->

**To configure the ZTNA Edge FortiGate as a ZTNA forwarder:**

```
config ztna service-connector
    edit "fwd-svc"
        set forward-address "10.1.100.2"
        set forward-port 4443
        set certificate "Fortinet_Factory"
        set trusted-ca "Fortinet_Sub_CA"
        set relay-dev-info enable
    next
end
config ztna traffic-forward-proxy
    edit "ztfp"
        set vip "ztna2"
        set host "qa.ftnttest.com"
        config url-route
            edit "route"
                set service-connector "fwd-svc"
            next
        end
    next
end
config firewall vip
    edit "ztna2"
        set vip-id 1
        set type access-proxy
        set server-type https
        set extip 172.18.62.86
        set extintf "port3"
        set extport 4443
        set ssl-certificate "Fortinet_SSL"
    next
end
```

## ZTNA reverse-connector relay-chain auto-registration

In relay-chain topologies, a ZTNA reverse-connector may need to relay through one or more intermediate nodes before reaching the final ZTNA Edge, for example, a branch FortiGate relaying through a regional hub before reaching a FortiPAM acting as a dynamic Secret Gateway. In these topologies, each relay node needs to identify itself to the upstream node, and may need to restrict which users or groups can reach destinations through it.

A ZTNA reverse-connector can now register itself as a relay node with the upstream ZTNA Edge, allowing traffic to be routed through it as part of a multi-hop relay chain. Registration is automatic once an SNI is configured on the connector, and it can be scoped to specific users or groups so that a relay node never grants broader access than intended.

<!-- page 1935 -->

Previously, a ZTNA reverse-connector only maintained a control-plane connection to its service edge (see ZTNA service connector on page 1925). It had no way to identify itself to the upstream node, no way to indicate which further node it relays to, and no way to restrict which users or groups could reach destinations through it.

Once the reverse-connector's control-plane SSL connection to its service edge is established, the connector sends a JSON registration message over that same connection if an SNI is configured. The message reports the connector's identity (SNI), the serial number of the node it relays to, the incoming virtual IP endpoint (address, port, and acceptable TLS version range) where traffic arrives, the control-plane certificate's common name, and the eligible users and groups. The upstream node's acknowledgment is received but not evaluated by the connector, and the upstream side logs the received registration for diagnostics. Each user/group allow-list is capped at 16 entries, and registration is skipped entirely if an allow-list cannot be built, so a relay node is never registered with broader access than configured.

At each hop in a chain, `destination-sn` identifies only that hop's immediate next node, not necessarily the final ZTNA Edge. This is what distinguishes a relay chain from a star topology in which every spoke connects directly to the same Edge.

### CLI syntax

```
config ztna reverse-connector
    edit <name>
        set sni <string>
        set destination-sn <string>
        set users <user1> [<user2> ...]
        set groups <group1> [<group2> ...]
    next
end
```

| **Field** | **Description** |
|---|---|
| sni <string> | SNI identifying this spoke to the upstream node. Setting this field is what enables relay-chain auto-registration; if it is left empty, the connector does not register itself. |
| destination-sn <string> | Serial number of the upstream node this spoke relays traffic to. Leaving this empty means the direct upstream device. |
| users <string> | Users allowed to reach destinations through this spoke, up to 16 entries. Leaving this empty means everyone. |
| groups <string> | Groups allowed to reach destinations through this spoke, up to 16 entries. Leaving this empty means everyone. |

### Example

In this example, a chain of two reverse-connectors relays traffic from a Branch FortiGate, through a Hub FortiGate, to a FortiPAM acting as a dynamic Secret Gateway. The Branch never connects to the FortiPAM directly — it only knows about the Hub, and the Hub in turn registers itself with the FortiPAM. Each hop restricts the relay to a single admin user.

<!-- page 1936 -->

This example assumes that a FortiPAM is already configured as a dynamic Secret Gateway with its serial number known in advance. It also assumes local client certificates and trusted CAs for the mTLS connections (Branch-to-Hub and Hub-to-FortiPAM) are already configured (see ZTNA service connector on page 1925 for base reverse-connector setup, and ZTNA connector - reverse gateway and forwarder on page 1932 for configuring a FortiGate as an intermediate ZTNA Edge).

**To configure the Hub FortiGate as an intermediate relay node:**

The Hub acts as the ZTNA Edge for the Branch's control connection, and as a reverse-connector spoke registering itself with the FortiPAM.

```
config ztna connector-edge
    set status enable
    set interface "port2"
    set port 8443
    set server-cert "mTLS_hub_edge"
    set trusted-client-ca "CSF_CA_Cert_branch"
end
config ztna reverse-connector
    edit "hub-relay"
        set address "172.16.200.203"
        set port 4443
        set default-incoming-vip "ztna_hub_vip"
        set certificate "mTLS_gw"
        set trusted-server-ca "CSF_CA_Cert__1"
        set sni "hub-relay"
        set destination-sn "FPAVULTM25000000"
        set users "admin"
    next
end
```

**To configure the Branch FortiGate reverse-connector relay registration:**

```
config ztna reverse-connector
    edit "branch-01"
        set address "172.16.200.4"
        set port 8443
        set default-incoming-vip "ztna_branch_vip"
        set certificate "mTLS_branch"
        set trusted-server-ca "CSF_CA_Cert_hub"
        set sni "branch-01"
        set destination-sn "FGVMEVTM25000777"
        set users "admin"
    next
end
```

<!-- page 1937 -->
**To verify relay-chain registration:**

Run the same verification on both the Hub and Branch FortiGates. The relay-chain (RP Client) status shows the control tunnel established to each node's upstream target, with the registration reflected in the connector's runtime state:

```
diagnose debug enable
diagnose test app wad 1000
Process [0]: WAD manager type=manager(0) pid=3816 diagnosis=yes.
(......)
Process [41]: type=reverse-connector(14) index=0 pid=4029 state=running
              diagnosis=no debug=enable valgrind=supported/disabled
to show connected client control tunnel use 624
diagnose test app wad 624
(.......)
===========================================================
[RP Client] Name: hub-relay (Gen: 6)
===========================================================
  [Config]
    Target : 172.16.200.203 (172.16.200.203:4443)
    KeepAlive : KA_Interval=60 sec
    SSL : Cert='mTLS_gw', CA='CSF_CA_Cert__1'
  [Stats]
    Failures : 26 | Reconnects : 5
        +-- [Control Tunnel]
            Identity : CN=(none)
            SSL/HB : SSL=Yes | HB_Active=Yes | HB_Left=9
            HB Stats: Ping=14, Pong=14, Pending=0, Enable=1
            LastRecv = 21 s ago
                |-- [TCP Layer] 0x7fdcfe93cc68
                    State: SSL_CONN (3) | Type: CTRL_TUNNEL | Flags: [---] | Processing: 0
                    Addr : 172.16.200.4:7148 -> 172.16.200.203:4443
```

Run the equivalent commands on the Branch to confirm its control tunnel to the Hub (`Target :` `172.16.200.4:8443`).

Remember to turn off debug with `diagnose debug disable` and `diagnose debug reset`.

With this configuration, ZTNA queries from the FortiPAM Secret Gateway are relayed correctly through the Hub to the Branch, and only the `admin` user is permitted through either spoke.

<!-- page 1938 -->
