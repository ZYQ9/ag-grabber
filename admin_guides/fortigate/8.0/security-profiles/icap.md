---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Security Profiles"
title: "ICAP"
pages: [2942, 2960]
---

# ICAP

<!-- page 2942 -->

Internet Content Adaptation Protocol (ICAP) is an application layer protocol that is used to offload tasks from the firewall to separate, specialized servers. For more information see RFC 3507.

ICAP profiles can only be applied to policies that use proxy-based inspection. If you enable ICAP in a policy, HTTP and HTTPS (if HTTPS inspection is supported) traffic that is intercepted by the policy is transferred to the ICAP server specified by the selected ICAP profile. Responses from the ICAP server are returned to the FortiGate, and then forwarded to their destination.

<!-- page 2943 -->

By default, *ICAP* is not visible in the GUI. See Feature visibility on page 4435 for instructions on making it visible.

ICAP filter profiles cannot be used in NGFW policy-based mode. See NGFW policy on page 2135 for more information. This feature is not supported on FortiGate models with 2 GB RAM or less. See Proxy-related features not supported on FortiGate 2 GB RAM models on page 133 for more information.

**To configure ICAP:**

**1.** Set up your ICAP server. **2.** On the FortiGate, add an ICAP server. **3.** Create an ICAP profile. **4.** Use the ICAP profile in a firewall policy that covers the traffic that needs to be offloaded to the ICAP server.

The following topics provide information about ICAP:

- ICAP configuration example on page 2944

- ICAP response filtering on page 2946

- Secure ICAP clients on page 2948

- ICAP scanning with SCP and FTP on page 2949

- Domain name in XFF with ICAP on page 2952

- Protocol transparency for ICAP on page 2957

- Selective forwarding to ICAP server on page 2957

### TCP connection pool for connections to ICAP server

A TCP connection pool can maintain local-out TCP connections to the external ICAP server due to a backend update in FortiOS. TCP connections will not be terminated once data has been exchanged with the ICAP server, but instead are reused in the next ICAP session to maximize efficiency.

For example, consider a scenario where an ICAP profile is used as a UTM profile in an explicit web proxy policy, and a client visits web servers through this proxy policy.

Once the WAD is initialized, when a HTTP request is sent from the client to the server through the FortiGate with an ICAP profile applied to the matched proxy policy, a TCP connection is established between the FortiGate and the ICAP server to exchange data.

When an ICAP session is finished, the TCP connection is kept in the WAD connection pool. When another ICAP session needs to be established, the WAD will check if there are any idle connections available in the connection pool. If an idle connection is available, then it will be reused; otherwise, a new TCP connection is established for the ICAP session. This process can be checked in the WAD debug log.

<!-- page 2944 -->

## ICAP configuration example

In this example, the ICAP server performs proprietary content filtering on HTTP and HTTPS requests. If the content filter is unable to process a request, then the request is blocked. Streaming media is not considered by the filter, so it is allowed through and is not processed.

**To configure the ICAP setup in the GUI:**

**1.** Add the ICAP server: **a.** Go to *Security Profiles > ICAP Servers* and click *Create New*. **b.** In the *Name* field, enter a name for the ICAP server, such as *content-filtration-server4*. **c.** Select the *IP Version*. **d.** In the *IP Address* field, enter the IP address of the ICAP server. **e.** In the *Port* field, enter a new port number if required. The default value is *1344*.

**f.** Click *OK*.

The maximum number of concurrent connections to ICAP server can be configured in the CLI (`set max-connections`). The default setting is 100 connections.

**2.** Create the ICAP profile: **a.** Go to *Security Profiles > ICAP* and click *Create New*. **b.** In the *Name* field, enter a name for the ICAP profile, such as *Prop-Content-Filtration*. **c.** Enable *Request Processing* and set the following:

- *Server*: select the ICAP server (*content-filtration-server4*).

- *Path*: enter the path to the processing component on the server, such as */proprietary_* *code/content-filter/*.

- *On Failure*: select *Error* to block the request. If the message cannot be processed, it will be blocked. **d.** Enable *Response Processing* and set the following:

- *Server*: select the ICAP server (*content-filtration-server4*).

- *Path*: enter the path to the processing component on the server, such as */proprietary_* *code/content-filter/*.

- *On Failure*: select *Error* to block the request. If the message cannot be processed, it will be blocked. **e.** Enable *Streaming Media Bypass* to not offload streaming media to the ICAP server.

<!-- page 2945 -->

**f.** Click *OK*. **3.** Add the ICAP profile to a policy: **a.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **b.** Set *Inspection Mode* to *Proxy-based*. **c.** Under *Security Profiles*, enable *ICAP* and select the ICAP server.

**d.** Configure the other settings as needed. **e.** Click *OK*.

**To configure the ICAP setup in the CLI:**

**1.** Add the ICAP server:

```
config icap server
    edit "content-filtration-server4"
        set ip-version 4
        set ip-address 172.16.100.55
        set port 1344
        set max-connections 200
    next
end
```

**2.** Create the ICAP profile:

```
config icap profile
    edit "Prop-Content-Filtration"
        set request enable
        set response enable
        set streaming-content-bypass enable
        set request-server "content-filtration-server4"
        set response-server "content-filtration-server4"
        set request-failure error
        set response-failure error
        set request-path "/proprietary_code/content-filter/"
        set response-path "/proprietary_code/content-filter/"
        set methods delete get head options post put trace other
    next
end
```

<!-- page 2946 -->
**3.** Add the ICAP profile to a policy:

```
config firewall policy
    edit 5
        set name "icap_filter3"
        set srcintf "virtual-wan-link"
        set dstintf "virtual-wan-link"
        set srcaddr "FABRIC_DEVICE"
        set dstaddr "FABRIC_DEVICE"
        set dstaddr-negate enable
        set action accept
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set inspection-mode proxy
        set ssl-ssh-profile "certificate-inspection"
        set icap-profile "Prop-Content-Filtration"
        set logtraffic disable
        set fsso disable
        set nat enable
    next
end
```

## ICAP response filtering

ICAP HTTP responses can be forwarded or bypassed based on the HTTP header value and status code.

When configuring the ICAP profile, if `response` is enabled, the `respmod-default-action` option can be configured:

- If `respmod-default-action` is set to `forward`, FortiGate will treat every HTTP response and send ICAP requests to the ICAP server.

- If `respmod-default-action` is set to `bypass`, FortiGate will only send ICAP requests if the HTTP response matches the defined rules, and the rule's action is set to forward.

When configuring a response rule:

- The `http-resp-status-code` option is configured to specific HTTP response codes. If the HTTP response has any one of the configured values, then the rule takes effect.

- Multiple header value matching groups can be configured. If the header value matches one of the groups, then the rule takes effect.

<!-- page 2947 -->

- If both status codes and header values are specified in a rule, the response must match at least one of each.

The UTM ICAP log category is used for logging actions when FortiGate encounters errors with the ICAP server, such as no service, unreachable, error response code, or timeout. If an error occurs, a traffic log and an associated UTM ICAP log will be created.

### Example

The FortiGate acts as a gateway for the client PC and connects to a reachable ICAP server. The ICAP server can be in NAT, transparent, or proxy mode.

In this example, client request HTTP responses will be forwarded to the ICAP server from all hosts if they have an HTTP status code of 200, 301, or 302, and have `content-type: image/jpeg` in the their header.

**To configure an ICAP profile with HTTP response rules:**

```
config icap profile
    edit "icap_profile2"
        set request disable
        set response enable
        set streaming-content-bypass disable
        set preview disable
        set response-server "icap_server1"
        set response-failure error
        set response-path ''
        set methods delete get head options post put trace other
        set response-req-hdr disable
        set respmod-default-action bypass
        config respmod-forward-rules
            edit "rule2"
                set host "all"
                set action forward
                set http-resp-status-code 200 301 302
                config header-group
                    edit 2
                        set header-name "content-type"
                        set header "image/jpeg"
                    next
                end
            next
        end
    next
end
```

<!-- page 2948 -->
**To view the logs if an error occurs:**

**1.** View the traffic log:

```
# execute log filter category 0
# execute log display
1 logs found.
1 logs returned.
 1: date=2019-10-25 time=17:43:47 logid="0000000013" type="traffic" subtype="forward"
level="notice" vd="vdom1" eventtime=1572050627037314464 tz="-0700" srcip=10.1.100.145
srcport=47968 srcintf="port1" srcintfrole="undefined" dstip=172.16.200.46 dstport=80
dstintf="port2" dstintfrole="undefined" poluuid="a4d5324e-f6c3-51e9-ce2d-f360994fb547"
sessionid=43549 proto=6 action="close" policyid=1 policytype="policy" service="HTTP"
dstcountry="Reserved" srccountry="Reserved" trandisp="snat" transip=172.16.200.1
transport=47968 duration=1 sentbyte=485 rcvdbyte=398 sentpkt=6 rcvdpkt=5 appcat="unscanned"
wanin=478 wanout=165 lanin=165 lanout=165 utmaction="block" counticap=1 crscore=5
craction=262144 crlevel="low" utmref=65532-0
```

**2.** View the UTM ICAP log:

```
# execute log filter category 20
# execute log display
1 logs found.
1 logs returned.
 1: date=2019-10-25 time=17:43:46 logid="2000060000" type="utm" subtype="icap"
eventtype="icap" level="warning" vd="vdom1" eventtime=1572050626010097145 tz="-0700"
msg="Request blocked due to ICAP server error" service="HTTP" srcip=10.1.100.145
dstip=172.16.200.46 srcport=47968 dstport=80 srcintf="port1" srcintfrole="undefined"
dstintf="port2" dstintfrole="undefined" policyid=1 sessionid=43549 proto=6 action="blocked"
profile="icap_profile1" url="/icap_test/"
```

The logs show that the ICAP services stopped before the access. When the client tried to access HTTP and ICAP took effect, the FortiGate sent the ICAP request to the ICAP server and received an error. The client sees a *502 Bad Gateway* message, and FortiGate writes the two logs. In the GUI, the logged traffic is displayed as *Result: Deny: UTM Blocked*.

## Secure ICAP clients

A secure SSL connection from the FortiGate to the ICAP server can be configured as follows:

```
config icap server
    edit <name>
        set secure {enable | disable}
        set ssl-cert <certificate>
    next
end
```

<!-- page 2949 -->
**To configure a secure ICAP client:**

**1.** Configure the ICAP server:

```
config icap server
    edit "icap_server1"
        set ip-version 4
        set ip-address 192.168.10.2
        set port 11344
        set max-connections 100
        set secure enable
        set ssl-cert "ACCVRAIZ1"
    next
end
```

Port 11344 is the standard port for secure ICAP. This must be configured manually if the secure connection is enabled.

**2.** Configure the ICAP profile:

```
config icap profile
    edit "icap_profile1"
        set request enable
        set response enable
        set streaming-content-bypass enable
        set request-server "icap_server1"
        set response-server "icap_server1"
    next
end
```

**3.** Configure the firewall policy:

```
config firewall policy
    edit 1
        set utm-status enable
        set inspection-mode proxy
        set ssl-ssh-profile "protocols"
        set icap-profile "icap_profile1"
    next
end
```

## ICAP scanning with SCP and FTP

A FortiGate can forward files transferred by SCP and FTP to an ICAP server for further scanning. Previously, only HTTP and HTTPS were supported for ICAP forwarding.

<!-- page 2950 -->

### Example

The FortiGate used in this example is operating in transparent mode. The SSH client, 172.16.200.11, sends a file named `today` to the SSH server at 172.16.200.33 using SCP. Since SCP transfers are encrypted inside an SSH tunnel, for the FortiGate to scan the traffic, deep inspection must be enabled in the SSL SSH profile.

**To configure ICAP scanning with SCP:**

**1.** Configure the ICAP server settings:

```
config icap server
    edit "icap_server1"
        set ip-address 172.16.200.44
    next
end
```

**2.** Configure the ICAP profile for SSH:

```
config icap profile
    edit "icap_profile1"
        set file-transfer ssh
        set file-transfer-server "icap_server1"
        set file-transfer-path "ssh_test"
    next
end
```

If the file transfer is over FTP, configure the profile as follows:

```
config icap profile
    edit "icap_profile1"
        set file-transfer ftp
        set streaming-content-bypass enable
        set file-transfer-server "icap_server1"
        set file-transfer-path "ftp_test"
    next
end
```

**3.** Configure the SSL SSH profile:

```
config firewall ssl-ssh-profile
    edit "protocols"
        config ssh
            set ports 22
            set status deep-inspection
        end
    next
end
```

<!-- page 2951 -->
**4.** Configure the firewall policy:

```
config firewall policy
    edit 1
        set name "ICAP"
        set srcintf "lan"
        set dstintf "mgmt"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set inspection-mode proxy
        set profile-protocol-options "protocol"
        set ssl-ssh-profile "protocols"
        set icap-profile "icap_profile1"
    next
end
```

**To test the configuration:**

**1.** On a Linux client, copy a filed named `today` to the SSH server using SCP:

```
scp today fosqa@172.16.200.33:/home/fosqa/ssh_depot/
```

**2.** Capture a sniffer trace between the FortiGate and ICAP server, then verify the output from the ICAP protocol session. **a.** The client request and the file to be inspected:

```
Icap_client REQMOD:
172.016.200.200.13185-172.016.200.044.01344: REQMOD icap://172.16.200.44:1344/ssh_test
ICAP/1.0
Host: 172.16.200.44:1344
X-Client-IP: 172.16.200.11
X-Server-IP: 172.16.200.33
X-Authenticated-User: TG9jYWw6Ly9hbm9ueW1vdXM=
X-Authenticated-Groups: TG9jYWw6Ly9sb2NhbGhvc3Qvbm8gYXV0aGVudGljYXRpb24=
User-Agent: FortiOS v7.2.0
Encapsulated: req-hdr=0, req-body=116
PUT /scp/today HTTP/1.1
Host: 172.16.200.11
Content-Type: application/octet-stream
Transfer-Encoding: chunked
1d
Tue Sep 20 04:01:50 UTC 2022
```

<!-- page 2952 -->
Where:

- `X-Client-IP` = the client sending the file

- `X-Server-IP` = the server receiving the file

- `Tue Sep 20 04:01:50 UTC 2022` = the content of the file, which is in clear text after the FortiGate performs deep inspection **b.** The ICAP server response that the file is cleared and allowed to pass without modifications:

```
Icap-server reply:
172.016.200.044.01344-172.016.200.200.13185: ICAP/1.0 200 OK
ISTag: "GreasySpoon-1.0.7-b03"
Host: 0.0.0.0:1344
Encapsulated: req-hdr=0, req-body=136
Connection: keep-alive
PUT /scp/today HTTP/1.1
Host: 172.16.200.11
Content-Type: application/octet-stream
Transfer-Encoding: chunked
Content-Length: 29
1d
Tue Sep 20 04:01:50 UTC 2022
```

**3.** On a Linux client, copy the file from the server locally using SCP:

```
scp fosqa@172.16.200.33:/home/fosqa/ssh_depot/today2/
```

**4.** Similar outputs are observed. The ICAP client request indicates that the file is copied from the SSH server:

```
PUT /scp/today2 HTTP/1.1
Host: 172.16.200.33
```

## Domain name in XFF with ICAP

The FortiGate can forward additional domain-related information to the ICAP server. Once domain information is gathered from an external authentication server (such as LDAP or an FSSO collector agent), FortiOS incorporates this domain information in `WinNT://DOMAIN/Username` format and forwards it to the ICAP server.

### Basic ICAP configuration

The ICAP server and profile are configured on the FortiGate. The ICAP profile's header settings uses the `WinNT://$domain/$user` variable for the user information provided by the remote authentication server.

<!-- page 2953 -->

**To configure the ICAP settings:**

**1.** Configure the ICAP server:

```
config icap server
    edit "content-filtration-server4"
        set ip-address 10.1.100.41
        set max-connections 200
    next
end
```

**2.** Configure the ICAP profile:

```
config icap profile
    edit "Prop-Content-Filtration"
        set request enable
        set response enable
        set streaming-content-bypass enable
        set request-server "content-filtration-server4"
        set response-server "content-filtration-server4"
        set request-path "/proprietary_code/content-filter/"
        set response-path "/proprietary_code/content-filter/"
        set methods delete get head options post put trace other
        config icap-headers
            edit 1
                set name "X-Authenticated-User"
                set content "WinNT://$domain/$user"
            next
        end
    next
end
```

**3.** Configure the firewall policy:

```
config firewall policy
    edit 4
        set name "icap_filter3"
        set srcintf "port10"
        set dstintf "port9"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set inspection-mode proxy
        set ssl-ssh-profile "deep-inspection"
        set icap-profile "Prop-Content-Filtration"
        set logtraffic all
        set nat enable
        set groups "ldap group" "AD-group"
    next
end
```

<!-- page 2954 -->
### LDAP example

In this example, an AD LDAP server and remote user group are configured. When successful user authentication occurs, FortiOS retrieves all the user information (such as the domain name) from the UserPrincipalName attribute. A packet capture is used to compare the user and domain information before and after authentication in the ICAP REQMOD message.

**To configure the LDAP authentication:**

**1.** Configure the LDAP server:

```
config user ldap
    edit "AD-ldap"
        set server "10.1.100.131"
        set cnid "cn"
        set dn "dc=fortinet-fsso,dc=com"
        set type regular
        set username "cn=Administrator,cn=users,dc=fortinet-fsso,dc=com"
        set password **********
    next
end
```

**2.** Configure the LDAP user group:

```
config user group
    edit "ldap group"
        set member "AD-ldap"
        config match
            edit 1
                set server-name "AD-ldap"
                set group-name "CN=group1,OU=Testing,DC=Fortinet-FSSO,DC=COM"
            next
            edit 2
                set server-name "AD-ldap"
                set group-name "CN=group2,OU=Testing,DC=Fortinet-FSSO,DC=COM"
            next
        end
    next
end
```

**3.** Start local traffic dump between the FortiGate and ICAP server before a user authenticates and save it in a PCAP file. **4.** Verify the PCAP file. The Fortinet-fsso.com domain appears in the ICAP REQMOD message.

<!-- page 2955 -->

**5.** Optionally, run the following command to verify WAD debugs:

```
# diagnose wad debug enable category icap
```

### FSSO example

In this example, a local FSSO agent and remote user group are configured. When successful user authentication occurs, FortiOS retrieves all the user information (such as the domain name). A packet capture is used to compare the user and domain information before and after authentication in the ICAP REQMOD message.

**To configure the FSSO authentication:**

**1.** Configure the FSSO agent:

```
config user fsso
    edit "AD-fsso"
        set server "10.1.100.199"
        set password **********
    next
end
```

**2.** Configure the FSSO user group:

```
config user group
    edit "AD-group"
        set group-type fsso-service
        set member "FORTINET-FSSO/GROUP1" "FORTINET-FSSO/GROUP2"
    next
end
```

<!-- page 2956 -->
**3.** Start local traffic dump between the FortiGate and ICAP server before a user authenticates and save it in a PCAP file. **4.** Verify the PCAP file. The fsso2022.com domain appears in the ICAP REQMOD message.

**5.** Optionally, verify the FSSO log file and search for the `get_dns_domain` lines:

```
...
06/20/2023 14:58:58 [ 1484] FortiGate connection accepted, auth OK.
06/20/2023 14:58:58 [ 1484] FortiGate:FG4H1E5819900343-root connected on socket (2004).
06/20/2023 14:58:58 [ 1484] send AUTH, len:26
06/20/2023 14:58:58 [ 1484] ready to read from socket
06/20/2023 14:58:58 [ 1484] Bytes received from FortiGate: 26
06/20/2023 14:58:58 [ 1484] process AD_INFO
06/20/2023 14:58:58 [ 1484] group filter received from FortiGate: len:26
06/20/2023 14:58:58 [ 1484] packet seq:2
06/20/2023 14:58:58 [ 1484] ad info flag:1
06/20/2023 14:58:58 [ 1484] FGT sends empty group list
06/20/2023 14:58:58 [ 1484] ready to read from socket
06/20/2023 14:58:58 [ 1484] Bytes received from FortiGate: 36
06/20/2023 14:58:58 [ 1484] packet seq:3
06/20/2023 14:58:58 [ 1484] option:00000001 ref point:00000000
06/20/2023 14:58:58 [ 1484] toFGT set to:1
06/20/2023 14:58:58 [ 1484] get_dns_domain_name:177 enable_dns_domain_name:1, netbios_domain_
name:FSSO2022
06/20/2023 14:58:58 [ 1484] get_dns_domain_name:185 dns_domain_name:FSSO2022.com
06/20/2023 14:58:58 [ 1484] send LOGON_INFO, len:187
06/20/2023 14:58:58 [ 1484] send_to_FGT() called:sock:2004 sendbuf:198f4498 sendlen:187
```

<!-- page 2957 -->
## Protocol transparency for ICAP

FortiGate incorporates the original client protocol type (such as, HTTP, HTTPS, FTP, FTPS, SFTP, and SCP) into the ICAP header through the `X-Forwarded-Proto` field, enhancing integration with FortiData as the ICAP server. This enables FortiData to have full information about the client protocol used, allowing it to enforce security according to corporate security policies.

For example, the client-side ICAP packet captures includes the `X-Forwarded-Proto` field, as follows:

```
172.016.200.200.02467-172.016.200.044.01344: RESPMOD icap://172.16.200.44:1344/ ICAP/1.0
Host: 172.16.200.44:1344
X-Client-IP: 10.1.100.11
X-Server-IP: 172.16.200.33
X-Forwarded-Proto: HTTPS
User-Agent: FortiOS v7.6.1
X-Scan-Progress-Interval: 10
Encapsulated: req-hdr=0, res-hdr=103, res-body=354
GET /icap_test/redirection.html HTTP/1.1
Host: 172.16.200.33
User-Agent: curl/7.68.0
Accept: */*
HTTP/1.1 200 OK
Date: Tue, 08 Oct 2024 22:24:36 GMT
Server: Apache/2.4.41 (Ubuntu)
Last-Modified: Tue, 20 Dec 2022 00:41:05 GMT
ETag: "al-5f037b0ec71e4"
Accept-Ranges: bytes
Content-Length: 161
Vary: Accept-Encoding
Content-Type: text/html
al
<html>
.<body>
.</script>
..<p>It is the target url of redirection on the 172.16.200.33!</p>
..<p>ICAP server has redirected the request</p>
.</body>
</html>
0
```

## Selective forwarding to ICAP server

The ICAP profile can allow the selective forwarding of only image files, such as JPEG, JPG, and PNG, to an ICAP (Internet Content Adaptation Protocol) server for OCR  (optical character recognition) scanning. When enabled, FortiGate forwards only image files that are relevant for OCR scanning to the ICAP server. This selective

<!-- page 2958 -->

forwarding applies only to image files in HTTP responses; it does not apply to image files in HTTP requests. By reducing processing time and optimizing resource usage, this feature enhances overall system efficiency.

```
config icap profile
    edit <name>
        set ocr-only {enable | disable}
    next
end
```

| **Command** | **Description** |
|---|---|
| `ocr-only {enable \| disable}` | Enable/disable only passing OCR scan requests of images files to ICAP server (default = disabled). When enabled, also enable `response` to allow FortiGate to forward images to the ICAP server. |

You cannot enable the `ocr-only` and `streaming-content-bypass` options in an ICAP profile at the same time. When `ocr-only` is enabled, the `streaming-content-bypass` option is removed from the CLI. The ocr-only feature applies only to HTTP. FTP and SCP are not supported. In addition, this feature applies only to HTTP downloads. HTTP uploads are not supported.

### Example

In this example, FortiGate acts as the ICAP client, and FortiProxy acts as the ICAP server. An ICAP profile is configured on FortiGate with *ocr-only* enabled. An ICAP server is configured on FortiProxy with the `icap-service` configured to use an image-analyzer ICAP profile.

When a client HTTP response includes an image that is of interest to OCR, FortiGate forwards only the image file to the ICAP server for OCR  scanning, and the scan results determine whether the image is passed or blocked.

When OCR scanning passes the image in the HTTP response, the image is displayed to the client, for example:

<!-- page 2959 -->

When OCR scanning blocks the image in the HTTP response, an alert message is displayed instead of the image:

Only configurations relevant to selective forwarding are described.

**To enable selective forwarding on the ICAP client:**

**1.** On FortiGate, enable `ocr-only` in the ICAP profile: In this example, `ocr-only` and `response` are enabled. Responses are enabled to allow FortiGate to forward images files to the ICAP server.

```
config icap profile
    edit "ocr"
        set request enable
        set response enable
        set ocr-only enable
        set request-server "icap_server1"
        set response-server "icap_server1"
    next
end
```

**To enable image scanning on the ICAP server:**

**1.** On FortiProxy acting as an ICAP server, create an image-analyzer ICAP profile: In this example, an image-analyzer profile named default is created.

```
config image-analyzer profile
    edit "default"
        set comment "Analyze image content"
        set alcohol-status allow
        set drugs-status allow
        set extremism-status allow
        set gambling-status allow
        set gore-status allow
        set porn-status allow
        set swim_underwear-status allow
        set weapons-status allow
        set log-option all
        set blocked-img-cache enable
        set rating-err-action block
        set optical-character-recognition enable
        set ocr-activation-threshold 100
    next
end
```

<!-- page 2960 -->
**2.** On FortiProxy, configure the ICAP service to use the image-analyzer profile: The *icap-service* is configured to use the image-analyzer profile named default.

```
config icap local-server
    edit 1
        set interface "port1"
        set incoming-ip 10.211.255.147
        set srcaddr "all"
        config icap-service
            edit 1
                set name "profile"
                set dlp-profile "default"
                set image-analyzer-profile "default"
            next
        end
    next
end
```
