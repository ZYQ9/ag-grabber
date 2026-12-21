---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Zero Trust Network Access"
title: "ZTNA configuration examples"
pages: [1938, 2087]
---

# ZTNA configuration examples

<!-- page 1938 -->

This section includes the following ZTNA configuration examples:

- ZTNA web proxy example on page 1938

- ZTNA web proxy with load balancing example on page 1952

- ZTNA web proxy with basic authentication example on page 1957

- ZTNA traffic forwarding proxy example on page 1969

- ZTNA traffic forwarding proxy with FQDN example on page 1980

- ZTNA SSH traffic forwarding proxy example on page 1987

- ZTNA application gateway with SAML authentication example on page 1996

- ZTNA application gateway with SAML and MFA using FortiAuthenticator example on page 2011

- Secure LDAP connection from FortiAuthenticator with zero trust tunnel example on page 2037

- ZTNA IP MAC based access control example on page 2037

- ZTNA IPv6 examples on page 2049

- ZTNA Zero Trust application gateway example on page 2056

- ZTNA SaaS application access control with Inline CASB on page 2056

- ZTNA application gateway with KDC to access shared drives on page 2062

- Custom replacement message for ZTNA virtual hosts on page 2069

- ZTNA single sign-on with Entra ID on page 2072

- ZTNA host usage on page 2081

## ZTNA web proxy example

In this example, a web proxy is configured to demonstrate its function as a reverse proxy on behalf of the web server it is protecting. It verifies user identity, device identity, and trust context, before granting access to the protected source.

This example shows access control that allows or denies traffic based on security posture tags. Traffic is allowed when the FortiClient endpoint is tagged as *Low Importance* using Classification tags, and denied when the endpoint is tagged with *Malicious-File-Detected*.

This example uses EMS 7.4.5, and assumes that the FortiGate EMS fabric connector is already successfully connected.

<!-- page 1939 -->

To configure ZTNA in the GUI, go to *System > Feature Visibility*. Search for and enable *Zero Trust* *Network Access*.

**To configure a Zero Trust tagging rule on the FortiClient EMS:**

**1.** Log in to the FortiClient EMS. **2.** Go to *Security Posture Tags > Tags*, and click *Create*. **3.** In the *Name* field, enter *Malicious-File-Detected*. **4.** In the *Tag Endpoint As* dropdown list, select *Malicious-File-Detected*. EMS uses this tag to dynamically group together endpoints that satisfy the rule, as well as any other rules that are configured to use this tag. **5.** Specify a *User Notification Message*, such as *Malicious File Detected*. **6.** Click *Add Rule* then configure the rule: **a.** For *OS*, select *Windows*. **b.** From the *Rule Type* dropdown list, select *File*. **c.** Enter a file name, such as *C:\virus.txt*. **d.** Click *Save*.

**7.** Click *Save*.

**To configure FortiClient EMS to share classification tags:**

This is required for the Low Importance tag to be sent to the FortiGate.

**1.** Go to *Fabric & Connectors > Fabric Devices*. **2.** Expand *Standalone devices* and hover over the FortiGate device to select the box with a pencil icon. **3.** Click *Edit*. **4.** Under *Tag Types Being Shared*, add *Classification Tags*.

<!-- page 1940 -->

**5.** Click *Update*.

**To configure a ZTNA server for HTTPS access proxy in the FortiGate GUI:**

**1.** Go to *Policy & Objects > ZTNA > Servers & Portals > Web server*. **2.** Click *Create New*. **3.** Set *Name* to *ZTNA-Webserver*. **4.** Set *Host* to the IP address or FQDN that will be used to access the webserver: webserver.ztnademo.com. **5.** Under *Connects On*, select *Create new* for ZTNA port to provide the following details: **a.** Set *Interface* to *port3*. **b.** Set *External IP* to *10.0.3.10*. **c.** Set *External port* to *9443*.

Verify that the IP address and port do not conflict with management access to the interface. Otherwise, change the IP address to another address on that subnet.

**6.** Select a certificate. Clients will be presented with this certificate when they connect to the ZTNA port.

This example uses a wildcard certificate with a Common Name (CN): *.ztnademo.com. This certificate is trusted by the endpoints which will access the ZTNA port.

**7.** Enter a name for the ZTNA port, such as *WebServer:9443*. **8.** In the *Server* section, configure the internal server settings: **a.** Switch the *Internal server IP* to *Specify*. **b.** Set *Service* to *HTTPS*. **c.** Set *IP* to the internal IP for the web server: *10.88.0.3*. **d.** Set *Port* to *9043*.

<!-- page 1941 -->

The WebServer service is running on port 9043. This configuration will translate clients accessing TCP/9443 to TCP/9043.

**9.** Click *OK*. The Web server object is listed.

<!-- page 1942 -->

**To configure simple ZTNA policies to allow and deny traffic based on security posture tags in the GUI:**

**1.** Go to *Policy & Objects > Firewall Policy*. **2.** Create a rule to deny traffic: **a.** Click *Create New*. **b.** Set *Name* to *ZTNA-Deny-Malicious*. **c.** Set *Action* to *DENY*. **d.** Set *Type* to *ZTNA*. **e.** Set *Incoming Interface* to *port3*. **f.** Set *Source* to *all*. **g.** Keep the default of Any of, and add the security posture tag *IP Malicious-File-Detected*. This tag is dynamically retrieved from EMS when you first created the Zero Trust Tagging Rule. **h.** Set *ZTNA port* to the *WebServer:9443* port created earlier. **i.** Enable *Log Violation Traffic*.

<!-- page 1943 -->

**j.** Click *OK*. **3.** Create a rule to allow traffic: **a.** Click *Create New*. **b.** Set *Name* to *ZTNA-Allow-Simple*. **c.** Set *Type* to *ZTNA*. **d.** Set *Incoming Interface* to *port3*. **e.** Set *Source* to *all*. This can also be set to specific IP addresses to only allow those addresses to connect to this HTTPS access proxy. **f.** Keep the default of *Any of*, and add the class tag IP Low. **g.** Select the *ZTNA port WebServer:9443*.

<!-- page 1944 -->

**h.** Configure the remaining options as needed. **i.** Click *OK*. **4.** On the firewall policy list, make sure that the deny rule (*ZTNA-Deny-Malicious*) is above the allow rule (*ZTNA-Allow-Simple*).

**To configure HTTPS access in the CLI:**

**1.** Configure the access proxy VIP:

```
config firewall vip
    edit "WebServer:9443"
        set type access-proxy
        set server-type https
        set extip 10.0.3.10
        set extintf "port3"
        set extport 9443
        set ssl-certificate "ztna-wildcard"
    next
end
```

**2.** Configure the virtual host:

```
config firewall access-proxy-virtual-host
    edit "WebServer9443"
        set ssl-certificate “ztna-wildcard”
        set host “webserver.ztnademo.com”
    next
end
```

**3.** Configure the web proxy:

```
config ztna web-proxy
    edit "ZTNA-Webserver"
        set vip "Webserver:9443"
        set host WebServer9443
        config api-gateway
            edit 1
                config realservers
                    edit 1
                        set ip 10.88.0.3
                        set port 9043
                    next
                end
            next
        end
    next
end
```

**4.** Configure ZTNA policies:

<!-- page 1945 -->

```
config firewall policy
    edit 1
        set name "ZTNA-Deny-Malicious"
        set srcintf "port3"
        set dstintf "any"
        set srcaddr "all"
        set dstaddr "WebServer:9443"
        set ztna-ems-tag "EMS1_ZTNA_Malicious-File-Detected"
        set schedule "always"
        set logtraffic all
    next
    edit 2
        set name "ZTNA-Allow-Simple"
        set srcintf "port3"
        set dstintf "any"
        set action accept
        set srcaddr "all"
        set dstaddr "WebServer:9443"
        set ztna-ems-tag "EMS1_CLASS_Low"
        set schedule "always"
        set logtraffic all
    next
end
```

### Testing the remote access to the HTTPS access proxy

After FortiClient EMS and FortiGate are configured, the HTTPS access proxy remote connection can be tested.

**Access allowed:**

**1.** On the remote Windows PC, open FortiClient. **2.** On the *Zero Trust Telemetry* tab, make sure that you are connected to the EMS server.

It is not necessary to configure a *ZTNA Destination* on FortiClient for the HTTPS access proxy use case. In fact, configuring a *ZTNA Destination* rule for the website may interfere with its operation.

**3.** Open a browser and enter the address of the server and the access port. When entering the FQDN, make sure that the DNS can resolve the address to the IP address of the FortiGate. In this example, webserver.ztnademo.com resolves to 10.0.3.10. **4.** The browser prompts for the client certificate to use. Select the EMS signed certificate, then click *OK*.

<!-- page 1946 -->

The certificate is in the *User Configuration* store, under *Personal > Certificates*. The details show the SN of the certificate, which matches the record on the FortiClient EMS and the FortiGate.

**5.** The client is verified by the FortiGate to authenticate your identity. **6.** The FortiGate matches your security posture by verifying your security posture tag and/or classification tag. The matching ZTNA rule allows access to the web server.

<!-- page 1947 -->

**Access denied:**

**1.** On the remote Windows PC, trigger the Zero Trust Tagging Rule by creating the file in C:\virus.txt. **2.** Verify that FortiClient has received the *Malicious-File-Detected* tag by opening FortiClient and clicking the portrait in the top left.

<!-- page 1948 -->

**3.** Open a browser and enter the address http://webserver.ztnademo.com:9443. **4.** The client is verified by the FortiGate to authenticate your identity. **5.** FortiGate checks your security posture. Because EMS has tagged the PC with the *Malicious-File-Detected* tag, it matches the *ZTNA-Deny-malicious* rule. **6.** You are denied access to the web server.

<!-- page 1949 -->

### Logs and debugs

**Access allowed:**

```
# diagnose endpoint ec-shm list
Record #0:
                IP Address = 10.0.3.2
                MAC Address = 02:09:0f:00:03:03
                MAC list =
                VDOM =
                        (-1)
                EMS serial number: FCTEMS8825007166
                EMS tenant id: 00000000000000000000000000000000
                Client cert SN: CC7378FBB48BCE5CFEB19CFC122B2C535AA50E5C
                Public IP address: 148.230.50.203
                Quarantined: no
                Online status: online
                Registration status: registered
                On-net status: off-net
                Gateway Interface:
                FortiClient version: 7.4.3
                AVDB version: 1.0
                FortiClient app signature version: 35.177
                FortiClient vulnerability scan engine version: 3.8
                FortiClient UID: 9A016B5A6E914B42AD4168C066EB04CA
                Host Name: WIN10-01
                OS Type: WIN64
                OS Version: Microsoft Windows 10 Professional Edition, 64-bit (build 19045)
                Domain: fortiad.info
                Last Login User: tsmith
                Owner: @fortiad.info
                Host Model: Standard PC (i440FX + PIIX, 1996)
                Host Manufacturer: QEMU
                CPU Model: Intel(R) Xeon(R) CPU @ 2.20GHz
                Memory Size: 8095
                AV Feature: 1
                FW Feature: 1
                WF Feature: 1
                AS Feature: 0
                VS Feature: 1
                VN Feature: 1
                Last vul message received time: Tue Mar
                                                        3 12:36:42 2026
                Last vul scanned time: Tue Mar
                                                3 17:38:36 2026
                Last vul statistic: critical=0, high=0, medium=0, low=1, info=0
                Avatar fingerprint:
                Avatar source username: Tom Smith
                Avatar source email:
                Avatar source: OS
                Phone number:
                Issued time in seconds: 1772570201
                JWT expiry time in seconds: 0 (Current time in seconds: 1772577332)
                Subscribed only: true
                Sendall: disabled
                Number of Routes: (0)
# diagnose test application fcnacd 7
#ID:0
UID:
         9A016B5A6E914B42AD4168C066EB04CA
EMS:
         FCTEMS8825007166 00000000000000000000000000000000
State:
         sysinfo:1, tag:1, tagsz:1, out-of-sync:0, ref:1
Owner:
         @fortiad.info
Cert SN: CC7378FBB48BCE5CFEB19CFC122B2C535AA50E5C
online:
         Yes
Sub TS:
         1772570201
idx:0, ttdl:1
                name:all_registered_clients
idx:3, ttdl:2
                name:Low
# diagnose wad dev query-by uid 9A016B5A6E914B42AD4168C066EB04CA FCTEMS8825007166
00000000000000000000000000000000
Attr of type=0, length=83, value(ascii)=9A016B5A6E914B42AD4168C066EB04CA
Attr of type=7, length=8, value(ascii)=Gi
Attr of type=4, length=13, value(ascii)=@fortiad.info
Attr of type=6, length=1, value(ascii)=true
Attr of type=9, length=1, value(ascii)=1
Attr of type=5, length=40, value(ascii)=CC7378FBB48BCE5CFEB19CFC122B2C535AA50E5C
Attr of type=3, length=76, value(ascii)=ZTNA_all_registered_clients_
FCTEMS882500716600000000000000000000000000000000
Attr of type=3, length=58, value(ascii)=CLASS_Low_FCTEMS882500716600000000000000000000000000000000
Response termination due to no more data
# execute log filter category 0
# execute log filter field subtype ztna
# execute log display
1: date=2026-03-03 time=14:46:14 eventtime=1772577974130406404 tz="-0800" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=64377
srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.88.0.3
dstport=9043 dstintf="port2" dstintfrole="dmz" sessionid=9174 srcuuid="b458a65a-f759-51ea-d7df-
ef2e750026d1" dstuuid="01b612e6-174a-51f1-1a3d-b3293e8efa12" service="tcp/9043"
proxyapptype="ztna-proxy" proto=6 action="accept" policyid=2 policytype="policy"
poluuid="693c3e3e-174c-51f1-3e13-715130a1a107" policyname="ZTNA-Allow-Simple" appcat="unscanned"
duration=129 gatewayid=1 realserverid=1 vip="WebServer:9443" vipincomingip=10.0.3.10
accessproxy="ZTNA-Webserver" clientdeviceid="9A016B5A6E914B42AD4168C066EB04CA"
clientdevicemanageable="manageable" clientdeviceems="FCTEMS8825007166" clientdevicetags="CLASS_
Low/ all_registered_clients" clientcert="yes" emsconnection="online" wanin=303009 rcvdbyte=303009
wanout=4424 lanin=4220 sentbyte=4220 lanout=305716 fctuid="9A016B5A6E914B42AD4168C066EB04CA"
```

<!-- page 1951 -->
**Access denied:**

```
# diagnose test application fcnacd 7
#ID:0
UID:
         9A016B5A6E914B42AD4168C066EB04CA
EMS:
         FCTEMS8825007166 00000000000000000000000000000000
State:
         sysinfo:1, tag:1, tagsz:1, out-of-sync:0, ref:1
Owner:
         @fortiad.info
Cert SN: CC7378FBB48BCE5CFEB19CFC122B2C535AA50E5C
online:
         Yes
Sub TS:
         1772570201
idx:0, ttdl:1
                name:all_registered_clients
idx:1, ttdl:1
                name:Malicious-File-Detected
idx:3, ttdl:2
                name:Low
# diagnose wad dev query-by uid 9A016B5A6E914B42AD4168C066EB04CA FCTEMS8825007166
00000000000000000000000000000000
Attr of type=0, length=83, value(ascii)=9A016B5A6E914B42AD4168C066EB04CA
Attr of type=7, length=8, value(ascii)=di
Attr of type=4, length=13, value(ascii)=@fortiad.info
Attr of type=6, length=1, value(ascii)=true
Attr of type=9, length=1, value(ascii)=1
Attr of type=5, length=40, value(ascii)=CC7378FBB48BCE5CFEB19CFC122B2C535AA50E5C
Attr of type=3, length=76, value(ascii)=ZTNA_all_registered_clients_
FCTEMS882500716600000000000000000000000000000000
Attr of type=3, length=77, value(ascii)=ZTNA_Malicious-File-Detected_
FCTEMS882500716600000000000000000000000000000000
Attr of type=3, length=58, value(ascii)=CLASS_Low_FCTEMS882500716600000000000000000000000000000000
Response termination due to no more data
# execute log filter category 0
# execute log filter field subtype ztna
# execute log display
1: date=2026-03-03 time=14:48:40 eventtime=1772578119728445929 tz="-0800" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=64396
srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.0.3.10
dstport=9443 dstintf="root" dstintfrole="undefined" sessionid=9280 srcuuid="b458a65a-f759-51ea-
d7df-ef2e750026d1" dstuuid="01b612e6-174a-51f1-1a3d-b3293e8efa12" service="tcp/9443"
proxyapptype="ztna-proxy" proto=6 action="deny" policyid=1 policytype="policy" poluuid="393a561c-
174c-51f1-cdd1-442746c0ffc3" policyname="ZTNA-Deny-Malicious" appcat="unscanned" duration=0
vip="WebServer:9443" vipincomingip=10.0.3.10 clientdeviceid="9A016B5A6E914B42AD4168C066EB04CA"
clientdevicemanageable="manageable" clientdeviceems="FCTEMS8825007166" clientdevicetags="CLASS_
Low/Malicious-File-Detected/ all_registered_clients" clientcert="yes" emsconnection="online"
wanin=0 rcvdbyte=0 wanout=0 lanin=3773 sentbyte=3773 lanout=4524
fctuid="9A016B5A6E914B42AD4168C066EB04CA" msg="Traffic denied because proxy-policy action is deny.
Matched tag: EMS1_ZTNA_Malicious-File-Detected" crscore=30 craction=131072 crlevel="high"
```

<!-- page 1952 -->
## ZTNA web proxy with load balancing example

This example expands on the ZTNA web proxy example on page 1938 example, adding a second webserver that is to be load balanced for webserver.ztnademo.com requests and has health checks enabled. Configure the ZTNA web proxy example before continuing.

**To add a second webserver as a real server in the existing web proxy:**

It is not possible to configure a second real server for a web proxy in the GUI and, after configuring the second real server in the CLI, you cannot make further edits to the server in the GUI.

```
config ztna web-proxy
    edit "ZTNA-Webserver"
        set vip "Webserver:9443"
        set host "WebServer9443"
        config api-gateway
            edit 1
                config realservers
                    edit 1
                        set health-check enable
                    next
                    edit 2
                        set ip 10.88.0.4
                        set port 9043
                        set health-check enable
                    next
                end
                set ldb-method round-robin
            next
        end
    next
end
```

<!-- page 1953 -->
**To verify that load balancing is working :**

**1.** On the remote Windows PC, open a browser and enter the address of the server and the access port.

**2.** Refresh the page to load the second server.

<!-- page 1954 -->

These webservers are configured to display their hostname at the bottom of the page. You may need to verify server load balancing using packet capture on the FortiGate or by reviewing the ZTNA logs.

**3.** Close the browser to complete the session and generate a log. Note that only one log will be generated, and it will reflect the second server accessed. To generate a second log, connect to the ZTNA web proxy a second time.

<!-- page 1955 -->

```
execute log filter category 0
execute log filter field subtype ztna
execute log display
1: date=2026-05-08 time=07:25:22 eventtime=1778211337861311393 tz="-0700" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=52396
srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.88.0.4
dstport=9043 dstintf="port2" dstintfrole="dmz" sessionid=36144 srcuuid="b458a65a-f759-51ea-
d7df-ef2e750026d1" service="tcp/9043" proxyapptype="ztna-proxy" proto=6 action="accept"
policyid=2 policytype="policy" poluuid="b77e7abe-4a8a-51f1-54f1-b73a574438e0"
policyname="ZTNA-Allow-Simple" appcat="unscanned" duration=136 gatewayid=1 realserverid=2
vip="WebServer:9443" vipincomingip=10.0.3.10 accessproxy="ZTNA-Webserver" ztnaproxytype="ztna-
web" clientdevicemanageable="manageable" clientcert="yes" wanin=513933 rcvdbyte=513933
wanout=8068 lanin=4551 sentbyte=4551 lanout=514704
2: date=2026-05-08 time=07:23:49 eventtime=1778211775251735907 tz="-0700" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=52425
srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.88.0.3
dstport=9043 dstintf="port2" dstintfrole="dmz" sessionid=36410 srcuuid="b458a65a-f759-51ea-
d7df-ef2e750026d1" service="tcp/9043" proxyapptype="ztna-proxy" proto=6 action="accept"
policyid=2 policytype="policy" poluuid="b77e7abe-4a8a-51f1-54f1-b73a574438e0"
policyname="ZTNA-Allow-Simple" appcat="unscanned" duration=131 gatewayid=1 realserverid=1
vip="WebServer:9443" vipincomingip=10.0.3.10 accessproxy="ZTNA-Webserver" ztnaproxytype="ztna-
web" clientdevicemanageable="manageable" clientcert="yes" wanin=503831 rcvdbyte=503831
wanout=7485 lanin=4476 sentbyte=4476 lanout=504533
```

**To check the health status of both servers:**

```
# diagnose wad ztna-web-proxy health-check status
Link Monitor: ZP-ZTNA-Webserver-1-1, Status: alive, Server num(1), cfg_version=0 Flags=0x1 init,
Create time: Fri May
                      8 07:30:57 2026
VRF: 0
Interval: 1000 ms
Service-detect: disable
Diffservcode: 000000
Class-ID: 0
Transport-Group: 0
Class-ID: 0
  Peer: 10.88.0.3(10.88.0.3)
        protocol: ping(9043), state: alive
                Latency(Min/Max/Avg): 0.640/2.001/0.854 ms
                Jitter(Min/Max/Avg): 0.003/1.229/0.211 ms
                Packet lost: 0.000%
                MOS: 4.404
                Number of out-of-sequence packets: 0
                Fail Times(0/5)
                Packet sent: 729, received: 729, Sequence(sent/rcvd/exp): 730/730/731
Link Monitor: ZP-ZTNA-Webserver-1-2, Status: alive, Server num(1), cfg_version=0 Flags=0x1 init,
Create time: Fri May
                      8 07:30:57 2026
VRF: 0
Interval: 1000 ms
Service-detect: disable
Diffservcode: 000000
Class-ID: 0
Transport-Group: 0
Class-ID: 0
  Peer: 10.88.0.4(10.88.0.4)
        protocol: ping(9043), state: alive
                Latency(Min/Max/Avg): 0.522/3.145/0.812 ms
                Jitter(Min/Max/Avg): 0.001/2.470/0.328 ms
                Packet lost: 0.000%
                MOS: 4.404
                Number of out-of-sequence packets: 0
                Fail Times(0/5)
                Packet sent: 729, received: 729, Sequence(sent/rcvd/exp): 730/730/731
```

<!-- page 1956 -->
**To verify that the health check status will remove dead servers from the load balancing:**

**1.** Make one of the servers unavailable. In this example, a blackhole route for that host is configured:

```
config router static
    edit 0
        set dst 10.88.0.3/32
        set blackhole enable
    next
end
```

**2.** Review the health-check status for server status:

```
# diagnose wad ztna-web-proxy health-check status
Link Monitor: ZP-ZTNA-Webserver-1-1, Status: dead, Server num(1), cfg_version=0 Flags=0x1
init, Create time: Fri May
                            8 07:30:57 2026
VRF: 0
Interval: 1000 ms
Service-detect: disable
Diffservcode: 000000
Class-ID: 0
Transport-Group: 0
Class-ID: 0
  Peer: 10.88.0.3(10.88.0.3)
        protocol: ping(9043), state: dead
                Packet lost: 5.000%
                MOS: 4.041
                Number of out-of-sequence packets: 0
                Recovery times(0/5) Fail Times(0/5)
                Packet sent: 941, received: 935, Sequence(sent/rcvd/exp): 942/936/937
Link Monitor: ZP-ZTNA-Webserver-1-2, Status: alive, Server num(1), cfg_version=0 Flags=0x1
init, Create time: Fri May
                            8 07:30:57 2026
VRF: 0
Interval: 1000 ms
Service-detect: disable
Diffservcode: 000000
Class-ID: 0
Transport-Group: 0
Class-ID: 0
  Peer: 10.88.0.4(10.88.0.4)
        protocol: ping(9043), state: alive
                Latency(Min/Max/Avg): 0.516/2.041/0.801 ms
                Jitter(Min/Max/Avg): 0.005/1.172/0.213 ms
                Packet lost: 0.000%
                MOS: 4.404
                Number of out-of-sequence packets: 0
                Fail Times(0/5)
                Packet sent: 941, received: 941, Sequence(sent/rcvd/exp): 942/942/943
```

<!-- page 1957 -->
**3.** Verify that webserver01 is no longer an option for ZTNA users to access via load balancing: **a.** Connect to the webserver.ztnademo.com:9443 as you did previously. After accepting the certificate, webserver02 will load. **b.** After refreshing several times, only webserver02 is displayed. Similarly, opening new connections will always return webserver02. **4.** Review the logs to confirm your findings, particularly if the webpage served does not uniquely identify the server that provided it: **a.** This example shows multiple connections to webserver.ztnademo.com. Note that all the connections are to 10.88.0.4:

**b.** If not for the health-check removing the server from load-balancing, users would receive an unreachable/gateway timeout error (504).

## ZTNA web proxy with basic authentication example

This example expands on the ZTNA web proxy example on page 1938 example, adding LDAP authentication to the ZTNA rule. Users are allowed based on passing the client certificate authentication check, user authentication, and security posture check.

<!-- page 1958 -->

Users that are in the AD security group *ALLOWED-VPN* are allowed access to the access proxy. Users that are not part of this security group are not allowed access.

This example assumes that the FortiGate EMS fabric connector is already successfully connected.

LDAP/Active Directory Users and Groups:

- Domain: fortiad.info

- Users (Groups):

- tsmith (Domain Users, Remote-Allowed)

- lhansen (Domain Users)

**To configure a secure connection to the LDAP server in the GUI:**

**1.** Go to *User & Authentication > LDAP Servers* and click *Create New*. **2.** Configure the following settings:

| **Name** | LDAP-fortiad |
|---|---|
| **Server IP/Name** | 10.88.0.1 |
| **Server Port** | 636 |
| **Common Name Identifier** | sAMAccountName |
| **Distinguished Name** | dc=fortiad,dc=info |
| **Exchange server** | Disabled |
| **Bind Type** | Regular Enter the *Username* and *Password* for LDAP binding and lookup. |
| **Protocol** | LDAPS |
| **Certificate** | Enable and select the CA certificate to validate the server certificate. |
| **Server identity check** | Optionally, enable to verify the domain name or IP address against the server certificate. |

<!-- page 1959 -->

**3.** Click *Test Connectivity* to verify the connection to the server. **4.** Click *OK*.

**To configure a secure connection to the LDAP server in the CLI:**

```
config user ldap
    edit "LDAP-fortiad"
        set server "10.88.0.1"
        set cnid "sAMAccountName"
        set dn "dc=fortiad,dc=info"
        set type regular
        set username "fortiad\\Administrator"
        set password <password>
        set secure ldaps
        set ca-cert "CA_Cert_1"
        set port 636
    next
end
```

**To configure a remote user group from the LDAP server in the GUI:**

**1.** Go to *User & Authentication > User Groups* and click *Create New*. **2.** Set the name to *LDAP-Remote-Allowed-Group*. **3.** Set *Type* to *Firewall*. **4.** In the *Remote Groups* table click *Add*: **a.** Set *Remote Server* to *LDAP-fortiad*. **b.** Locate the *Remote-Allowed* group, right-click on it, and click *Add Selected*. **c.** Click *OK*.

<!-- page 1960 -->

**5.** Click *OK*.

**To configure a remote user group from the LDAP server in the CLI:**

```
config user group
    edit "LDAP-Remote-Allowed-Group"
        set member "LDAP-fortiad"
        config match
            edit 1
                set server-name "LDAP-fortiad"
                set group-name "CN=Remote-Allowed,CN=Users,DC=fortiad,DC=info"
            next
        end
    next
end
```

### Authentication scheme and rules

After the LDAP server and user group have been configured, an authentication scheme and rule must be configured.

<!-- page 1961 -->

To configure authentication schemes and rules in the GUI, go to *System > Feature Visibility*. Search for and enable *Explicit Proxy*.

### Authentication scheme

The authentication scheme defines the method of authentication that is applied. In this example, basic HTTP authentication is used so that users are prompted for a username and password the first time that they connect to a website through the HTTPS access proxy.

**To configure an authentication scheme in the GUI:**

**1.** Go to *Policy & Objects > Authentication* and select the *Authentication Schemes* tab. **2.** Click *Create New*. **3.** Set the name to *ZTNA-Auth-scheme*. **4.** Set *Method* to *Basic*. **5.** Set *User database* to *Other* and select *LDAP-fortiad* as the LDAP server.

**6.** Click *OK*.

**To configure an authentication scheme in the CLI:**

```
config authentication scheme
    edit "ZTNA-Auth-scheme"
        set method basic
        set user-database "LDAP-fortiad"
    next
end
```

<!-- page 1962 -->
### Authentication rule

The authentication rule defines the proxy sources and destination that require authentication, and what authentication scheme is applied. In this example, active authentication through the basic HTTP prompt is used and applied to all sources.

**To configure an authentication rule in the GUI:**

**1.** Go to *Policy & Objects > Authentication > Authentication Rules* and click *Create New*. **2.** Set the name to *ZTNA-Auth-rule*. **3.** Set *Source Address* to *all*. **4.** Set *Incoming interface* to *port3*. **5.** Set *Protocol* to *HTTP*. **6.** Enable *Authentication Scheme* and select *ZTNA-Auth-scheme*.

**7.** Click *OK*.

<!-- page 1963 -->

**To configure an authentication rule in the CLI:**

```
config authentication rule
    edit "ZTNA-Auth-rule"
        set srcintf "port3"
        set srcaddr "all"
        set active-auth-method "ZTNA-Auth-scheme"
    next
end
```

### Applying the user group to a ZTNA policy

A user or user group must be applied to the ZTNA policy that you need to control user access to. The authenticated user from the authentication scheme and rule must match the user or user group in the ZTNA policy.

In this example, the user group is applied to the two simple ZTNA policies that were configured in ZTNA web proxy example on page 1938.

**To apply a user group to the simple ZTNA policies in the GUI:**

**1.** Go to *Policy & Objects > Firewall Policy*. **2.** Edit the *ZTNA-Deny-Malicious* rule. **3.** In the *Source & Destination* section, set *User/group* to *LDAP-Remote-Allowed-Group*. **4.** Click *OK*. **5.** Edit the *ZTNA-Allow-Simple* rule. **6.** In the *Source & Destination* section, set *User/group* to *LDAP-Remote-Allowed-Group*.

<!-- page 1964 -->

**7.** Click *OK*.

**To apply a user group to the simple ZTNA policies in the CLI:**

```
config firewall policy
     edit 1
        set name "ZTNA-Deny-Malicious"
        set srcintf "port3"
        set dstintf "any"
        set srcaddr "all"
        set dstaddr "WebServer:9443"
        set ztna-ems-tag "EMS1_ZTNA_Malicious-File-Detected"
        set schedule "always"
        set logtraffic all
        set groups "LDAP-Remote-Allowed-Group"
    next
    edit 2
        set name "ZTNA-Allow-Simple"
        set srcintf "port3"
        set dstintf "any"
        set action accept
        set srcaddr "all"
        set dstaddr "WebServer:9443"
        set ztna-ems-tag "EMS1_CLASS_Low"
        set schedule "always"
        set logtraffic all
        set groups "LDAP-Remote-Allowed-Group"
    next
end
```

<!-- page 1965 -->
For configuration examples using full ZTNA policy, see Configure a ZTNA policy on page 1860.

### Testing remote access to the HTTPS access proxy with user authentication

### Scenario 1: access allowed - user tsmith

**1.** On a remote Windows PC, open the FortiClient app, select the *Zero Trust Telemetry* tab, and confirm that you are connected to the EMS server.

It is not necessary to configure a *ZTNA Destination* on the FortiClient for the HTTPS access proxy use case. In fact, configuring a *ZTNA Destination* rule for the website may interfere with its operation.

**2.** In a browser, enter the address of the server and the access port. If entering an FQDN, make sure that DNS can resolve the address to the IP address of the FortiGate. In this example, *webserver.ztnademo.com* resolves to 10.0.3.10. **3.** When the browser asks for the client certificate to use, select the EMS signed certificate, then click *OK*. The client certificate is verified by the FortiGate to authenticate your identity. **4.** When prompted, enter the username *tsmith* and the password, and click *Sign in*. As *tsmith* is a member of the *Remote-Allowed-Group* group in Active Directory, it will match the *LDAP-* *Remote-Allowed-Group* user group. After the user authentication passes, the FortiGate performs a posture check on the ZTNA group. When that passes, you are allowed access to the website.

**To verify the results:**

```
#
   diagnose firewall auth list
 10.0.3.2, tsmith
        type: fw, id: 0, duration: 31, idled: 13
        expire: 287, allow-idle: 300
        packets: in 8 out 7, bytes: in 1164 out 1080
        group_id: 4 3
        group_name: LDAP-Administrator LDAP-Remote-Allowed-Group
----- 1 listed, 0 filtered ------
# diagnose test app fcnacd 7
#ID:0
UID:
         9A016B5A6E914B42AD4168C066EB04CA
EMS:
         FCTEMS8825007166 00000000000000000000000000000000
State:
         sysinfo:1, tag:1, tagsz:1, out-of-sync:0, ref:1
Owner:
         @fortiad.info
Cert SN: CC7378FBB48BCE5CFEB19CFC122B2C535AA50E5C
online:
         Yes
Sub TS:
         1772570201
idx:0, ttdl:1
                name:all_registered_clients
idx:1, ttdl:1
                name:Critical-Vulnerability
idx:3, ttdl:2
                name:Low
```

<!-- page 1966 -->
The `user_name` is the windows log in username learned by FortiClient. It might not match the username used in firewall user authentication.

```
# execute log filter category 0
# execute log filter field subtype ztna
# execute log display
1: date=2026-03-04 time=07:34:42 eventtime=1772638482258291129 tz="-0800" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=1314 srcintf="port3"
srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.88.0.3 dstport=9043
dstintf="port2" dstintfrole="dmz" sessionid=22480 srcuuid="b458a65a-f759-51ea-d7df-ef2e750026d1"
dstuuid="01b612e6-174a-51f1-1a3d-b3293e8efa12" service="tcp/9043" proxyapptype="ztna-proxy"
proto=6 action="accept" policyid=2 policytype="policy" poluuid="693c3e3e-174c-51f1-3e13-
715130a1a107" policyname="ZTNA-Allow-Simple" appcat="unscanned" duration=131 user="tsmith"
group="LDAP-Remote-Allowed-Group" authserver="LDAP-fortiad" gatewayid=1 realserverid=1
vip="WebServer:9443" vipincomingip=10.0.3.10 accessproxy="ZTNA-Webserver"
clientdeviceid="9A016B5A6E914B42AD4168C066EB04CA" clientdevicemanageable="manageable"
clientdeviceems="FCTEMS8825007166" clientdevicetags="CLASS_Low/all_registered_clients"
clientcert="yes" emsconnection="online" wanin=303009 rcvdbyte=303009 wanout=4469 lanin=4247
sentbyte=4247 lanout=340700 fctuid="9A016B5A6E914B42AD4168C066EB04CA"
```

### Scenario 2: access denied – user lhansen

**1.** If scenario 1 has just been tested, log in to the FortiGate and deauthenticate the user: **a.** Go to *Dashboard > Assets & Identities > Firewall Users* and select the *Proxy* table. **b.** Right-click on the user *tsmith* and select deauthenticate.

<!-- page 1967 -->

**2.** On a remote Windows PC, open the FortiClient app, select the *Zero Trust Telemetry* tab, and confirm that you are connected to the EMS server. **3.** In a browser, enter the address *webserver.ztnademo.com*. **4.** When the browser asks for the client certificate to use, select the EMS signed certificate, then click *OK*. This option might not appear if you have already selected the certificate when testing scenario 1. The client certificate is verified by the FortiGate to authenticate your identity. **5.** When prompted, enter the username *lhansen* and the password, and click *Sign in*. As *lhansen* is not a member of the *Remote-Allowed* group in Active Directory, it will not match the *LDAP-* *Remote-Allowed-Group* user group. Because no other policies are matched, this user is implicitly denied

<!-- page 1968 -->

**To verify the results:**

Go to *Dashboard > Assets & Identities > Firewall Users* and select the *Proxy* table. Confirm that user *lhansen* is listed, but no applicable user group is returned.

<!-- page 1969 -->

```
# execute log display
1: date=2026-03-04 time=07:41:25 eventtime=1772638885574732337 tz="-0800" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=1355 srcintf="port3"
srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.0.3.10 dstport=9443
dstintf="root" dstintfrole="undefined" sessionid=22618 srcuuid="b458a65a-f759-51ea-d7df-
ef2e750026d1" dstuuid="01b612e6-174a-51f1-1a3d-b3293e8efa12" service="tcp/9443"
proxyapptype="ztna-proxy" proto=6 action="deny" policyid=0 policytype="proxy-policy"
appcat="unscanned" duration=61 user="lhansen" authserver="LDAP-fortiad" vip="WebServer:9443"
vipincomingip=10.0.3.10 clientdeviceid="9A016B5A6E914B42AD4168C066EB04CA"
clientdevicemanageable="manageable" clientdeviceems="FCTEMS8825007166" clientdevicetags="CLASS_
Low/all_registered_clients" clientcert="yes" emsconnection="online" wanin=0 rcvdbyte=0 wanout=0
lanin=3866 sentbyte=3866 lanout=39507 fctuid="9A016B5A6E914B42AD4168C066EB04CA" msg="Traffic
denied because failed to match a policy or proxy-policy" crscore=30 craction=131072 crlevel="high"
```

## ZTNA traffic forwarding proxy example

In this example, a traffic forwarding proxy (TFP) is configured to demonstrate an HTTPS reverse proxy that forwards TCP traffic to the designated resource. The access proxy tunnels TCP traffic between the client and the FortiGate over HTTPS, and forwards the TCP traffic to the protected resource. It verifies user identity, device identity, and trust context, before granting access to the protected source.

The TFP supports communication between the client and the access proxy without SSL/TLS encryption. The connection still begins with a TLS handshake. The client uses the HTTP 101 response to switch protocols and remove the HTTPS stack. Further end to end communication between the client and server are encapsulated in the specified TCP port, but not encrypted by the access proxy. This improves performance by reducing the overhead of encrypting an already secured underlying protocol, such as RDP, SSH, or FTPS. Users should still enable the encryption option for end to end protocols that are insecure.

In this example, RDP (Remote Desktop Protocol) and SMB (Server Message Block) protocol access are configured to one server, and SSH access to the other server. Encryption is disabled for RDP and SSH, and enabled for SMB.

FortiClient (Windows) must be running 7.0.3 or later to detect SMB.

You cannot use ZTNA connection rules and TCP forwarding on a Windows 7 endpoint.

This example assumes that the FortiGate EMS fabric connector is already successfully connected.

<!-- page 1970 -->

**To configure the ZTNA server for TFP in the GUI:**

**1.** Go to *Policy & Objects > ZTNA > Traffic Forwarding > Traffic Forwarding Server*. **2.** Click *Create new*. **3.** Set *Name* to *ZTNA-tcp-server*. **4.** Set *Host* to *10.0.3.11*. **5.** Set *ZTNA port* to *Create new* and configure the port:

| **Option** | **Value** |
|---|---|
| *Interface* | port3 |
| *IP address* | 10.0.3.11 |
| *Port* | 8443 |
| *Default certificate* | This example uses a wildcard certificate with a Common Name (CN): *.ztnademo.com. This certificate is trusted by the endpoints which will access the ZTNA port. |
| *Name* | TCPserver:8443 |

Verify that the IP address and port do not conflict with management access to the interface. Otherwise, change the IP address to another address on that subnet.

**6.** Click *OK* to save the traffic forwarding server. **7.** Select the *Destination* view to define a destination. **8.** Click *Create new*. **9.** Configure the ZTNA destination:

| **Option** | **Value** |
|---|---|
| *Name* | FortiAnalyzer |
| *Type* | On-premise |
| *Address* | Use the dropdown and then the + button to define a new address object with: 10.88.0.2/32. |
| *Port* | 22 |
| *Protocol* | TCP |

<!-- page 1971 -->

**10.** Click *OK* to save the ZTNA destination. **11.** Click *Create New* again to define a second destination for the winserver server at 10.88.0.1 with ports 445 and 3389 to correspond to SMB and RDP:

| **Option** | **Value** |
|---|---|
| *Name* | Winserver |
| **Option** | **Value** |
| *Type* | On-premise |
| *Address* | Use the dropdown and then the + button to define a new address object with: 10.88.0.1/32. |
| *Port* | 445 It is not possible to specify two non-consecutive ports for a destination in the GUI. The second port, 3389, must be appended using the CLI. |

> It is not possible to specify two non-consecutive ports for a destination in the GUI. The second port, 3389, must be appended using the CLI.

| *Protocol* | TCP |
|---|---|

<!-- page 1972 -->

**12.** Click *OK* to save the ZTNA destination. **13.** Use the CLI to add the second port:

```
config ztna destination
     edit "Winserver"
        set mappedport 445 3389
     next
 end
```

**To configure a simple ZTNA policy to allow traffic to the TCP access proxy in the GUI:**

**1.** Go to *Policy & Objects > Firewall Policy*, and click *Create New*. **2.** Set *Name* to *ZTNA_remote*. **3.** Set *Type* to *ZTNA*. **4.** Set *Incoming Interface* to *port3*. **5.** Set *Source* to *all*. **6.** Set *ZTNA port* to *TCPserver:8443*.

<!-- page 1973 -->

**7.** Set *ZTNA destination* to *FortiAnalyzer* and *Winserver*. **8.** Set *Log allowed traffic* to *All sessions*. **9.** Configure the remaining options as needed.

**10.** Click *OK*.

<!-- page 1974 -->

**To configure a ZTNA traffic forwarding proxy in the CLI:**

**1.** Configure the access proxy VIP:

```
config firewall vip
    edit "TCPserver:8443"
        set type access-proxy
        set server-type https
        set extip 10.0.3.11
        set extintf "port3"
        set extport 8443
        set ssl-certificate "ztna-wildcard"
    next
end
```

**2.** Configure the destinations:

```
config ztna destination
    edit "Winserver"
        set address "Winserver"
        set mappedport 445 3389
        set protocol TCP
    next
    edit "FortiAnalyzer"
        set address "FortiAnalyzer"
        set mappedport 22
        set protocol TCP
    next
end
```

**3.** Configure the virtual host:

```
config firewall access-proxy-virtual-host
     edit "10.0.3.11_host"
         set ssl-certificate “ztna-wildcard”
         set host “10.0.3.11”
     next
 end
```

The virtual host is configured automatically when specifying the Host field during the Traffic Forwarding Server creation.

**4.** Configure the traffic forward proxy:

```
config ztna traffic-forward-proxy
    edit "ZTNA-tcp-server"
        set vip "TCPserver:8443"
        set host "10.0.3.11_host"
    next
end
```

**5.** Configure Firewall Address Objects and ZTNA policy:

<!-- page 1975 -->

```
config firewall address
     edit "FortiAnalyzer"
         set subnet 10.88.0.2 255.255.255.255
     next
     edit "Winserver"
         set subnet 10.88.0.1 255.255.255.255
     next
end
config firewall policy
    edit 1
        set name "ZTNA_remote"
        set srcintf "port3"
        set dstintf "any"
        set action accept
        set srcaddr "all"
        set dstaddr "TCPserver:8443"
        set ztna-destination "FortiAnalyzer" "Winserver"
        set schedule "always"
        set logtraffic all
        set nat enable
    next
end
```

### Test the connection to the access proxy

Before connecting, users must have a ZTNA connection rule in FortiClient. This will be configured using EMS.

**To create a ZTNA Destination in EMS:**

**1.** Go to *Endpoint Profiles > ZTNA Destinations*. **2.** Select the required profile, or create a new one. **3.** Set *Name* to the desired name. **4.** In the *Rules* section click *Add*. Two ZTNA applications should populate that were learned from the FortiGate.

**5.** Select both applications then click *Finish*. The two destinations now appear as rule entries. **6.** Click *Save* to save the ZTNA Destinations profile.

<!-- page 1976 -->

**7.** Ensure that this profile is applied to the endpoint policy assigned to the remote endpoint. After some time, the FortiClient will receive the profile update and the configuration will appear under the ZTNA DESTINATION tab on FortiClient.

**To test the access proxy:**

**1.** Test SSH connectivity to the FortiAnalyzer by opening a SSH client, such as PowerShell:

```
ssh admin@10.88.0.2
```

**2.** If it is the first time that you are connecting, accept the ECDSA key fingerprint of the FortiAnalyzer.

<!-- page 1977 -->

**3.** Test RDP by opening the Remote Desktop Connection application and providing the address to RDP to (10.88.0.1) and the username and password:

<!-- page 1978 -->

<!-- page 1979 -->

**4.** Test SMB access by opening File Explorer and entering `\\10.88.0.1\Home`:

### Logs

```
# execute log filter category 0
# execute log filter field subtype ztna
# execute log display
```

<!-- page 1980 -->
**SSH:**

```
1: date=2026-03-05 time=10:05:32 eventtime=1772733931608530952 tz="-0800" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=3638 srcintf="port3"
srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.88.0.2 dstport=22
dstintf="port2" dstintfrole="dmz" sessionid=40549 srcuuid="b458a65a-f759-51ea-d7df-ef2e750026d1"
dstuuid="488b7d46-17ea-51f1-0341-09c9959801a7" service="SSH" proxyapptype="ztna-proxy" proto=6
action="accept" policyid=1 policytype="policy" poluuid="33483cfe-18bb-51f1-bede-ba49af71cc72"
policyname="ZTNA_remote" appcat="unscanned" duration=50 vip="TCPserver:8443"
vipincomingip=10.0.3.11 accessproxy="ZTNA-tcp-server" ztnadestination="FortiAnalyzer"
clientdevicemanageable="manageable" clientcert="yes" wanin=2917 rcvdbyte=2917 wanout=2301
lanin=4270 sentbyte=4270 lanout=6046
```

Logs will not generate until the session is complete. Exit the SSH session by pressing *Ctrl+C*.

**RDP:**

```
11: date=2026-03-05 time=10:10:54 eventtime=1772734254005541566 tz="-0800" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=3649 srcintf="port3"
srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.88.0.1 dstport=3389
dstintf="port2" dstintfrole="dmz" sessionid=40642 srcuuid="b458a65a-f759-51ea-d7df-ef2e750026d1"
dstuuid="488b7d46-17ea-51f1-0341-09c9959801a7" service="RDP" proxyapptype="ztna-proxy" proto=6
action="accept" policyid=1 policytype="policy" poluuid="33483cfe-18bb-51f1-bede-ba49af71cc72"
policyname="ZTNA_remote" appcat="unscanned" duration=39 vip="TCPserver:8443"
vipincomingip=10.0.3.11 accessproxy="ZTNA-tcp-server" ztnadestination="Winserver"
clientdevicemanageable="manageable" clientcert="yes" wanin=320490 rcvdbyte=320490 wanout=73972
lanin=75943 sentbyte=75943 lanout=323619
```

**SMB:**

```
2: date=2026-03-05 time=10:41:51 eventtime=1772736111610076560 tz="-0800" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=3728 srcintf="port3"
srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.88.0.1 dstport=445
dstintf="port2" dstintfrole="dmz" sessionid=41351 srcuuid="b458a65a-f759-51ea-d7df-ef2e750026d1"
dstuuid="488b7d46-17ea-51f1-0341-09c9959801a7" service="SMB" proxyapptype="ztna-proxy" proto=6
action="accept" policyid=1 policytype="policy" poluuid="33483cfe-18bb-51f1-bede-ba49af71cc72"
policyname="ZTNA_remote" appcat="unscanned" duration=0 vip="TCPserver:8443"
vipincomingip=10.0.3.11 accessproxy="ZTNA-tcp-server" ztnadestination="Winserver"
clientdevicemanageable="manageable" clientcert="yes" wanin=0 rcvdbyte=0 wanout=0 lanin=1970
sentbyte=1970 lanout=3129
```

## ZTNA traffic forwarding proxy with FQDN example

When defining ZTNA connection rules on FortiClient for TCP forwarding, it is sometimes desirable to configure the destination host address as an FQDN address instead of an IP address. Since the real servers are often servers in the corporate network, this layer of obfuscation prevents internal IPs from easily leaking to the public, and also makes the destination more easily recognizable by the end users.

<!-- page 1981 -->

One obstacle to overcome is getting remote hosts to resolve an internal FQDN that is typically only resolvable by an internal DNS in the corporate network. This can be solved with the following:

**1.** When an FQDN address is added in FortiClient’s ZTNA Destination, FortiClient will intercept connections destined for the FQDN address and replace the destination with a special IP address (such as 10.235.0.1). **2.** FortiClient listens to any traffic destined for the FQDN and its port and forwards the traffic using the TCP forwarding URL with FQDN to the ZTNA application gateway. **3.** The ZTNA application gateway will resolve the FQDN, matching the traffic to the ZTNA real server configuration with the same domain and address. **4.** If a valid ZTNA real server entry is found, traffic is forwarded to the real server.

### Example

In this example, a FortiAnalyzer in the internal network is added to the FortiGate access proxy for TCP forwarding. A ZTNA Destination is configured on the FortiClient, with the destination host field pointing to the FQDN addresses of the internal servers. The FQDN address is also resolvable by the FortiGate and the same FQDN is used in the real server mapping.

This example assumes that the FortiGate EMS Fabric connector is already successfully connected.

This features requires a minimum FortiClient and FortiClient EMS version of 7.0.3.

**To configure the TCP forwarding proxy:**

**1.** Go to *Policy & Objects > ZTNA > Traffic Forwarding > Traffic Forwarding Server*. **2.** Click *Create new*. **3.** Set *Name* to *10.0.3.11*. **4.** Set *Host* to *10.0.3.11*. This address must exactly match the Proxy Gateway configured on the FortiClient. It is not possible to use a FQDN or hostname that would resolve to the Proxy Gateway IP address. **5.** Set *ZTNA port* to *Create new* and configure the port:

| **Option** | **Value** |
|---|---|
| *Interface* | port3 |
| *IP address* | 10.0.3.11 |
| *Port* | 9043 |
| *Default certificate* | This example uses a wildcard certificate with a Common Name (CN): **.ztnademo.com*. |
| **Option** | **Value** |
|  | This certificate is trusted by the endpoints which will access the ZTNA port. |
| *Name* | 10.0.3.11:9043 |

<!-- page 1982 -->

Verify that the IP address and port do not conflict with management access to the interface. Otherwise, change the IP address to another address on that subnet.

**6.** Click *OK* to save the traffic forwarding server. **7.** Select the *Destination* view to define a destination. **8.** Click *Create new*. **9.** Configure the ZTNA destination:

| **Option** | **Value** |
|---|---|
| *Name* | FortiAnalyzer |
| *Type* | On-premise |
| *Address* | Use the dropdown and then the + button to define a new address object: • *Type*: *FQDN* • *FQDN*: *FortiAnalyzer* |
| *Port* | 22 |
| *Protocol* | TCP |

**10.** Click *OK* to save the ZTNA destination.

**To configure the FQDN resolution:**

The FQDN *fortianalyzer.ztnademo.com* does not currently resolve to anything. A DNS entry is required for the FortiGate to resolve the FQDN to the FortiAnalyzer IP address of 10.88.0.2. In this example, the FortiGate itself is functioning as the DNS server and a DNS entry must be added to map the FQDN to an IP address.

<!-- page 1983 -->

**1.** Go to *Network > DNS Servers*. **2.** Edit the ztnademo.com domain DNS database. If necessary, create a new database for the domain. **3.** In the *DNS Entries* table click *Create New*. **4.** Configure the DNS entry:

| **Option** | **Value** |
|---|---|
| *Type* | Address (A) |
| *Hostname* | fortianalyzer |
| *Fully Qualified Domain Name* *(FQDN)* | (auto-populates) |
| *IP Address* | 10.88.0.2 |

**5.** Click *OK* to save the DNS entry. **6.** Click *OK* to save the DNS zone. **7.** Verify the resolution using the CLI:

<!-- page 1984 -->

```
# execute ping fortianalyzer.ztnademo.com
PING fortianalyzer.ztnademo.com (10.88.0.2): 56 data bytes
64 bytes from 10.88.0.2: icmp_seq=0 ttl=64 time=0.5 ms
64 bytes from 10.88.0.2: icmp_seq=1 ttl=64 time=0.5 ms
^C
--- fortianalyzer.ztnademo.com ping statistics ---
2 packets transmitted, 2 packets received, 0% packet loss
round-trip min/avg/max = 0.5/0.5/0.5 ms
```

**To configure the ZTNA rule:**

**1.** Go to *Policy & Objects > Firewall Policy* and click *Create new*. **2.** Set *Name* to *ZTNA-Admin-Access*. **3.** Set *Type* to *ZTNA*. **4.** Set *Incoming Interface* to *WAN (port3)*. **5.** Set *Source* to *all*. **6.** Set *ZTNA port* to *10.0.3.11:9043*. **7.** Set *ZTNA destination* to *FortiAnalyzer*. **8.** Set *Log allowed traffic* to *All sessions*. **9.** Configure the remaining options as needed. **10.** Click *OK*.

### Testing the connection to the TCP forwarding access proxy

Before connecting, users must have a ZTNA Destination in FortiClient.

**To create the ZTNA rules in EMS:**

**1.** Go to *Endpoint Profiles > ZTNA Destinations*. **2.** Select the required profile, or create a new one. **3.** Set *Name* to the desired name. **4.** In the *Rules* section click *Add*. The ZTNA applications will display the fortianalyzer.ztnademo.com:22 destination created earlier on the FortiGate. You can hover over the name field to show the full name.

**5.** Select the entry and click *Finish*. The destination now appears as a rule entry. **6.** Click *Save* to save the ZTNA Destinations profile.

<!-- page 1985 -->

**7.** Ensure that this profile is applied to the endpoint policy assigned to the remote endpoint. After some time, the FortiClient will receive the profile update and the configuration will appear under the ZTNA DESTINATION tab on FortiClient.

**To test the access proxy:**

**1.** Verify the resolution for fortianalyzer.ztnademo.com on the remote endpoint using ping:

```
>ping fortianalyzer.ztnademo.com
Pinging fortianalyzer.ztnademo.com [10.235.0.1] with 32 bytes of data:
Request timed out.
Request timed out.
Request timed out.
Request timed out.
Ping statistics for 10.235.0.1:
       Packets: Sent = 4, Received = 0, Lost = 4 (100% loss),
```

The FortiClient is resolving fortianalyzer.ztnademo.com to a special address, overriding any DNS resolution for this host. FortiClient will listen to the traffic to this FQDN and forward it to the Proxy Gateway. **2.** Test SSH access from the remote endpoint using an SSH client, such as PowerShell:

```
ssh admin@fortianalyzer.ztnademo.com
```

**3.** Enter the password when prompted. **4.** After successfully connecting, ensure that you end the session to generate a log on the FortiGate.

### FortiGate logs

On the FortiGate, go to *Log & Report > ZTNA Traffic* to view the logs. Alternatively, use the CLI to display the most recent ZTNA logs:

<!-- page 1986 -->

```
# execute log filter category 0
# execute log filter field subtype ztna
# execute log display
```

**Successful log**

```
1: date=2026-03-06 time=11:04:00 eventtime=1772823839937353369 tz="-0800" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=20933
srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.88.0.2
dstport=22 dstintf="port2" dstintfrole="dmz" sessionid=61153 srcuuid="b458a65a-f759-51ea-d7df-
ef2e750026d1" dstuuid="88ae5cb6-196d-51f1-c58c-322876d641bb" service="SSH" proxyapptype="ztna-
proxy" proto=6 action="accept" policyid=1 policytype="policy" poluuid="6d795be4-1972-51f1-e6ab-
ed4c5318bd15" policyname="ZTNA-Admin-Access" appcat="unscanned" duration=3 vip="10.0.3.11:9043"
vipincomingip=10.0.3.11 accessproxy="ZTNA-10.0.3.11" ztnadestination="FortiAnalyzer"
clientdevicemanageable="manageable" clientcert="yes" wanin=1629 rcvdbyte=1629 wanout=1693
lanin=3679 sentbyte=3679 lanout=4758
```

**Failed log**

This failure is as a result of setting the wrong host when configuring the TCP forwarding proxy. In this case, the host field was set to *fortianalyzer* instead of *10.0.3.11*.

```
1: date=2026-03-06 time=11:13:48 eventtime=1772824427849248121 tz="-0800" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=20949
srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.0.3.11
dstport=9043 dstintf="root" dstintfrole="undefined" sessionid=61384 srcuuid="b458a65a-f759-51ea-
d7df-ef2e750026d1" service="tcp/9043" proxyapptype="ztna-proxy" proto=6 action="deny" policyid=1
policytype="policy" poluuid="6d795be4-1972-51f1-e6ab-ed4c5318bd15" policyname="ZTNA-Admin-Access"
appcat="unscanned" duration=0 vip="10.0.3.11:9043" vipincomingip=10.0.3.11
clientdevicemanageable="manageable" clientcert="yes" wanin=0 rcvdbyte=0 wanout=0 lanin=1970
sentbyte=1970 lanout=3014 msg="Traffic denied because HTTP url
(https://10.0.3.11/tcp?address=fortianalyzer.ztnademo.com&port=22&tls=0) failed to match an API-
gateway with vhost(name/hostname:_def_virtual_host_/_def_virtual_host_)" crscore=30
craction=131072 crlevel="high"
```

This log indicates that the FortiClient sends the request `https://10.0.3.11/tcp?address=fortianalyzer.ztnademo.com&port=22&tls=0`, which does not match the configured virtual host (traffic forwarding server): `https://fortianalyzer/tcp?address=fortianalyzer.ztnademo.com&port=22&tls=0`.

The FortiClient request is defined by the Gateway IP in the *ZTNA Destinations Profile > Rules > Destinations >* *Gateway IP* on EMS. In this case: 10.0.3.11.

<!-- page 1987 -->

The Gateway IP is defined by the IP address and port combination as configured in the ZTNA port, *ZTNA-* *10.0.3.11* on the FortiGate. The port must be used in a firewall policy before it is synchronized to the EMS with the fabric connector.

## ZTNA SSH traffic forwarding proxy example

ZTNA can be configured with SSH traffic forwarding proxy to provide a seamless SSH connection to the server.

Advantages of using an SSH access proxy instead of a TCP forwarding access proxy include:

- Establishing device trust context with user identity and device identity checks.

- Applying SSH deep inspection to the traffic through the SSH related profile.

- Performing optional SSH host-key validation of the server.

- Using one-time user authentication to authenticate the ZTNA SSH access proxy connection and the SSH server connection.

This example assumes that the FortiGate EMS fabric connector is already successfully connected.

<!-- page 1988 -->

### Perform SSH host-key validation of the server

To act as a reverse proxy for the SSH server, the FortiGate must perform SSH host-key validation to verify the identity of the SSH server. The FortiGate does this by storing the public key of the SSH server in its SSH host-key configurations. When a connection is made to the SSH server, if the public key matches one that is used by the server, then the connection is established. If there is no match, then the connection fails.

### One-time user authentication

SSH access proxy allows user authentication to occur between the client and the access proxy, while using the same user credentials to authenticate with the SSH server. The following illustrates how this works:

**1.** The remote endpoint registers to FortiClient EMS and receives the client certificate. **2.** The remote endpoint tries to connect to the SSH access proxy. It must use the same username that is later used for access proxy authentication. **3.** The FortiGate challenges the endpoint with device identity validation. **4.** The remote endpoint provides the EMS issued certificate for device identification. **5.** The FortiGate challenges the endpoint with user authentication. This example uses an LDAP group to control access. **6.** The users enters their credentials on the remote endpoint. **7.** The FortiGate authenticates the user and collects the username. **8.** Using the FortiGate's CA or the customer's CA certificate, the FortiGate signs an SSH certificate and embeds the username in its principal. **9.** The FortiGate attempts to connect to the SSH server using the certificate authentication. **10.** The SSH server verifies the authenticity of the certificate, and matches the username principal against its authorized_keys file. **11.** If the username matches a record in the file, then the SSH connection is established. If no match is found, then the SSH connection fails.

### Example

In this example, an SSH connection is established using SSH access proxy with host-key validation and one-time authentication.

- The SSH server is a Linux based server that uses sshd to provide remote access.

- For SSH host-key validation, the public key of the SSH server has been imported into the FortiGate.

- For one-time authentication using certificate authentication:

<!-- page 1989 -->

- The SSH server must allow certificate authentication.

- The SSH server must have the proper entry in its authorized_keys file that contains the user principal and the FortiGate CA's public key.

- The entry is present in the user directory corresponding to the user that is trying to log in.

**To pre-configure the Linux SSH server:**

**1.** Retrieve the public key used for host-key validation: **a.** Locate the public key files in the SSH server:

```
$ ls -la /etc/ssh/*.pub
-rw-r--r-- 1 root root 186 Mar 29
                                   2020 /etc/ssh/ssh_host_ecdsa_key.pub
-rw-r--r-- 1 root root 106 Mar 29
                                   2020 /etc/ssh/ssh_host_ed25519_key.pub
-rw-r--r-- 1 root root 406 Mar 29
                                   2020 /etc/ssh/ssh_host_rsa_key.pub2
```

**b.** Choose the public key file based on the hash type (in this case, ECDSA), and show it's content:

```
$ cat /etc/ssh/ssh_host_ecdsa_key.pub
ecdsa-sha2-nistp256 AAAAE2*********IpEik=
```

This key will be used when configuring the FortiGate. **2.** Retrieve the FortiGate CA’s public key from the FortiGate:

```
# show full firewall ssh local-ca Fortinet_SSH_CA
config firewall ssh local-ca
    edit "Fortinet_SSH_CA"
        set password <hidden password>
        set private-key "-----BEGIN OPENSSH PRIVATE KEY-----
<hidden private key>
-----END OPENSSH PRIVATE KEY-----"
        set public-key "ssh-rsa AAAAB3**********JLXlxj3”
        set source built-in
    next
end
```

**3.** On the Linux server, enable the SSH service to use the authorized_keys file: **a.** Locate and edit the */etc/ssh/sshd_config* file. **b.** Ensure that the *AuthorizedKeysFile* line is uncommented, for example:

```
AuthorizedKeysFile
                        .ssh/authorized_keys .ssh/authorized_keys2
```

**4.** Allow remote SSH log in with certificate authentication and principal name: **a.** Log in to the SSH server using the account that will be granted remote SSH access (in this example: *tsmith*): **b.** Locate the account's authorized_keys file in the *~/.ssh* directory:

```
$ ls -la ~/.ssh
 total 12
 drwxrwxr-x 2 tsmith tsmith 4096 Aug 10 19:14 .
 drwxr-xr-x 5 tsmith tsmith 4096 Aug 10 19:13 ..
 -rw-rw-r-- 1 tsmith tsmith 419 Aug 10 19:14 authorized_keys
```

<!-- page 1990 -->
**c.** If the directory and file do not exist, create the directory:

```
$ mkdir ~/.ssh
```

**d.** Create an entry containing the following keywords and add them to the authorized_keys file:

```
echo 'cert-authority,principals="tsmith" ssh-rsa AAAAB3**********JLXlxj3' >> authorized_
keys
```

Where:

- `cert-authority` - indicates that this entry is used in certificate authentication by validating the certificate using the public key provided in this entry.

- `principals="tsmith"` - indicates the user that must match with the username embedded in the SSH certificate.

- `ssh-rsa AAAAB3**********JLXlxj3` - indicates the FortiGate CA’s public key that is used to validate the SSH certificate. **5.** Restart the sshd service:

```
$ sudo systemctl stop sshd
$ sudo systemctl start sshd
```

The SSH server can now accept SSH connection from *tsmith@<server IP>*, where the SSH certificate used by the FortiGate to log in contains tsmith embedded as a principal.

When a user connects from a SSH client using *<username>@<server IP>*, sshd will locate the authorized_keys file in the directory */home/<username>/.ssh/authorized_keys*. If the authorized_ keys is not in that directory, authentication will fail on the SSH server side. If you suspect that authentication is failing on the SSH server, use the following commands to manually start sshd in debug mode to troubleshoot:

```
$ sudo systemctl stop sshd
$ /usr/sbin/sshd -ddd -p 22
```

**To configure the FortiGate :**

**1.** Configure a new VIP to allow access to the SSH access proxy over 10.0.3.10:5443:

```
config firewall vip
    edit "ZTNA_SSH"
        set type access-proxy
        set server-type https
        set extip 10.0.3.10
        set extintf "port3"
        set extport 5443
        set ssl-certificate "Fortinet_SSL"
    next
end
```

**2.** Configure the address object for the SSH server:

<!-- page 1991 -->

```
config firewall address
    edit "SSH_server"
        set subnet 10.88.0.11 255.255.255.255
    next
end
```

**3.** Configure the host-key that will be used to authenticate the SSH server. The public-key was retrieved during pre-configure the Linux SSH server (step 1b).

```
config firewall ssh host-key
    edit "ed25519"
        set type ECDSA
        set usage access-proxy
        set public-key "AAAAE2**********IpEik="
    next
end
```

**4.** Configure the access proxy SSH client certificate: A CA certificate is assigned to sign the SSH certificate that will be used in the SSH authentication. The SSH certificate will have the username embedded in the certificate principal.

```
config firewall access-proxy-ssh-client-cert
    edit "ssh-access-proxy"
        set source-address enable
        set auth-ca "Fortinet_SSH_CA"
    next
end
```

**5.** Configure the traffic forward proxy virtual host settings:

```
config firewall access-proxy-virtual-host
    edit "10.0.3.10_host"
        set ssl-certificate “ztna-wildcard”
        set host “10.0.3.10”
    next
end
```

The virtual host is configured automatically when specifying the Host field during the Traffic Forwarding Server creation in the GUI.

**6.** Configure the traffic forward proxy:

```
config ztna traffic-forward-proxy
    edit "ZTNA_SSH"
        set vip "ZTNA_SSH"
        set host "10.0.3.10_host"
    next
end
```

**7.** Configure the destination:

<!-- page 1992 -->

```
config ztna destination
    edit "SSH_Server"
        set address "SSH_server"
        set mappedport 22
        set protocol TCP
        set conn-type ssh
        set ssh-client-cert "ssh-access-proxy"
        set ssh-host-key-validation enable
        set ssh-host-key "ed25519"
    next
end
```

**8.** Configure the LDAP setting, user setting, and user group to apply user authentication to the access proxy connection using LDAP:

```
config user ldap
    edit "LDAP-fortiad"
        set server "10.88.0.1"
        set cnid "sAMAccountName"
        set dn "dc=fortiad,dc=info"
        set type regular
        set username "fortiad\\Administrator"
        set password *
        set secure ldaps
        set port 636
    next
end
config user group
    edit "LDAP-Remote-Allowed-Group"
        set member "LDAP-fortiad"
        config match
            edit 1
                set server-name "LDAP-fortiad"
                set group-name "CN=Remote-Allowed,CN=Users,DC=fortiad,DC=info"
            next
        end
    next
end
```

**9.** Create the authentication scheme and rule to perform the authentication:

```
config authentication scheme
    edit "basic_auth"
        set method basic
        set user-database "LDAP-fortiad"
    next
end
config authentication rule
    edit "ztna_basic"
        set srcintf "port3"
        set srcaddr "all"
        set ip-based disable
        set active-auth-method "basic_auth"
        set web-auth-cookie enable
    next
end
```

<!-- page 1993 -->
**10.** Configure the full ZTNA policy to allow traffic to the SSH server, and apply user authentication, posture check, and a security profile where necessary:

```
config firewall policy
    edit 18
        set name "SSH-proxy"
        set srcintf "port3"
        set dstintf "any"
        set action accept
        set srcaddr "all"
        set dstaddr "ZTNA_SSH"
        set ztna-destination "SSH_Server"
        set schedule "always"
        set ssl-ssh-profile "custom-deep-inspection"
        set logtraffic all
        set nat enable
        set groups "LDAP-Remote-Allowed-Group"
    next
end
```

### Results

Before connecting, users must have a ZTNA Destination in FortiClient.

**To create the ZTNA rules in EMS:**

**1.** Go to *Endpoint Profiles > ZTNA Destinations*. **2.** Select the required profile, or create a new one. **3.** Set *Name* to the desired name. **4.** In the *Rules* section click *Add*. The ZTNA destination appears as learned from the FortiGate through the fabric connector.

**5.** Select the entry and click *Finish*. The destination now appears as a rule entry. **6.** Click *Save* to save the ZTNA Destinations profile.

<!-- page 1994 -->

**7.** Ensure that this profile is applied to the endpoint policy that is assigned to the user's endpoint. After some time, the FortiClient will receive the profile update and the configuration will appear under the ZTNA DESTINATION tab on FortiClient.

**To test the access proxy:**

**1.** Open an SSH client, such as Windows command prompt, and make an SSH connection to tsmith@10.88.0.11. SSH uses port 22 by default.

```
ssh tsmith@10.88.0.11
```

**2.** After device authentication is performed and passes in the background, FortiClient prompts the user to sign in. Enter the username, *tsmith*, and password, then click *Sign in*.

After successful user authentication, the SSH connection is established without an additional log in.

<!-- page 1995 -->

**3.** On the FortiGate, check the logged in user: **a.** Go to *Dashboard > Assets & Identities > Firewall Users* and select the *Proxy* table.

**b.** Check the WAD proxy user list:

```
# diagnose wad user list
 ID: 1, VDOM: root, IPv4: 10.0.3.2
  user name
              : tsmith
  worker
              : 0
  duration
              : 200
  auth_type
              : Session
  auth_method : Basic
  pol_id
              : 18
  g_id
              : 3
  user_based
              : 0
  expire
              : no
  LAN:
    bytes_in=4727 bytes_out=7494
  WAN:
    bytes_in=4586 bytes_out=4149
```

<!-- page 1996 -->
**4.** The successful connection is logged in the forward traffic logs after the SSH connection has disconnected. There are two logs as there is a pause for the user to authenticate.

```
# execute log filter category 0
# execute log filter field subtype ztna
# execute log display
1: date=2026-03-23 time=10:27:44 eventtime=1774286864266735556 tz="-0700" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=4568
srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.88.0.11
dstport=22 dstintf="port2" dstintfrole="dmz" sessionid=477 srcuuid="b458a65a-f759-51ea-d7df-
ef2e750026d1" service="SSH" proxyapptype="ztna-proxy" proto=6 action="accept" policyid=18
policytype="policy" poluuid="97082ece-2483-51f1-df8b-f33fd5ffae6d" policyname="SSH-proxy"
appcat="unscanned" duration=1 user="tsmith" group="LDAP-Remote-Allowed-Group"
authserver="LDAP-fortiad" vip="ZTNA_SSH" vipincomingip=10.0.3.10 accessproxy="ZTNA_SSH"
ztnadestination="SSH_Server" clientdevicemanageable="manageable" clientcert="yes" wanin=0
rcvdbyte=0 wanout=0 lanin=2094 sentbyte=2094 lanout=3328
2: date=2026-03-23 time=10:27:43 eventtime=1774286863705959985 tz="-0700" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=4567
srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.0.3.10
dstport=5443 dstintf="root" dstintfrole="undefined" sessionid=472 srcuuid="b458a65a-f759-51ea-
d7df-ef2e750026d1" service="tcp/5443" proxyapptype="ztna-proxy" proto=6 action="pending"
policyid=18 policytype="policy" poluuid="97082ece-2483-51f1-df8b-f33fd5ffae6d"
policyname="SSH-proxy" appcat="unscanned" duration=17 vip="ZTNA_SSH" vipincomingip=10.0.3.10
clientdevicemanageable="manageable" clientcert="yes" wanin=0 rcvdbyte=0 wanout=0 lanin=2083
sentbyte=2083 lanout=38001
```

**5.** Review the SSH login attempt on the Linux server by reviewing the auth.log file:

```
root:~$ cat /var/log/auth.log
Mar 23 18:27:44 ubuntu sshd[3345190]: Accepted publickey for tsmith from 10.88.0.254 port
15910 ssh2: RSA-CERT SHA256:6aIamnV…7SY ID tsmith (serial 0) CA RSA SHA256:DD/As8Y…k3animbo
Mar 23 18:27:44 ubuntu sshd[3345190]: pam_unix(sshd:session): session opened for user tsmith
(uid=1001) by (uid=0)
Mar 23 18:27:44 ubuntu systemd-logind[630]: New session 1475 of user tsmith.
Mar 23 18:31:22 ubuntu sshd[3345268]: Received disconnect from 10.88.0.254 port 15910:11:
disconnected by user
Mar 23 18:31:22 ubuntu sshd[3345268]: Disconnected from user tsmith 10.88.0.254 port 15910
Mar 23 18:31:22 ubuntu sshd[3345190]: pam_unix(sshd:session): session closed for user tsmith
Mar 23 18:31:22 ubuntu systemd-logind[630]: Session 1475 logged out. Waiting for processes to
exit.
Mar 23 18:31:22 ubuntu systemd-logind[630]: Removed session 1475.
```

## ZTNA application gateway with SAML authentication example

SAML can be used with ZTNA as an authentication method. In this setup, user credentials are stored in Active Directory, which is accessed by the Identity Provider (IdP). FortiAuthenticator serves as the IdP, retrieving user identity information from Active Directory, while FortiGate acts as the Service Provider (SP) delivering ZTNA

<!-- page 1997 -->

services alongside its security functions. When a user attempts to access a protected resource, the FortiGate redirects them to FortiAuthenticator for authentication. After the user successfully authenticates, FortiAuthenticator returns a SAML assertion to the FortiGate, which then acts as the trust broker to enforce policies and authorize access based on the validated identity and attributes.

For a basic configuration:

**1.** Configure ZTNA for web server access. **2.** Configure a SAML SSO object on the FortiGate. **3.** Update the IdP to reflect the SP settings. **4.** Apply the SAML SSO object to an authentication scheme. **5.** Create a user group that uses the SAML SSO object as its remote authentication server. **6.** Create a ZTNA policy that uses the web server ZTNA configuration and SAML user group.

### Example

In this example, an HTTPS access proxy is configured, and SAML authentication is applied to authenticate the client. The FortiGate acts as the SAML SP and a SAML authenticator serves as the IdP. In addition to verifying the user and device identity with the client certificate, the user is also authorized based on user credentials to establish a trust context before granting access to the protected resource. A VIP and Firewall policy is created to enable the Remote Endpoint to access the FortiAuthenticator for IdP authentication.

This example assumes that the FortiGate EMS fabric connector is already successfully connected.

### Configure ZTNA for the web server

These steps will create a ZTNA application gateway of 10.0.3.10:8443 to proxy connections to 10.88.0.3:9043.

**To configure ZTNA for the web server in the GUI:**

**1.** Go to *Policy & Objects > ZTNA* and select the *Servers and Portals* tab. Web Server is selected by default. **2.** Click *Create New*. **3.** Set *Name* to *ZTNA-Webserver*. **4.** Set *Host* to the IP address or FQDN that will be used to access the web server: webserver.ztnademo.com.

<!-- page 1998 -->

Endpoints accessing the web server must resolve this FQDN to the ZTNA Application Gateway address (10.0.3.10 in this example).

**5.** Under *Connects On*, select *Create new* for ZTNA port to provide the following details: **a.** Set *Interface* to *port3*. **b.** Set *External IP* to *10.0.3.10*. **c.** Set *External port* to *8443*.

Verify that the IP address and port do not conflict with management access to the interface. Otherwise, change the IP address to another address on that subnet.

**6.** Select a *certificate*. Clients will be presented with this certificate when they connect to the ZTNA port.

This example uses a wildcard certificate with a Common Name (CN): *.ztnademo.com. This certificate is trusted by the endpoints which will access the ZTNA port.

**7.** Provide a name for the ZTNA port, such as WebServer:8443. **8.** In the Server section, configure the internal server settings as follows: **a.** Switch the Internal server IP to *Specify*. **b.** Set *Service* to *HTTPS*. **c.** Set *IP* to the internal IP for the web server: 10.88.0.3. **d.** Set *Port* to *9043*.

<!-- page 1999 -->

The WebServer service is running on port 9043. This configuration will translate clients accessing TCP/9443 to TCP/9043.

**e.** Click *OK*. The Web Server object is listed.

<!-- page 2000 -->

**To configure ZTNA for the web server in the CLI:**

```
config firewall vip
        edit "WebServer:8443"
        set uuid 55f5f710-1d56-51f1-f6cb-1be820301ca5
        set type access-proxy
        set server-type https
        set extip 10.0.3.10
        set extintf "port3"
        set extport 8443
        set ssl-certificate "ztna-wildcard"
    next
end
config ztna web-proxy
    edit "ZTNA-Webserver"
        set vip "WebServer:9443"
        set host " WebServer9443"
        config api-gateway
            edit 1
                config realservers
                    edit 1
                        set ip 10.88.0.3
                        set port 9043
                    next
                end
            next
        end
    next
end
```

### Configuring SAML server

This must match the settings on the IdP. For this example, the FortiAuthenticator (IdP) has been configured as follows:

<!-- page 2001 -->

**To configure FortiGate as the Service Provider:**

**1.** Go to *User & Authentication > Single Sign-On* and select *Create New*. **2.** Set *Name* to saml_ztna. **3.** Set *Address* to webserver.ztnademo.com:8443. The Entity ID, Assertion consumer service URL and Single logout service URL will be updated. You will need to enter these URLs into FAC in a later step. **4.** Enable *Certificate*, then select the certificate used for the client.

In this example, the ztna-wildcard certificate is a local certificate that is used to sign SAML messages that are exchanged between the client and the FortiGate SP.

**5.** Use the settings from the FortiAuthenticator to fill the custom Identity Provider Details. In this example, we select Fortinet Product and fill in the following fields:

| Address | fac.ztnademo.com |
|---|---|
| Prefix | ztna |
| IdP certificate | REMOTE_Cert_1 |

The certificate REMOTE_Cert_1 is the certificate used by the IdP (fac.ztnademo.com). In this example, a wildcard certificate is used.

**6.** Set Attribute used to identify users to username. Attributes to identify users and groups are case sensitive.

<!-- page 2002 -->

**7.** Click *OK* to save the settings

**To configure a SAML server in the CLI:**

```
config user saml
    edit "saml_ztna"
        set cert "ztna-wildcard"
        set idp-cert "REMOTE_Cert_1"
        set user-name "username"
        set digest-method sha256
        set entity-id "http://webserver.ztnademo.com:8443/remote/saml/metadata/"
        set single-sign-on-url "https://webserver.ztnademo.com:8443/remote/saml/login"
        set single-logout-url "https://webserver.ztnademo.com:8443/remote/saml/logout"
        set idp-entity-id "http://fac.ztnademo.com/saml-idp/ztna/metadata/"
        set idp-single-sign-on-url "https://fac.ztnademo.com/saml-idp/ztna/login/"
        set idp-single-logout-url "https://fac.ztnademo.com/saml-idp/ztna/logout/"
    next
end
```

<!-- page 2003 -->
### Apply the SP settings in the IdP

The settings configured on the SP must be added to the IdP.

**To apply the SAML server to proxy authentication in the GUI:**

**1.** Go to *Policy & Objects > Authentication*. **a.** Create a new authentication scheme: **b.** Go to the *Authentication Scheme* tab and click *Create New*. **c.** Set the *Name* to saml_ztna. **d.** Set the *Method* to *SAML*. **e.** Set *SAML SSO server* to saml_ztna. **f.** Click *OK*.

<!-- page 2004 -->

**2.** Create a new authentication rule: **a.** Select *Authentication Rules* from the top menu bar. **b.** Click *Create New*. **c.** Set the *Name* to saml_ztna. **d.** Set the *Source address* to all. **e.** Set *Incoming interface* to port3. **f.** Set *Protocol* to *HTTP*. **g.** Enable *Authentication Scheme*, and select saml_ztna. **h.** Set *IP-based Authentication* to *Disable*. **i.** Click *OK* to save the rule.

**To apply the SAML server to proxy authentication from the CLI:**

```
  config authentication scheme
      edit "saml_ztna"
          set method saml
          set saml-server "saml_ztna"
     next
end
  config authentication rule
     edit "saml_ztna"
         set srcintf "port3"
         set srcaddr "all"
         set ip-based disable
         set active-auth-method "saml_ztna"
         set web-auth-cookie enable
     next
  end
```

<!-- page 2005 -->
**To create a user group for the SAML user object:**

**1.** Go to *User & Authentication > User Groups*, and click *Create New*. **2.** Set *Name* to saml_group. **3.** Under *Remote Groups*, click *Add*. **4.** For *Remote Server*, select the SAML user object: saml_ztna and click *OK*. **5.** Click *OK* again to save the user group.

**To create a user group for the SAML user object in the CLI:**

```
config user group
    edit "saml_group"
        set member "saml_ztna"
    next
end
```

**To enable user group authentication in a ZTNA firewall policy:**

A simple ZTNA policy is created to apply the SAML authentication.

**1.** Go to *Policy & Objects > Firewall Policy* and select *Create New*. **2.** Configure the following:

| **Name** | ZTNA_Allow_Simple |
|---|---|
| **Action** | Accept |
| **Type** | ZTNA |
| **Incoming Interface** | port3 |
| **Source** | All |
| **User/group** | saml_group |
| **ZTNA port** | WebServer:8443 |
| **Log allowed traffic** | All sessions |

**3.** Click *OK* to save the policy.

<!-- page 2006 -->

**To enable user group authentication in a ZTNA firewall policy in the CLI:**

```
config firewall policy
    edit 1
        set name "ZTNA_Allow_Simple"
        set srcintf "port3"
        set dstintf "any"
        set action accept
        set srcaddr "all"
        set dstaddr "WebServer:8443"
        set ztna-destination "Webserver:9043"
        set schedule "always"
        set logtraffic all
        set nat enable
        set groups "saml_group"
    next
end
```

**To configure a VIP and firewall policy to forward IdP authentication traffic to the FortiAuthenticator**

Remote clients connect to the FortiAuthenticator IdP behind the FortiGate using a VIP. In this example, users connect to the FQDN fac.ztnademo.com which resolves to the VIP's external IP address.

<!-- page 2007 -->

**1.** Configure the VIP to forward traffic to the FortiAuthenticator: **a.** Go to *Policy & Objects > Virtual IPs*. The *Virtual IP* tab is selected. **b.** Click *Create New* to define the following:

| **Name** | FAC-VIP |
|---|---|
| **Interface** | any |
| **External IP address/range** | 10.0.3.7 |
| **Map to > IPv4** **address/range** | 10.88.0.7 |

Additional settings may be configured to limit traffic to TCP/443. **a.** Click *OK* to save the VIP. **2.** Configure a firewall policy to allow the VIP traffic: **a.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **b.** Configure the following:

| **Name** | WAN_to_FAC |
|---|---|
| **Action** | Accept |
| **Type** | Standard |
| **Incoming Interface** | port3 |
| **Outgoing Interface** | port2 |
| **Source** | All |
| **Destination** | FAC-VIP |
| **Service** | All |
| **NAT** | Disabled |

**c.** Click *OK* to save the policy

**To configure a VIP and firewall policy to forward IdP authentication traffic to FortiAuthenticator in the CLI:**

```
config firewall vip
    edit "FAC-VIP"
        set uuid a43372f8-06af-51ec-8f86-30b451b2ebe0
        set extip 10.0.3.7
        set mappedip "10.88.0.7"
        set extintf "any"
    next
end
config firewall policy
    edit 2
        set name "WAN_to_FAC"
        set srcintf "port3"
        set dstintf "port2"
        set action accept
        set srcaddr "all"
        set dstaddr "FAC-VIP"
        set schedule "always"
        set service "ALL"
        set logtraffic all
    next
end
```

<!-- page 2008 -->
### Testing the connection

**To test the connection:**

It is not necessary to configure a *ZTNA Destination* on the FortiClient for the HTTPS access proxy use case. In fact, configuring a *ZTNA Destination* rule for the website may interfere with its operation.

**1.** On the remote Windows computer, open FortiClient and register to the EMS server. **2.** Device authentication prompts the user for their device certificate. Select the certificate issued by EMS and click OK.

**3.** The user traffic matches the ZTNA policy and the user is redirected to the IdP for authentication.

<!-- page 2009 -->

**4.** Enter your user credentials. The SAML server authenticates and sends a SAML assertion response message to the FortiGate. **5.** The user is proxied to the webpage on the real web server.

### Logs and debugs

Use the following command to check the user information after the user has been authenticated:

```
# diagnose wad user list
ID: 3, VDOM: root, IPv4: 10.0.3.2
  user name
              : tsmith
  worker
              : 0
  duration
              : 69
  auth_type
              : Session
  auth_method : SAML
  pol_id
              : 17
  g_id
              : 8
  user_based
              : 0
  expire
              : no
  LAN:
    bytes_in=28146 bytes_out=309763
  WAN:
    bytes_in=303009 bytes_out=4474
```

<!-- page 2010 -->
**ZTNA traffic log**

```
# execute log filter category 0
# execute log filter field subtype ztna
# execute log display
1: date=2026-03-11 time=08:49:50 eventtime=1773244190067470581 tz="-0700" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=9417 srcintf="port3"
srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.88.0.3 dstport=9043
dstintf="port2" dstintfrole="dmz" sessionid=97173 srcuuid="b458a65a-f759-51ea-d7df-ef2e750026d1"
dstuuid="55f5f710-1d56-51f1-f6cb-1be820301ca5" service="tcp/9043" proxyapptype="ztna-proxy"
proto=6 action="accept" policyid=1 policytype="policy" poluuid="dfc01cba-1c88-51f1-cf94-
b9c10b070486" policyname="ZTNA_Allow_Simple" appcat="unscanned" duration=250 user="tsmith"
group="saml_group" authserver="saml_ztna" gatewayid=1 realserverid=1 vip="WebServer:8443"
vipincomingip=10.0.3.10 accessproxy="ZTNA-Webserver" clientdevicemanageable="manageable"
clientcert="yes" wanin=303009 rcvdbyte=303009 wanout=4474 lanin=28146 sentbyte=28146 lanout=309787
2: date=2026-03-11 time=08:44:09 eventtime=1773243849152689824 tz="-0700" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=9399 srcintf="port3"
srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.0.3.10 dstport=8443
dstintf="root" dstintfrole="undefined" sessionid=96814 srcuuid="b458a65a-f759-51ea-d7df-
ef2e750026d1" service="tcp/8443" proxyapptype="ztna-proxy" proto=6 action="pending" policyid=1
policytype="policy" poluuid="dfc01cba-1c88-51f1-cf94-b9c10b070486" policyname="ZTNA_Allow_Simple"
appcat="unscanned" duration=0 vip="WebServer:8443" vipincomingip=10.0.3.10
clientdevicemanageable="unknown" clientcert="no" wanin=0 rcvdbyte=0 wanout=0 lanin=1764
sentbyte=1764 lanout=4141
```

**Forward traffic log**

```
  # execute log filter category 0
  # execute log filter field policyid 1
  # execute log filter field subtype forward
  # execute log display
  1: date=2026-03-11 time=08:45:40 eventtime=1773243940074849332 tz="-0700" logid="0000000010"
  type="traffic" subtype="forward" level="notice" vd="root" srcip=10.0.3.2 srcport=9417
  srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.0.3.10
  dstport=8443 dstintf="root" dstintfrole="undefined" sessionid=97173 srcuuid="b458a65a-f759-51ea-
  d7df-ef2e750026d1" service="tcp/8443" proxyapptype="web-proxy" proto=6 action="accept" policyid=1
  policytype="proxy-policy" poluuid="dfc01cba-1c88-51f1-cf94-b9c10b070486" policyname="ZTNA_Allow_
  Simple" appcat="unscanned" duration=0 vip="WebServer:8443" vipincomingip=10.0.3.10
clientdevicemanageable="manageable" clientcert="yes" wanin=0 rcvdbyte=0 wanout=0 lanin=3810
sentbyte=3810 lanout=4582 msg="Traffic is redirected to SAML authentication."
```

<!-- page 2011 -->
## ZTNA application gateway with SAML and MFA using FortiAuthenticator example

ZTNA application gateway supports device verification using device certificates that are issued by EMS. To authenticate users, administrators can use either basic or SAML authentication. An advantage of SAML authentication is that multi-factor authentication (MFA) can be provided by the SAML Identity Provider (IdP).

In these examples, a FortiAuthenticator is used as the IdP, and MFA is applied to user authentication for remote users accessing the web, RDP, and SSH resources over the ZTNA application gateway. It is assumed that the FortiGate EMS fabric connector has already been successfully connected.

- Configuring FortiAuthenticator on page 2012

- Configuring the FortiGate SAML settings on page 2016

- Example 1 - Applying SAML and MFA to ZTNA HTTPS access proxy on page 2021

- Example 2 - Applying SAML and MFA to a ZTNA TCP forwarding access proxy for RDP connections on page 2028

DNS resolutions:

- webserver.ztnademo.com:9443 -> 10.0.3.10:9443

- fac.ztnademo.com -> 10.0.3.7

The FortiAuthenticator (FAC) integrates with Active Directory (AD) on the Windows Domain Controller, which is also acting as the EMS server. Users are synchronized from the AD to the FAC, and remote users are configured with token-based authentication. SAML authentication is configured on the FortiGate, pointing to the FAC as the SAML IdP. The SAML server is applied to the ZTNA application gateway authentication scheme and rule, to provide the foundation for applying user authentication on individual ZTNA policies.

<!-- page 2012 -->

### Configuring FortiAuthenticator

First configure FortiAuthenticator to synchronize users from AD using LDAP, apply MFA to individual remote users, and be the IdP.

**To create a remote authentication server pointing to the Windows AD:**

**1.** Go to *Authentication > Remote Auth. Servers > LDAP* and click *Create New*. **2.** Configure the following:

| **Name** | FortiAD |
|---|---|
| **Primary server name / IP** | 10.88.0.1 |
| **Port** | 389 (or another port if using LDAPS) |
| **Based distinguished name** | DC=fortiad,DC=info |
| **Bind type** | Regular |
| **Username** | <user account used for LDAP bind> |
| **Password** | <password of user> |
| **Server Type** | Microsoft Active Directory |
| **User object class** | person (default) |
| **Username attribute** | sAMAccountName (default) |
| **Group object class** | group (default) |
| **Obtain group membership** **from** | User attribute |
| **Group membership** **attribute** | memberOf (default) |
| **Secure connection** | Enable if using LDAPS or STARTTLS |

**3.** Click *OK*. **4.** Edit the *FortiAD* entry. **5.** At the bottom, click *Import users*.

<!-- page 2013 -->

**6.** On the *Import Remote LDAP User* screen, configure the following settings: **a.** For *Remote LDAP Server*, select *FortiAD*. **b.** For *Action*, select *Import users*. **i.** Click *Go*. **ii.** Select the users to import. **iii.** Click *OK*. The screen displays the users that are imported.

For more details, see LDAP in the FortiAuthenticator Administration Guide.

**To configure a remote LDAP user to use MFA:**

**1.** Go to *Authentication > User Management > Remote Users*, and edit a user. **2.** Enable *One-Time Password (OTP) authentication*. **a.** Set *Deliver token codes from* to *FortiAuthenticator*. **b.** Set *Deliver token by*: **i.** Select *FortiToken > Mobile*. **ii.** Select *Token* from the drop-down list. **iii.** Set the *Activation delivery method* to email. **3.** In the *User Information* section, add the email address that will be used for the FortiToken activation.

<!-- page 2014 -->

**4.** Click *OK*. An activation email is sent to the user that they can use to install the token to their FortiToken Mobile app.

This guide assumes the token has been activated on a mobile device for user Tsmith.

For more details, see Remote users in the FortiAuthenticator Administration Guide.

**To configure SAML IdP:**

**1.** Go to *Authentication > SAML IdP > General* and enable *Enable SAML Identity Provider portal*. **2.** The *Server address* is the device FQDN or IP address (configured in the System Information widget at *System > Dashboard > Status*). In this example, it is *fac.ztnademo.com*. **3.** Set *Username input format* to *username@realm*. **4.** Click *Add a realm* in the *Realms* table: **a.** Set *Realm* to the just created LDAP realm (*FortiAD*). **b.** Optionally, enable *Filter* and select the required users groups. In this example, *Sales* is configured. **5.** Set *Default IdP certificate* to the certificate that will be used in the HTTPS connection to the IdP portal.

<!-- page 2015 -->

**6.** Click *OK*. **7.** Go to *Authentication > SAML IdP > Service Providers*, and click *Create New* to create a service provider (SP) for the FortiGate SP. **8.** Configure the following, which must match what will be configured on the FortiGate:

| **SP name** | saml-service-provider |
|---|---|
| **IdP prefix** | ztna |
| **Server certificate** | Use default setting in *SAML IdP > General* page. |
| **SP entity ID** | http://webserver.ztnademo.com:9443/remote/saml/metadata/ |
| **SP ACS (login) URL** | https://webserver.ztnademo.com:9443/remote/saml/login |
| **SP SLS (logout) URL** | https://webserver.ztnademo.com:9443/remote/saml/logout |
| **Participate in single logout** | Enable |

Where the *SP entity ID*, *SP ACS (login) URL*, and *SP SLS (logout) URL* break down as follows:

- *webserver.ztnademo.com* - The FQDN that resolves to the FortiGate SP.

- *9443* - The port that is used to map to the FortiGate's SAML SP service.

- */remote/saml* - The custom, user defined fields.

- */metadata*, */login*, and */logout* - The standard convention used to identify the SP entity, log in portal, and log out portal.

<!-- page 2016 -->

**9.** Click *OK*. **10.** Edit the just created SP object and, under *Assertion Attribute*, click *Add Assertion Attribute*. **11.** Set *SAML attribute* to the username and set *User attribute* to *Username*, then click *OK*. **12.** Click *OK*.

For more details, see Configuring SAML settings in the SAML Interoperability Guide.

### Configuring the FortiGate SAML settings

On FortiGate, a SAML user is used to define the SAML SP and IdP settings. This user is then applied to the ZTNA proxy using an authentication scheme, rule, and settings. A ZTNA server is then created to allow access to the SAML SP server so that end users can reach the FortiGate SP's captive portal. The SAML user must then be added to a ZTNA policy to trigger authentication when accessing the ZTNA application gateway.

**To create a new SAML user/server from the GUI:**

**1.** On the FortiGate, go to *User & Authentication > Single Sign-On*. **2.** Click *Create New*. **3.** Set *Name* to *ZTNA-FAC-SAML*. **4.** Set *Address* to *webserver.ztnademo.com:9443*. The *Entity ID*, *Assertion consumer service URL* and *Single logout service URL* will be updated. These should be the same URLs you configured on FortiAuthenticator. **5.** Enable *Certificate*, then select the certificate used for the client.

This example uses a wildcard certificate with a Common Name (CN): *.ztnademo.com to sign SAML messages that are exchanged between the client and the FortiGate SP.

<!-- page 2017 -->

**6.** Use the settings from the Identity Provider to fill the custom *Identity Provider Details*. In this example, we select *Fortinet Product*, and fill in the fields as follows:

| **Address** | fac.ztnademo.com |
|---|---|
| **Prefix** | ztna |
| **IdP certificate** | REMOTE_Cert_1 |

The certificate REMOTE_Cert_1 is the certificate used by the IdP (fac.ztnademo.com). In this example, a wildcard certificate is used.

**7.** Set *Attribute used to identify users* to *username*. Attributes to identify users and groups are case sensitive.

<!-- page 2018 -->

**8.** Click *OK* to save the settings.

**To create a new SAML user/server from the CLI:**

```
config user saml
    edit "ZTNA-FAC-SAML"
        set cert "ztna-wildcard"
        set idp-cert "REMOTE_Cert_1"
        set user-name "username"
        set digest-method sha256
        set entity-id "http://webserver.ztnademo.com:9443/remote/saml/metadata/"
        set single-sign-on-url "https://webserver.ztnademo.com:9443/remote/saml/login"
        set single-logout-url "https://webserver.ztnademo.com:9443/remote/saml/logout"
        set idp-entity-id "http://fac.ztnademo.com/saml-idp/ztna/metadata/"
        set idp-single-sign-on-url "https://fac.ztnademo.com/saml-idp/ztna/login/"
        set idp-single-logout-url "https://fac.ztnademo.com/saml-idp/ztna/logout/"
    next
end
```

**To create a user group for the SAML user object:**

**1.** Under *User & Authentication > User Groups*, click *Create New*. **2.** Set *Name* to *ztna-saml-users*. **3.** Under *Remote Groups*, click *Add*. **4.** For *Remote Server*, select *ZTNA-FAC-SAML*. **5.** Click *OK*. **6.** Click *OK* again to save.

<!-- page 2019 -->

**To apply the SAML server to proxy authentication from the GUI:**

**1.** Go to *Policy & Objects > Authentication*. **2.** Go to the *Authentication Schemes* tab and click *Create New*. **3.** Set the name to *ZTNA-SAML-scheme*. **4.** Set *Method* to *SAML*. **5.** Set *SAML SSO server* to *ZTNA-FAC-SAML*. **6.** Click *OK*. **7.** Remaining in *Policy & Objects > Authentication*, select the *Authentication Rules* tab in the top menu. **8.** Click *Create New*. **9.** Set the *Name* to *ZTNA-SAML-rule*. **10.** Set *Source Address* to *all*. **11.** Set *Incoming interface* to *port3*. **12.** Set *Protocol* to *HTTP*. **13.** Enable *Authentication Scheme* and select *ZTNA-SAML-scheme*. **14.** Set *IP-based Authentication* to *Disable*. **15.** Click *OK*.

**To apply the SAML server to proxy authentication from the CLI:**

```
config authentication scheme
    edit "ZTNA-SAML-scheme"
        set method saml
        set saml-server "ZTNA-FAC-SAML"
    next
end
config authentication rule
    edit "ZTNA-SAML-rule"
        set srcintf "port3"
        set srcaddr "all"
        set ip-based disable
        set active-auth-method "ZTNA-SAML-scheme"
        set web-auth-cookie enable
    next
end
```

Assign an active authentication scheme and captive portal to serve the log in page for the SAML requests.

**To configure the active authentication scheme and captive portal from the GUI:**

**1.** Go to *User & Authentication > Authentication Settings*. **2.** Enable *Authentication scheme*. **3.** Select *ZTNA-SAML-scheme*. **4.** Set *Captive portal type* to *FQDN*. **5.** Enable *Captive portal*. **6.** Select the firewall address *webserver.ztnademo.com*. If this has not be created, create this firewall address.

<!-- page 2020 -->

**7.** Click *Apply* to save.

**To configure the active authentication scheme and captive portal from the CLI:**

```
config firewall address
    edit "webserver.ztnademo.com"
        set type fqdn
        set fqdn "webserver.ztnademo.com"
    next
end
config authentication setting
    set active-auth-scheme "ZTNA-SAML-scheme"
    set captive-portal "webserver.ztnademo.com"
end
```

**To configure a VIP and a firewall policy to forward IdP authentication traffic to the FortiAuthenticator:**

Remote clients connect to the FortiAuthenticator IdP behind the FortiGate using a VIP. In this example, users connect to the FQDN fac.ztnademo.com that resolves to the VIP's external IP address.

**1.** Configure the VIP to forward traffic to the FortiAuthenticator: **a.** Go to *Policy & Objects > Virtual IPs* and navigate to the *Virtual IP* tab. **b.** Click *Create new* . **c.** Configure the following:

| **Name** | FAC-VIP |
|---|---|
| **Interface** | Any |
| **External IP address/range** | 10.0.3.7 |
| **Map to > IPv4** **address/range** | 10.88.0.7 |

**d.** Click *OK*. **2.** Configure a firewall policy to allow VIP: **a.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **b.** Configure the following:

| **Name** | WAN_to_FAC |
|---|---|
| **Schedule** | Always |
| **Action** | Accept |
| **Type** | Standard |
| **Incoming Interface** | port3 |
| **Outgoing Interface** | port2 |
| **Source** | All |
| **ZTNA server** | FAC-VIP |
| **Service** | HTTP. HTTPS |
| **NAT** | disabled |

<!-- page 2021 -->

**c.** Click *OK*.

**To configure a VIP and firewall policy to forward IdP authentication traffic to the FortiAuthenticator in the CLI:**

```
config firewall vip
    edit "FAC-VIP"
        set extip 10.0.3.7
        set mappedip "10.88.0.7"
        set extintf "any"
    next
end
config firewall policy
    edit 2
        set name "WAN_to_FAC"
        set srcintf "port3"
        set dstintf "port2"
        set action accept
        set srcaddr "all"
        set dstaddr "FAC-VIP"
        set schedule "always"
        set service "ALL"
        set logtraffic all
    next
end
```

### Example 1 - Applying SAML and MFA to ZTNA HTTPS access proxy

In this HTTPS web proxy example, a web proxy is used to access a web server. The ZTNA rule verifies device identity and applies the SAML user group to enforce user authentication against the IdP (FortiAuthenticator).

**To configure the ZTNA server for HTTPS access proxy:**

**1.** Go to *Policy & Objects > ZTNA* and select the *Servers & Portals* tab. **2.** Select *Create New*. **3.** Set *Name* to *ZTNA-Webserver*. **4.** Set *Host* to the IP address or FQDN that will be used to access the web server: webserver.ztnademo.com.

Endpoints accessing the web server must resolve this FQDN to the ZTNA Application Gateway address (10.0.3.10 in this example).

**5.** Under *Connects on*, select *Create new for ZTNA port* to provide the following details:

<!-- page 2022 -->

**a.** Set *Interface* to *port3*. **b.** Set *External IP* to *10.0.3.10*. **c.** Set *External port* to *9443*.

Verify that the IP address and port do not conflict with management access to the interface. Otherwise, change the IP address to another address on that subnet.

**6.** Select a *certificate*. Clients will be presented with this certificate when they connect to the ZTNA port.

This example uses a wildcard certificate with a Common Name (CN): *.ztnademo.com. This certificate is trusted by the endpoints which will access the ZTNA port.

**7.** Provide a name for the ZTNA port, such as 10.0.3.10:9443. **8.** In the *Server* section, configure the internal server settings as follows: **a.** Switch the *Internal server IP* to *Specify*. **b.** Set *Service* to *HTTPS*. **c.** Set *IP to the internal IP for the web server: 10.88.0.3*. **d.** Set *Port* to *9443*.

The WebServer service is running on port 9043. This configuration will translate clients accessing TCP/9443 to TCP/9043.

**9.** Click *OK* to save the ZTNA web server.

<!-- page 2023 -->

**To configure ZTNA for the web server in the CLI:**

```
config firewall vip
    edit "10.0.3.10:9443"
        set type access-proxy
        set server-type https
        set extip 10.0.3.10
        set extintf "port3"
        set extport 9443
        set ssl-certificate "ztna-wildcard"
    next
end
config firewall access-proxy-virtual-host
    edit "WebServer9443"
        set ssl-certificate "ztna-wildcard"
        set host "webserver.ztnademo.com"
    next
end
config ztna web-proxy
    edit "ZTNA-Webserver"
        set vip "10.0.3.10:9443"
        set host " WebServer9443"
        config api-gateway
            edit 1
                config realservers
                    edit 1
                        set ip 10.88.0.3
                        set port 9043
                    next
                end
            next
        end
    next
end
```

**To enable user group authentication in a ZTNA firewall policy:**

A simple ZTNA policy is created to apply the SAML authentication.

**1.** Go to *Policy & Objects > Firewall Policy* and select *Create New*. **2.** Configure the following:

| **Name** | ZTNA_Allow_SAML_MFA |
|---|---|
| **Action** | Accept |
| **Type** | ZTNA |
| **Incoming Interface** | port3 |
| **Source** | All |
| **User/group** | ztna-saml-users |
| **ZTNA port** | 10.0.3.10:9443 |
| **Log allowed traffic** | All sessions |

<!-- page 2024 -->

**3.** Click *OK* to save the policy.

**To enable user group authentication in a ZTNA firewall policy in the CLI:**

```
Config firewall policy
    edit 1
        set name "ZTNA_Allow_SAML_MFA"
        set srcintf "port3"
        set dstintf "any"
        set action accept
        set srcaddr "all"
        set dstaddr "10.0.3.10:9443"
        set ztna-destination "Webserver:9043"
        set schedule "always"
        set logtraffic all
        set nat enable
        set groups "ztna-saml-users"
    next
end
```

<!-- page 2025 -->
**Testing and verification:**

From the remote endpoint, user Tom Smith attempts to connect to the web server over ZTNA:

**1.** On the remote Windows computer, open FortiClient and register to the EMS server.

It is not necessary to configure a *ZTNA Destination* on the FortiClient for the HTTPS access proxy use case. In fact, configuring a *ZTNA Destination* rule for the website may interfere with its operation.

**2.** Open a browser and attempt to connect to the web server at *https://webserver.ztnademo.com:9443*. **3.** Device authentication prompts the user for their device certificate. Select the certificate issued by EMS and click *OK*. **4.** FortiGate receives the SAML request and redirects the user to the IdP login screen. Enter the username and password for Tom Smith and click *Login*.

**5.** A second prompt opens asking for the *Token Code*. Enter the code then click *Verify*.

<!-- page 2026 -->

**6.** The FortiAuthenticator IdP verifies the login, then sends the SAML assertion back to the user. **7.** The browser redirects the assertion to the FortiGate SP, which decides if the user is allowed access. **8.** On a successful log in, FortiGate redirects the user to the web page that they are trying to access.

**Logs and debugs:**

On the FortiGate, a successful connection can be seen in *Log & Report > Forward Traffic* and *Log & Report* *> ZTNA Traffic*. The CLI can also be used:

<!-- page 2027 -->

```
# execute log filter category 0
# execute log filter field srcip 10.0.3.2
# execute log display
1: date=2026-03-12 time=08:03:36 eventtime=1773327816464678481 tz="-0700" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=12503
srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.88.0.3
dstport=9043 dstintf="port2" dstintfrole="dmz" sessionid=282912 srcuuid="b458a65a-f759-51ea-d7df-
ef2e750026d1" dstuuid="0ffed9c4-1e1f-51f1-2bc7-7bff227fae3a" service="tcp/9043"
proxyapptype="ztna-proxy" proto=6 action="accept" policyid=1 policytype="policy"
poluuid="dfc01cba-1c88-51f1-cf94-b9c10b070486" policyname="ZTNA_Allow_SAML_MFA" appcat="unscanned"
duration=188 user="tsmith" group="ztna-saml-users" authserver="ZTNA-FAC-SAML" gatewayid=1
realserverid=1 vip="10.0.3.10:9443" vipincomingip=10.0.3.10 accessproxy="ZTNA-Webserver"
clientdevicemanageable="manageable" clientcert="yes" wanin=303009 rcvdbyte=303009 wanout=4474
lanin=16315 sentbyte=16315 lanout=307926
2: date=2026-03-12 time=08:02:11 eventtime=1773327731253532980 tz="-0700" logid="0000000013"
type="traffic" subtype="forward" level="notice" vd="root" srcip=10.0.3.2 srcport=12511
srcintf="port3" srcintfrole="wan" dstip=10.0.3.7 dstport=443 dstintf="port2" dstintfrole="dmz"
srcuuid="b458a65a-f759-51ea-d7df-ef2e750026d1" dstuuid="a43372f8-06af-51ec-8f86-30b451b2ebe0"
srccountry="Reserved" dstcountry="Reserved" sessionid=282931 proto=6 action="client-rst"
policyid=2 policytype="policy" poluuid="2e840d4e-1184-51ec-63b9-9b805a8b7344" policyname="WAN_to_
FAC" service="HTTPS" trandisp="dnat" tranip=10.88.0.7 tranport=443 appcat="unscanned" duration=90
sentbyte=21479 rcvdbyte=14073 sentpkt=49 rcvdpkt=36
3: date=2026-03-12 time=08:00:28 eventtime=1773327628511837705 tz="-0700" logid="0000000010"
type="traffic" subtype="forward" level="notice" vd="root" srcip=10.0.3.2 srcport=12503
srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.0.3.10
dstport=9443 dstintf="root" dstintfrole="undefined" sessionid=282912 srcuuid="b458a65a-f759-51ea-
d7df-ef2e750026d1" service="tcp/9443" proxyapptype="web-proxy" proto=6 action="accept" policyid=1
policytype="proxy-policy" poluuid="dfc01cba-1c88-51f1-cf94-b9c10b070486" policyname="ZTNA_Allow_
SAML_MFA" appcat="unscanned" duration=0 vip="10.0.3.10:9443" vipincomingip=10.0.3.10
clientdevicemanageable="manageable" clientcert="yes" wanin=0 rcvdbyte=0 wanout=0 lanin=3778
sentbyte=3778 lanout=4524 msg="Traffic is redirected to SAML authentication."
4: date=2026-03-12 time=08:00:25 eventtime=1773327625893533073 tz="-0700" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=12499
srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.0.3.10
dstport=9443 dstintf="root" dstintfrole="undefined" sessionid=282909 srcuuid="b458a65a-f759-51ea-
d7df-ef2e750026d1" service="tcp/9443" proxyapptype="ztna-proxy" proto=6 action="pending"
policyid=1 policytype="policy" poluuid="dfc01cba-1c88-51f1-cf94-b9c10b070486" policyname="ZTNA_
Allow_SAML_MFA" appcat="unscanned" duration=0 vip="10.0.3.10:9443" vipincomingip=10.0.3.10
clientdevicemanageable="unknown" clientcert="no" wanin=0 rcvdbyte=0 wanout=0 lanin=1828
sentbyte=1828 lanout=4141
```

Log number four shows that authentication first hits the ZTNA policy and has an action of **pending**.

Log number three shows that the ZTNA policy redirects the traffic to SAML authentication.

Log number two shows that the WAN_to_FAC policy is hit, indicating the remote user is sending traffic to the FortiAuthenticator.

<!-- page 2028 -->

Log number one shows that the ZTNA policy accepts the traffic and the remote user is permitted to access the ZTNA destination. Notice how the dstip and dstport both change from the application gateway (10.0.3.10:9443) to the real destination (10.88.0.3:9043).

Use the following command to show if the FortiGate's WAD process has an active record of the SAML user login:

```
# diagnose wad user list
ID: 5, VDOM: root, IPv4: 10.0.3.2
  user name
              : tsmith
  worker
              : 0
  duration
              : 6
  auth_type
              : Session
  auth_method : SAML
  pol_id
              : 17
  g_id
              : 8
  user_based
              : 0
  expire
              : no
  LAN:
    bytes_in=16414 bytes_out=308116
  WAN:
    bytes_in=303036 bytes_out=4474
```

### Example 2 - Applying SAML and MFA to a ZTNA TCP forwarding access proxy for RDP connections

In this TCP forwarding access proxy example, RDP connections are allowed to be forwarded to the Windows/EMS server. Traffic to TCP/3389 is allowed through the ZTNA proxy. There are 2 steps to this example: Configure the ZTNA server and Configure the ZTNA policy.

**To configure the ZTNA server for TCP forwarding on TCP/3389:**

**1.** Create a firewall address for the Windows/EMS server: **a.** Go to *Policy & Objects > Addresses* and select *Address*. **b.** Click *Create new*. **c.** Configure the following:

| **Name** | winserver |
|---|---|
| **Interface** | any |
| **Type** | Subnet |
| **IP/Netmask** | 10.88.0.1/32 |

**d.** Click *OK*. **2.** Go to *Policy & Objects > ZTNA* and select the *Traffic Forwarding* tab. Traffic Forwarding Server is selected by default. **3.** Select *Create New*. **4.** Set *Name* to *ZTNA-TCP-SRV*. **5.** Set *Host* to *10.0.3.11*.

<!-- page 2029 -->

**6.** For *ZTNA port*, select *Create New* and enter the following details:

| **Interface** | port3 |
|---|---|
| **IP address** | 10.0.3.11 |
| **Port** | 8443 |
| **Default certificate** | This example uses a wildcard certificate with a Common Name (CN): *.ztnademo.com. This certificate is trusted by the endpoints which will access the ZTNA port. |
| **Name** | 10.0.3.11:8443 |

**7.** Click *OK*. **8.** Define a destination for the winserver: **a.** Remaining in the *Traffic Forwarding* section of ZTNA, select *Destination* from the top menu bar. **b.** Select *Create new* to define a new Destination for winserver access:

| **Name** | WinServer_RDP |
|---|---|
| **Type** | On-premise |
| **Address** | Select the previously created winserver address object |
| **Port** | 3389 |
| **Protocol** | TCP[CK1] |

<!-- page 2030 -->

**c.** Click *OK* to save the destination.

**To configure the ZTNA server for TCP forwarding on TCP/3389 in the CLI:**

**1.** Configure the access proxy VIP:

```
config firewall vip
    edit "10.0.3.11:8443"
        set type access-proxy
        set server-type https
        set extip 10.0.3.11
        set extintf "port3"
        set extport 8443
        set ssl-certificate "ztna-wildcard"
    next
end
```

**2.** Configure the destination:

```
config ztna destination
    edit "WinServer_RDP"
        set address "winserver"
        set mappedport 3389
    next
end
```

**3.** Configure the virtual host:

```
config firewall access-proxy-virtual-host
    edit "10.0.3.11_host"
        set ssl-certificate "ztna-wildcard"
        set host "10.0.3.11"
    next
end
```

**4.** Configure the traffic forward proxy:

```
config ztna traffic-forward-proxy
    edit "ZTNA-TCP-SRV"
        set vip "10.0.3.11:8443"
        set host "10.0.3.11_host"
    next
end
```

<!-- page 2031 -->
**To configure the ZTNA policy for TCP forwarding on TCP/3389:**

**1.** Go to *Policy & Objects > Firewall Policy*, and click *Create New*. **2.** Set *Name* to ZTNA_WINSERVER_RDP_SAML_MFA. **3.** Set *Type* to *ZTNA*. **4.** Set *Incoming Interface* to *port3*. **5.** Set *Source* to *all*. **6.** Set the *User/group* to ztna-saml-users. **7.** Set the *ZTNA port*: 10.0.3.11:8443. **8.** Set the *ZTNA destination*: WinServer_RDP **9.** Configure *Log allowed traffic* to log All sessions. **10.** Configure the remaining settings as necessary.

**11.** Click *OK*.

<!-- page 2032 -->

**To configure the ZTNA policy for TCP forwarding on TCP/3389 using the CLI:**

```
config firewall policy
    edit 1
        set name "ZTNA_WINSERVER_RDP_SAML_MFA"
        set srcintf "port3"
        set dstintf "any"
        set action accept
        set srcaddr "all"
        set dstaddr "10.0.3.11:8443"
        set ztna-destination "WinServer_RDP"
        set schedule "always"
        set logtraffic all
        set nat enable
        set groups "ztna-saml-users"
    next
end
```

**Testing and verification:**

Before connecting, users must have a ZTNA connection rule in FortiClient. This will be configured using Enterprise Management Server (EMS).

**To create a ZTNA Destination in EMS:**

**1.** Go to *Endpoint Profiles > ZTNA Destinations*. Select the desired profile or create a new one. **2.** In the *Name* field, enter the desired name. **3.** In the *Rules* section, click *Add*. **4.** The ZTNA applications is populated with the destination configured on the FortiGate.

**5.** Select the application, then click *Finish*. **6.** The destination now appears as a rule entry. **7.** Click *Save* to save the ZTNA Destinations profile. **8.** Ensure this profile is applied to the endpoint policy assigned to the remote endpoint. **9.** After some time, the FortiClient will receive the profile update and the configuration will appear under the *ZTNA DESTINATION* tab on FortiClient.

<!-- page 2033 -->

**To test the RDP access:**

**1.** On the remote PC, open a new RDP connection. **2.** Enter the IP address 10.88.0.1. By default, RDP session use port 3389. When the connection to the ZTNA application gateway is established, FortiGate will redirect the SAML login request to the FortiAuthenticator IdP. A FortiClient prompt will open with the FortiAuthenticator login screen.

<!-- page 2034 -->

**3.** Enter the username and password then click *Login*. **4.** A second prompt opens asking for the *Token Code*. Enter the code from your FortiToken app, then click *Verify*.

<!-- page 2035 -->

**5.** FortiAuthenticator verifies the token code, determines if the login is successful, then sends the SAML assertion back to the client. **6.** The client redirects the response back to the FortiGate SP. **7.** If the log in was successful, the user can now log on to the RDP session.

**Logs and debugs:**

On the FortiGate, a successful connection can be seen in *Log & Report > Forward Traffic* and *Log & Report* *> ZTNA Traffic*. The CLI can also be used:

```
# execute log filter category 0
# execute log filter field srcip 10.0.3.2
# execute log display
1: date=2026-03-12 time=11:06:49 eventtime=1773338809031245180 tz="-0700" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=13002
srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.88.0.1
dstport=3389 dstintf="port2" dstintfrole="dmz" sessionid=287556 srcuuid="b458a65a-f759-51ea-d7df-
ef2e750026d1" dstuuid="cbf3c8b0-1e33-51f1-8d38-aad44938f061" service="RDP" proxyapptype="ztna-
proxy" proto=6 action="accept" policyid=1 policytype="policy" poluuid="dfc01cba-1c88-51f1-cf94-
b9c10b070486" policyname="ZTNA_WINSERVER_RDP_SAML_MFA" appcat="unscanned" duration=23
user="tsmith" group="ztna-saml-users" authserver="ZTNA-FAC-SAML" vip="10.0.3.11:8443"
vipincomingip=10.0.3.11 accessproxy="ZTNA-TCP-SRV" ztnadestination="WinServer_RDP"
clientdevicemanageable="manageable" clientcert="yes" wanin=0 rcvdbyte=0 wanout=0 lanin=4234
sentbyte=4234 lanout=5459
2: date=2026-03-12 time=11:06:44 eventtime=1773338803583557253 tz="-0700" logid="0000000013"
type="traffic" subtype="forward" level="notice" vd="root" srcip=10.0.3.2 srcport=13004
srcintf="port3" srcintfrole="wan" dstip=10.0.3.7 dstport=443 dstintf="port2" dstintfrole="dmz"
srcuuid="b458a65a-f759-51ea-d7df-ef2e750026d1" dstuuid="a43372f8-06af-51ec-8f86-30b451b2ebe0"
srccountry="Reserved" dstcountry="Reserved" sessionid=287559 proto=6 action="client-rst"
policyid=2 policytype="policy" poluuid="2e840d4e-1184-51ec-63b9-9b805a8b7344" policyname="WAN_to_
FAC" service="HTTPS" trandisp="dnat" tranip=10.88.0.7 tranport=443 appcat="unscanned" duration=10
sentbyte=4873 rcvdbyte=4373 sentpkt=13 rcvdpkt=13
3: date=2026-03-12 time=11:06:26 eventtime=1773338786165014542 tz="-0700" logid="0000000010"
type="traffic" subtype="forward" level="notice" vd="root" srcip=10.0.3.2 srcport=13002
srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.0.3.11
dstport=8443 dstintf="root" dstintfrole="undefined" sessionid=287556 srcuuid="b458a65a-f759-51ea-
d7df-ef2e750026d1" service="tcp/8443" proxyapptype="web-proxy" proto=6 action="accept" policyid=1
policytype="proxy-policy" poluuid="dfc01cba-1c88-51f1-cf94-b9c10b070486" policyname="ZTNA_
WINSERVER_RDP_SAML_MFA" appcat="unscanned" duration=0 vip="10.0.3.11:8443" vipincomingip=10.0.3.11
clientdevicemanageable="manageable" clientcert="yes" wanin=0 rcvdbyte=0 wanout=0 lanin=3910
sentbyte=3910 lanout=4582 msg="Traffic is redirected to SAML authentication."
4: date=2026-03-12 time=11:06:26 eventtime=1773338786073230647 tz="-0700" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=12998
srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.0.3.11
dstport=8443 dstintf="root" dstintfrole="undefined" sessionid=287552 srcuuid="b458a65a-f759-51ea-
d7df-ef2e750026d1" service="tcp/8443" proxyapptype="ztna-proxy" proto=6 action="pending"
policyid=1 policytype="policy" poluuid="dfc01cba-1c88-51f1-cf94-b9c10b070486" policyname="ZTNA_
WINSERVER_RDP_SAML_MFA" appcat="unscanned" duration=0 vip="10.0.3.11:8443" vipincomingip=10.0.3.11
clientdevicemanageable="unknown" clientcert="no" wanin=0 rcvdbyte=0 wanout=0 lanin=1827
sentbyte=1827 lanout=4141
```

<!-- page 2036 -->
Log number four shows that authentication first hits the ZTNA policy and has an action of **pending**.

Log number three shows that the ZTNA policy redirects the traffic to SAML authentication.

Log number two shows that the WAN_to_FAC policy is hit, indicating the remote user is sending traffic to the FortiAuthenticator.

Log number one shows that the ZTNA policy accepts the traffic and the remote user is permitted to access the ZTNA destination. Notice how the dstip and dstport both change from the application gateway (10.0.3.11:8443) to the real destination (10.88.0.1:3389).

Use the following command to show if the FortiGate's WAD process has an active record of the SAML user login:

<!-- page 2037 -->

```
# diagnose wad user list
ID: 6, VDOM: root, IPv4: 10.0.3.2
  user name
              : tsmith
  worker
              : 0
  duration
              : 192
  auth_type
              : Session
  auth_method : SAML
  pol_id
              : 17
  g_id
              : 8
  user_based
              : 0
  expire
              : no
  LAN:
    bytes_in=95081 bytes_out=317409
  WAN:
    bytes_in=303552 bytes_out=72039
```

## Secure LDAP connection from FortiAuthenticator with zero trust tunnel example

When an on-premise Active Directory or LDAP server must be accessed remotely, a secure connection is important. LDAP without security should not be exposed on the internet, as user information and passwords are transferred in plain text.

This example describes how to configure a secure LDAP connection from a remote FortiAuthenticator to an on-premise AD server.

The on-premise FortiGate acts as a ZTNA application gateway to allow the FortiAuthenticator access to the AD using a TCP forwarding access proxy. Traditionally, this requires endpoints to have FortiClient installed with ZTNA destinations configured in order to connect and authenticate with a client certificate. In this scenario, the FortiAuthenticator will operate a local certificate authority, which generates a client certificate for the connection. The local root CA certificate is exported and installed on the FortiGate in order to authenticate and trust the client connection. This replaces the need for a FortiClient EMS server to manage the client certificate and act as the certificate authority.

For detailed configuration steps, see Setting up a zero trust tunnel on the FortiAuthenticator page.

## ZTNA IP MAC based access control example

In this example, firewall policies are configured that use security posture tags to control access between on-net devices and an internal web server. This mode does not require the use of the access proxy, and only uses security posture tags for access control. Traffic is passed when the FortiClient endpoint meets two conditions.

<!-- page 2038 -->

**1.** It is tagged with the *Domain-Users* security posture tag, identifying the device as logged on to the Domain. **2.** It has the *High* importance classification tag indicating the device is High importance and low risk.

Traffic is denied when the FortiClient endpoint is tagged with *Malicious-File-Detected*.

This example assumes that the FortiGate EMS fabric connector is already successfully connected, and a domain has been added to the FortiClient EMS. See Security Fabric connectors on page 4847 and Adding endpoints using an AD domain server

To configure ZTNA in the GUI, go to *System > Feature Visibility*. Search for and enable *Zero Trust* *Network Access*.

**To configure Zero Trust tagging rules on the FortiClient EMS:**

**1.** Log in to the FortiClient EMS. **2.** Go to *Security Posture Tags > Tags*, and click *Create*. **3.** In the *Name* field, enter *Malicious-File-Detected*. **4.** Specify a *User Notification Message*, such as *Malicious File Detected*. **5.** Click *Add Rule* then configure the rule: **a.** For *OS*, select *Windows*. **b.** From the *Rule Type* dropdown list, select *File*. **c.** Enter a file name, such as *C:\virus.txt*. **d.** Click *Save*.

<!-- page 2039 -->

**6.** Click *Save*. **7.** Click *Create* again. **8.** In the *Name* field, enter *Domain-Users*. **9.** Specify a *User Notification Message*, such as *User is part of the domain*. **10.** Click *Add Rule* then configure the rule: **a.** For *OS*, select *Windows*. **b.** From the *Rule Type* dropdown list, select *User in AD Group*. **c.** For *AD Group*, select the *Domain-Users AD group*. **d.** Click *Save*.

<!-- page 2040 -->

**11.** Click *Save*.

**To configure a classification tag on the FortiClient EMS:**

**1.** Go to *Endpoint > All Endpoints*. **2.** Select the computer that will be granted access. This computer should be already registered to FortiClient EMS. **3.** In the *Summary* tab, under *Classification Tags*, click *Add* and then set to High Importance.

**4.** Go to *Fabric & Connectors > Fabric Devices*.

<!-- page 2041 -->

**5.** Select the connecting FortiGate, then click the icon with the square and pencil to edit the FortiGate connector. **6.** Under *Tag Types Being Shared*, add *Classification Tags*.

**7.** Click *Update*. The connector should reflect two black tags to indicate two tag types being shared.

**To configure a firewall policy with IP/MAC based access control to deny traffic in the GUI:**

**1.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **2.** Set *Name* to *block-internal-malicious-access*. **3.** Set *Action* to *DENY*. **4.** Set *Type* to *Standard*. **5.** Set *Incoming Interface* to *port1*. **6.** Set *Outgoing Interface* to *port2*. **7.** Set *Source* to *all*.

<!-- page 2042 -->

**8.** Enable *Security posture tag* and select *[IP TAG] Malicious-File-Detected*. **9.** Set *Destination* to the address of the Web server. If no address is created, create a new address object for 10.88.0.3/32. **10.** Set *Service* to *ALL*. **11.** Enable *Log Violation Traffic*. **12.** Configuring the remaining settings as needed.

**13.** Click *OK*.

<!-- page 2043 -->

**To configure a firewall policy with IP/MAC based access control to allow access in the GUI:**

**1.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **2.** Set *Name* to *allow-internal-access*. **3.** Set *Action* to *ACCEPT*. **4.** Set *Type* to *Standard*. **5.** Set *Incoming interface* to *port1*. **6.** Set *Outgoing interface* to *port2*. **7.** Set *Source* to *all*. **8.** Enable *Security posture tag* and select *[MAC TAG] Domain-Users*, and set the *And any of* field to *[CLASS* *MAC] High*. The secondary group of tags is used with a logical And operator. The secondary group tags can be same or different types than the primary group. **9.** Set *Destination* to the address of the Web server. **10.** Set *Service* to *ALL*. **11.** Enable *Log allowed traffic* and set it to *All Sessions*. **12.** Configuring the remaining settings as needed. **13.** Click *OK*.

**To configure firewall policies with IP/MAC based access control to block and allow access in the CLI:**

```
  config firewall policy
     edit 17
         set name "block-internal-malicious-access"
         set srcintf "port1"
         set dstintf "port2"
         set ztna-status enable
         set srcaddr "all"
         set dstaddr "Webserver"
         set ztna-ems-tag "EMS1_ZTNA_Malicious-File-Detected"
         set schedule "always"
         set service "ALL"
         set logtraffic all
     next
     edit 19
         set name "allow-internal-access"
         set srcintf "port1"
         set dstintf "port2"
         set action accept
         set ztna-status enable
         set srcaddr "all"
         set dstaddr "Webserver"
         set ztna-ems-tag "MAC_EMS1_ZTNA_Domain-Users"
         set ztna-ems-tag-secondary "MAC_EMS1_CLASS_High"
         set schedule "always"
         set service "ALL"
         set logtraffic all
         set nat enable
    next
end
```

<!-- page 2044 -->
When multiple tags are selected with `set ztna-ems-tag <tags>`, matching occurs using a logical OR operator. Any single tag that matches will return true. The `set ztna-ems-tag-secondary <tags>` command allows a second group of tags to be specified that is used with a logical And operator. The secondary group tags can be same or different types than the primary group. The `set ztna-tags-match-logic {and | or}` command does not change the logical operator. It is applied by WAD to tags selected for ZTNA proxy-policy.

### Testing the access to the web server from the on-net client endpoint

**Access allowed:**

**1.** On the internal PC, open FortiClient. **2.** On the *Zero Trust Telemetry* tab, make sure that you are connected to the EMS server. **3.** Open a browser and enter the address of the server. **4.** The FortiGate matches your security posture by verifying your security posture tags and matching the corresponding `allow-internal-access` firewall policy, and you are allowed access to the web server.

**Access denied:**

**1.** On the internal PC, trigger the Zero Trust Tagging Rule by creating the file in C:\virus.txt. **2.** Open a browser and enter the address of the server. **3.** FortiGate checks your security posture. Because EMS has tagged the PC with the *Malicious-File-Detected* tag, it matches the *block-internal-malicious-access* firewall policy. **4.** You are denied access to the web server.

<!-- page 2045 -->

### Logs and debugs

**Access allowed:**

```
# diagnose endpoint ec-shm list
Record #0:
IP Address = 10.0.1.2
                MAC Address = 02:09:0f:00:01:02
                MAC list =
                VDOM = root (0)
                EMS serial number: FCTEMS8825007166
                EMS tenant id: 00000000000000000000000000000000
                Client cert SN: 6FEF191AE3132C065C2888C81B413B64D7AC17FB
                Public IP address: 148.230.50.86
                Quarantined: no
                Online status: online
                Registration status: registered
                On-net status: off-net
                Gateway Interface: port1
                FortiClient version: 7.4.5
                AVDB version: 1.0
                FortiClient app signature version: 35.189
                FortiClient vulnerability scan engine version: 3.15
                FortiClient UID: 9A016B5A6E914B42AD4168C066EB04CA
                Host Name: WIN10-01
                OS Type: WIN64
                OS Version: Microsoft Windows 10 Professional Edition, 64-bit (build 19045)
                Domain: fortiad.info
                Last Login User: tsmith
                Owner: @fortiad.info
                Host Model: Standard PC (i440FX + PIIX, 1996)
                Host Manufacturer: QEMU
                CPU Model: Intel Xeon Processor (SapphireRapids)
                Memory Size: 8095
                AV Feature: 1
                FW Feature: 1
                WF Feature: 1
                AS Feature: 0
                VS Feature: 1
                VN Feature: 1
                Last vul message received time: Tue Mar 24 12:10:47 2026
                Last vul scanned time: Sun Mar 22 07:00:03 2026
                Last vul statistic: critical=0, high=0, medium=0, low=3, info=0
                Avatar fingerprint:
                Avatar source username: Tom Smith
                Avatar source email:
                Avatar source: OS
                Phone number:
                Issued time in seconds: 1774379409
                JWT expiry time in seconds: 0 (Current time in seconds: 1774380150)
                Subscribed only: false
                Sendall: disabled
                Number of Routes: (1)
                        Gateway Route #0:
                                - IP:10.0.1.2, MAC:02:09:0f:00:01:02, VPN: no
                                - Interface:port1, VDOM:root (0), SN: FGVM02TM25011014
                                - Gateway IP:0.0.0.0, MAC:02:09:0f:00:03:01
# diagnose wad dev query-by uid 9A016B5A6E914B42AD4168C066EB04CA FCTEMS8825007166
00000000000000000000000000000000
Attr of type=0, length=83, value(ascii)=9A016B5A6E914B42AD4168C066EB04CA
Attr of type=7, length=8, value(ascii)=i
Attr of type=4, length=13, value(ascii)=@fortiad.info
Attr of type=6, length=1, value(ascii)=true
Attr of type=9, length=1, value(ascii)=1
Attr of type=5, length=40, value(ascii)=6FEF191AE3132C065C2888C81B413B64D7AC17FB
Attr of type=3, length=76, value(ascii)=ZTNA_all_registered_clients_
FCTEMS882500716600000000000000000000000000000000
Attr of type=3, length=66, value(ascii)=ZTNA_Domain-Users_
FCTEMS882500716600000000000000000000000000000000
Attr of type=3, length=59, value(ascii)=CLASS_High_
FCTEMS882500716600000000000000000000000000000000
Response termination due to no more data
# diagnose firewall dynamic list
 List all dynamic addresses:
 ...
MAC dynamic addresses in VDOM root(vfid: 0):
 ...
CMDB name: MAC_EMS1_ZTNA_Domain-Users
TAG name: Domain-Users
MAC_EMS1_ZTNA_Domain-Users: ID(153)
        MAC(02:09:0f:00:01:02)
Total MAC dynamic addresses: 1.
 ...
CMDB name: MAC_EMS1_CLASS_High
TAG name: High
MAC_EMS1_CLASS_High: ID(52)
        MAC(02:09:0f:00:01:02)
Total MAC dynamic addresses: 1.
 ...
CMDB name: MAC_EMS1_ZTNA_Domain-Users
TAG name: Domain-Users
MAC_EMS1_ZTNA_Domain-Users: ID(153)
        MAC(02:09:0f:00:01:02)
Total MAC dynamic addresses: 1.
# diagnose test application fcnacd 7
#ID:0
UID:
         9A016B5A6E914B42AD4168C066EB04CA
EMS:
         FCTEMS8825007166 00000000000000000000000000000000
State:
         sysinfo:1, tag:1, tagsz:1, out-of-sync:0, ref:1
Owner:
         @fortiad.info
Cert SN: 6FEF191AE3132C065C2888C81B413B64D7AC17FB
online:
         Yes
Sub TS:
         1774380310
Route IP:10.0.1.2, vdom:root(0)
idx:0, ttdl:1
                name:all_registered_clients
idx:2, ttdl:1
                name:Domain-Users
idx:3, ttdl:2
                name:High
# execute log filter field srcip 10.0.1.2
# execute log display
1: date=2026-03-24 time=12:15:29 eventtime=1774379729258821761 tz="-0700" logid="0000000013"
type="traffic" subtype="forward" level="notice" vd="root" srcip=10.0.1.2 srcport=8290
srcintf="port1" srcintfrole="undefined" dstip=10.88.0.3 dstport=9043 dstintf="port2"
dstintfrole="dmz" srcuuid="b458a65a-f759-51ea-d7df-ef2e750026d1" dstuuid="592dfb72-0775-51ec-aa79-
94bd9894388c" emstag="MAC_EMS1_ZTNA_Domain-Users" emstag2="MAC_EMS1_CLASS_High"
srccountry="Reserved" dstcountry="Reserved" sessionid=41193 proto=6 action="close" policyid=19
policytype="policy" poluuid="6006181c-27b4-51f1-02e2-dbc9951e19dd" policyname="allow-internal-
access" service="tcp/9043" trandisp="snat" transip=10.88.0.254 transport=8290 appcat="unscanned"
duration=3 sentbyte=4095 rcvdbyte=311977 sentpkt=30 rcvdpkt=225
fctuid="9A016B5A6E914B42AD4168C066EB04CA" unauthuser="tsmith" unauthusersource="forticlient"
srcdomain="fortiad.info" srcremote=148.230.50.86
```

<!-- page 2047 -->
**Access denied:**

```
# diagnose wad dev query-by uid 9A016B5A6E914B42AD4168C066EB04CA FCTEMS8825007166
00000000000000000000000000000000
Attr of type=0, length=83, value(ascii)=9A016B5A6E914B42AD4168C066EB04CA
Attr of type=7, length=8, value(ascii)=i
Attr of type=4, length=13, value(ascii)=@fortiad.info
Attr of type=6, length=1, value(ascii)=true
Attr of type=9, length=1, value(ascii)=1
Attr of type=5, length=40, value(ascii)=6FEF191AE3132C065C2888C81B413B64D7AC17FB
Attr of type=3, length=76, value(ascii)=ZTNA_all_registered_clients_
FCTEMS882500716600000000000000000000000000000000
Attr of type=3, length=76, value(ascii)=ZTNA_Critical-Vulnerability_
FCTEMS882500716600000000000000000000000000000000
Attr of type=3, length=66, value(ascii)=ZTNA_Domain-Users_
FCTEMS882500716600000000000000000000000000000000
Attr of type=3, length=59, value(ascii)=CLASS_High_
FCTEMS882500716600000000000000000000000000000000
Attr of type=3, length=77, value(ascii)=ZTNA_Malicious-File-Detected_
FCTEMS882500716600000000000000000000000000000000
Response termination due to no more data
# diagnose firewall dynamic list
  List all dynamic addresses:
  ...
 CMDB name: EMS1_ZTNA_Malicious-File-Detected
TAG name: Malicious-File-Detected
EMS1_ZTNA_Malicious-File-Detected: ID(205)
        ADDR(10.0.1.2)
Total IP dynamic ipblocks: 1.
Total IP dynamic range blocks: 0.
Total IP dynamic addresses: 1.
# diagnose test application fcnacd 7
 #ID:0
UID:
         9A016B5A6E914B42AD4168C066EB04CA
EMS:
         FCTEMS8825007166 00000000000000000000000000000000
State:
         sysinfo:1, tag:1, tagsz:1, out-of-sync:0, ref:1
Owner:
         @fortiad.info
Cert SN: 6FEF191AE3132C065C2888C81B413B64D7AC17FB
online:
         Yes
Sub TS:
         1774380310
Route IP:10.0.1.2, vdom:root(0)
idx:0, ttdl:1
                name:all_registered_clients
idx:2, ttdl:1
                name:Domain-Users
idx:3, ttdl:2
                name:High
idx:4, ttdl:1
                name:Malicious-File-Detected
# execute log filter field srcip 10.0.1.2
# execute log filter field policyid 17
# execute log display
2: date=2026-03-25 time=06:10:27 eventtime=1774444227233285909 tz="-0700" logid="0000000013"
type="traffic" subtype="forward" level="notice" vd="root" srcip=10.0.1.2 srcport=10313
srcintf="port1" srcintfrole="undefined" dstip=10.88.0.3 dstport=9043 dstintf="port2"
dstintfrole="dmz" srcuuid="b458a65a-f759-51ea-d7df-ef2e750026d1" dstuuid="592dfb72-0775-51ec-aa79-
94bd9894388c" emstag="EMS1_ZTNA_Malicious-File-Detected" srccountry="Reserved"
dstcountry="Reserved" sessionid=68514 proto=6 action="deny" policyid=17 policytype="policy"
poluuid="551cbf70-27a3-51f1-619d-0258bb4090b8" policyname="block-internal-malicious-access"
service="tcp/9043" trandisp="noop" appcat="unscanned" duration=0 sentbyte=0 rcvdbyte=0 sentpkt=0
rcvdpkt=0 fctuid="9A016B5A6E914B42AD4168C066EB04CA" unauthuser="tsmith"
unauthusersource="forticlient" srcdomain="fortiad.info" srcremote=148.230.50.86 crscore=30
craction=131072 crlevel="high"
```

<!-- page 2049 -->
## ZTNA IPv6 examples

IPv6 can be configured in ZTNA in several scenarios:

- IPv6 Client — IPv6 Access Proxy — IPv6 Server

- IPv6 Client — IPv6 Access Proxy — IPv4 Server

- IPv4 Client — IPv4 Access Proxy — IPv6 Server

- IPv6 EMS tags in dual stack firewall policies

These examples show the basic configuration for each scenario. It is assumed that the EMS fabric connector is already successfully connected.

### Example 1: IPv6 Client — IPv6 Access Proxy — IPv6 Server

**To configure the FortiGate:**

**1.** Configure the IPv6 access proxy VIP:

```
config firewall vip6
    edit "zv6"
        set type access-proxy
        set extip 2000:172:18:62::66
        set server-type https
        set extport 6443
        set ssl-certificate "cert"
    next
end
```

**2.** Configure a virtual host:

```
config firewall access-proxy-virtual-host
    edit "vhost_ipv6"
        set ssl-certificate "cert"
        set host "webserver.test.com"
    next
end
```

The client uses this address to connect to the access proxy.

<!-- page 2050 -->

**3.** Configure an IPv6 web proxy and IPv6 api-gateway, apply the VIP6 and virtual host to it, and assign an IPv6 address to the realserver:

```
config ztna web-proxy
    edit "zs6"
        set vip "zv6"
        set host "vhost_ipv6"
        config api-gateway6
            edit 1
                config realservers
                    edit 1
                        set ip 2000:172:16:200::209
                    next
                end
            next
        end
    next
end
```

**4.** Configure a ZTNA policy:

```
config firewall policy
    edit 1
        set name "ztna_rule"
        set srcintf "port2"
        set dstintf "any"
        set action accept
        set srcaddr6 "all"
        set dstaddr6 "zs6"
        set schedule "always"
        set logtraffic all
    next
end
```

**To test the configuration:**

**1.** On an IPv6 client, ensure that the address webserver.test.com resolves to the IPv6 VIP address of 2000:172:18:62::66. **2.** In a browser, connect to https://webserver.test.com:6443. **3.** After device certificate verification, the browser will open up the webpage on the IPv6 real server. **4.** In the Forward Traffic Log, the following log is available:

```
1: date=2026-03-03 time=14:46:14 eventtime=1772577974130406404 tz="-0800" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=2000:10:1:100::214 srcport=55957
srcintf="port2" srcintfrole="undefined" dstcountry="Reserved" srccountry="Reserved"
dstip=2000:172:16:200::209 dstport=443 dstintf="port1" dstintfrole="undefined" sessionid=9174
srcuuid="b458a65a-f759-51ea-d7df-ef2e750026d1" dstuuid="01b612e6-174a-51f1-1a3d-b3293e8efa12"
service="HTTPS" proxyapptype="ztna-proxy" proto=6 action="accept" policyid=1
policytype="policy" poluuid="693c3e3e-174c-51f1-3e13-715130a1a107" policyname="ztna_rule"
appcat="unscanned" duration=129 gatewayid=1 realserverid=1 vip="zv6"
vipincomingip=2000:172:18:62::66 accessproxy="zs6"
clientdeviceid="9A016B5A6E914B42AD4168C066EB04CA" clientdevicemanageable="manageable"
clientdeviceems="FCTEMS8825007166" clientdevicetags="CLASS_Low/ all_registered_clients"
clientcert="yes" emsconnection="online" wanin=303009 rcvdbyte=303009 wanout=4424 lanin=4220
sentbyte=4220 lanout=305716 fctuid="9A016B5A6E914B42AD4168C066EB04CA"
```

<!-- page 2051 -->
### Example 2: IPv6 Client — IPv6 Access Proxy — IPv4 Server

**To configure the FortiGate:**

**1.** Configure the IPv6 access proxy VIP:

```
config firewall vip6
    edit "zv6"
        set type access-proxy
        set extip 2000:172:18:62::66
        set server-type https
        set extport 6443
        set ssl-certificate "cert"
    next
end
```

**2.** Configure a virtual host:

```
config firewall access-proxy-virtual-host
    edit "vhost_ipv6"
        set ssl-certificate "cert"
        set host "webserver.test.com"
    next
end
```

The client uses this address to connect to the access proxy. **3.** Configure an IPv6 web proxy and api-gateway, apply the VIP6 and virtual host to it, and assign an IPv4 address to the realserver:

```
config ztna web-proxy
    edit "zs6"
        set vip "zv6"
        set host "vhost_ipv6"
        config api-gateway
            edit 1
                config realservers
                    edit 1
                        set ip 172.16.200.209
                    next
                end
            next
        end
    next
end
```

**4.** Configure a ZTNA policy:

<!-- page 2052 -->

```
config firewall policy
    edit 1
        set name "ztna_rule"
        set srcintf "port2"
        set dstintf "any"
        set action accept
        set srcaddr6 "all"
        set dstaddr6 "zs6"
        set schedule "always"
        set logtraffic all
    next
end
```

**To test the configuration:**

**1.** On an IPv6 client, ensure that the address webserver.test.com resolves to the IPv6 VIP address of 2000:172:18:62::66. **2.** In a browser, connect to https://webserver.test.com:6443. **3.** After device certificate verification, the browser will open up the webpage on the IPv4 real server. **4.** In the Forward Traffic Log, the following log is available:

```
1: date=2026-03-03 time=14:46:14 eventtime=1772577974130406404 tz="-0800" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=2000:10:1:100::214 srcport=55957
srcintf="port2" srcintfrole="undefined" dstcountry="Reserved" srccountry="Reserved"
dstip=172.16.200.209 dstport=443 dstintf="port1" dstintfrole="undefined" sessionid=9174
srcuuid="b458a65a-f759-51ea-d7df-ef2e750026d1" dstuuid="01b612e6-174a-51f1-1a3d-b3293e8efa12"
service="HTTPS" proxyapptype="ztna-proxy" proto=6 action="accept" policyid=1
policytype="policy" poluuid="693c3e3e-174c-51f1-3e13-715130a1a107" policyname="ztna_rule"
appcat="unscanned" duration=129 gatewayid=1 realserverid=1 vip="zv6"
vipincomingip=2000:172:18:62::66 accessproxy="zs6"
clientdeviceid="9A016B5A6E914B42AD4168C066EB04CA" clientdevicemanageable="manageable"
clientdeviceems="FCTEMS8825007166" clientdevicetags="CLASS_Low/ all_registered_clients"
clientcert="yes" emsconnection="online" wanin=303009 rcvdbyte=303009 wanout=4424 lanin=4220
sentbyte=4220 lanout=305716 fctuid="9A016B5A6E914B42AD4168C066EB04CA"
```

### Example 3: IPv4 Client — IPv4 Access Proxy — IPv6 Server

**To configure the FortiGate:**

**1.** Configure the IPv4 access proxy VIP:

```
config firewall vip
    edit "zv4"
        set type access-proxy
        set extip 172.18.62.66
        set extintf "port2"
        set server-type https
        set extport 4443
        set ssl-certificate "cert"
    next
end
```

<!-- page 2053 -->
**2.** Configure a virtual host:

```
config firewall access-proxy-virtual-host
    edit "vhost_ipv4"
        set ssl-certificate "cert"
        set host "qa.test.com"
    next
end
```

The client uses this address to connect to the access proxy. **3.** Configure an IPv4 web proxy and IPv6 api-gateway, apply the VIP and virtual host to it, and assign an IPv6 address to the realserver:

```
config ztna web-proxy
    edit "zs4"
        set vip "zv4"
        set host "vhost_ipv4"
        config api-gateway6
            edit 1
                config realservers
                    edit 1
                        set ip 2000:172:16:200::209
                    next
                end
            next
        end
    next
end
```

**4.** Configure a ZTNA policy:

```
config firewall policy
    edit 1
        set name "ztna_rule"
        set srcintf "port2"
        set dstintf "any"
        set action accept
        set srcaddr "all"
        set dstaddr "zs4"
        set schedule "always"
        set logtraffic all
    next
end
```

**To test the configuration:**

**1.** On an IPv4 client, ensure that the address webserver.test.com resolves to the IPv4 VIP address of 172.18.62.66. **2.** In a browser, connect to https://webserver.test.com:6443.

<!-- page 2054 -->

**3.** After device certificate verification, the browser will open up the webpage on the IPv6 real server. **4.** In the Forward Traffic Log, the following log is available:

```
1: date=2026-03-03 time=14:46:14 eventtime=1772577974130406404 tz="-0800" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.1.100.206 srcport=55957
srcintf="port2" srcintfrole="undefined" dstcountry="Reserved" srccountry="Reserved"
dstip=2000:172:16:200::209 dstport=443 dstintf="port1" dstintfrole="undefined" sessionid=9174
srcuuid="b458a65a-f759-51ea-d7df-ef2e750026d1" dstuuid="01b612e6-174a-51f1-1a3d-b3293e8efa12"
service="HTTPS" proxyapptype="ztna-proxy" proto=6 action="accept" policyid=1
policytype="policy" poluuid="693c3e3e-174c-51f1-3e13-715130a1a107" policyname="ztna_rule"
appcat="unscanned" duration=129 gatewayid=1 realserverid=1 vip="zv4"
vipincomingip=172.18.62.66 accessproxy="zs4" clientdeviceid="9A016B5A6E914B42AD4168C066EB04CA"
clientdevicemanageable="manageable" clientdeviceems="FCTEMS8825007166"
clientdevicetags="CLASS_Low/ all_registered_clients" clientcert="yes" emsconnection="online"
wanin=303009 rcvdbyte=303009 wanout=4424 lanin=4220 sentbyte=4220 lanout=305716
fctuid="9A016B5A6E914B42AD4168C066EB04CA"
```

### Example 4: IPv6 EMS tags in dual stack firewall policies

**To configure the FortiGate:**

**1.** Go to *Policy & Objects > ZTNA > Security Posture Tags > IPv6 Tag* to verify that FortiGate has IPv6 tags from FortiClient EMS:

**2.** Go to *Policy & Objects > Firewall Policy*, create or edit a firewall policy with IPv4 and IPv6 source addresses, and add IPv6 EMS security posture tag:

<!-- page 2055 -->

**To configure the FortiGate in the CLI:**

**1.** Verify the EMS tag in the CLI:

```
# show firewall address6
config firewall address6
    ...
    edit "EMS7_ZTNA_ems_linux31_management_tag"
        set uuid 880ef31c-fcba-51f0-e348-1f01acd82c22
        set type dynamic
        set sub-type ems-tag
        set dirty clean
        set obj-tag "ems_linux31_management_tag"
        set tag-type "zero_trust"
    next
    ...
end
```

**2.** Apply the tag in a firewall policy:

```
config firewall policy
    edit 1
        set name "lan_2_wan1"
        set srcintf "lan"
        set dstintf "wan1"
        set action accept
        set ztna-status enable
        set srcaddr "all"
        set dstaddr "all"
        set srcaddr6 "all"
        set dstaddr6 "all"
        set ztna-ems-tag6 "EMS7_ZTNA_ems_linux31_management_tag"
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set nat enable
    next
end
```

<!-- page 2056 -->
## ZTNA Zero Trust application gateway example

The Zero Trust application gateway (ZTAG) for SaaS applications delivers Zero Trust Network Access (ZTNA) to companies that deploy SaaS applications and services in the cloud. A Zero Trust application gateway is deployed in the cloud, protecting resources on the private subnets by enforcing security and access control.

A Zero Trust application gateway can be deployed directly on AWS, Azure, and VMware. The deployment template can configure the necessary ZTNA settings to get the ZTNA configurations started.

## ZTNA SaaS application access control with Inline CASB

The FortiGate ZTNA application gateway can be configured to act as an inline cloud access security broker (CASB) by providing access control to software-as-a-service (SaaS) traffic using ZTNA access control rules and an inline CASB profile. A CASB sits between users and their cloud service to enforce security policies as they access cloud-based resources.

The following components are required to use the ZTNA inline CASB feature:

<!-- page 2057 -->

- The FortiGuard Inline CASB Database (ICDB) used by the FortiGate and FortiClient EMS. This database includes all FQDNs related to specific SaaS applications and corresponding FortiGuard packages for FortiOS and FortiClient.

- A FortiGate ZTNA TCP forwarding access proxy configuration that specifies SaaS application destinations using application names defined in the ICDB.

- ZTNA connection rules for SaaS traffic that are provisioned using FortiClient EMS (version 7.2.2 and later).

- FortiClient (version 7.2.0 and later) installed on the user's machine to receive the ZTNA connection rules for SaaS traffic from FortiClient EMS.

### Syntax

Users can configure the ZTNA application gateway using the SaaS proxy access type and conveniently specify SaaS application destinations by application name or by application group name without needing to manually search for and enter FQDNs specific to each SaaS application. This can be configured in the GUI or in the CLI.

**To configure a ZTNA service/server mapping to use SaaS in the GUI:**

**To configure a ZTNA application gateway to use SaaS in the CLI:**

```
config firewall access-proxy
    edit <name>
        config api-gateway
            edit <ID>
                set url-map "/saas"
                set service saas
                set application <app 1> [app 2] ...
            next
        end
    next
end
```

<!-- page 2058 -->
### Example

In this example, the FortiGate is configured as a ZTNA application gateway with a VIP of 10.0.3.15 and uses the SaaS access proxy type. SaaS application Gmail is allowed, but the action of uploading an attachment on Gmail is blocked.

**To configure the ZTNA server object in the GUI:**

**1.** Go to *Policy & Objects > ZTNA > Traffic Forwarding > Traffic Forwarding Server*. **2.** Click *Create new*. **3.** Set *Name* to *ZTNA-SaaS-Access*. **4.** Set *Host* to *10.0.3.15* **5.** Set *ZTNA port* to *Create new* and configure the following:

| **Option** | **Value** |
|---|---|
| *Interface* | port3 |
| *IP Address* | 10.0.3.15 |
| *Port* | 443 |
| *Default Certificate* | This example uses a wildcard certificate with a Common Name (CN): *.ztnademo.com. This certificate is trusted by the endpoints which will access the ZTNA port. |
| *Name* | SaaS:443 |

Verify that the IP address and port do not conflict with management access to the interface. Otherwise, change the IP address to another address on that subnet.

**6.** Click *OK*.

<!-- page 2059 -->

**7.** Go to *Policy & Objects > ZTNA > Traffic Forwarding > Destination*. **8.** Click Create new and configure the following:

| **Option** | **Value** |
|---|---|
| *Name* | SaaS |
| *Type* | SaaS |
| *SaaS Application* | gmail |
| *Protocol* | ALL |

**9.** Click *OK*.

**To configure the Inline CASB profile in the GUI:**

**1.** Enable Inline CASB in the GUI: **a.** Go to *System > Feature Visibility*. **b.** Search for and enable *Inline-CASB*. **c.** Click *Apply*. **2.** Go to *Security Profiles > Inline-CASB* and click *Create new*. **3.** Name the new profile *Gmail-CASB*. **4.** In the *SaaS Applications* table, click *Create new*. **5.** In *Select application*, select *Gmail*. **6.** Click *Next*. **7.** In *Privilege control*, right-click the entry and select *Block*. **8.** Click *OK*.

**9.** Click *OK*.

**To configure the ZTNA policy in the GUI:**

**1.** Go to *Policy & Objects > Firewall Policy*. **2.** Click *Create new* and configure the following:

<!-- page 2060 -->

| **Option** | **Value** |
|---|---|
| *Name* | ZTNA-SaaS-Access |
| *Type* | ZTNA |
| *Incoming Interface* | WAN (port3) |
| *Source* | All |
| *User/group* | <include, if needed> |
| *Security posture tag* | <include, if needed> |
| *ZTNA port* | SaaS:443 |
| *ZTNA destination* | SaaS |
| *Inline-CASB* | Gmail-CASB |
| *SSL inspection* | custom-deep-inspection |
| *Log allowed traffic* | All sessions |

**3.** Click *OK*. **4.** Click *OK* to confirm the use of full SSL Inspection. Ensure that your clients trust the CA that is used in the SSL Inspection profile.

Optionally, if user authentication is configured, the ZTNA rule (`set users` or `set groups`), configure the authentication scheme and rule (see Applying user authentication in the ZTNA Deployment guide).

Before connecting, the users must have corresponding ZTNA Destinations in FortiClient. In FortiClient EMS, configure SaaS applications in *Endpoint Profiles > ZTNA Destinations* and push application destinations to FortiClient.

**To configure the FortiClient EMS:**

This step assumes the FortiGate and FortiClient EMS connector has been configured. See Fabric devices in the EMS Administration Guide and Configuring FortiClient EMS on page 4870.

**1.** On FortiClient EMS, go to *Endpoint Profiles > ZTNA Destinations*. **2.** Edit the *Default* profile. **3.** Next to *Name*, click *Advanced*. **4.** Click the eye icon beside *ZTNA Destination Profile* to enable this profile to be viewed on the FortiClient. **5.** Under *Rules*, click *Add* . The *ZTNA applications* dialog is displayed. **6.** Select the gmail application as defined on the FortiGate.

**7.** Click *Finish*.

<!-- page 2061 -->

**8.** Click *Save*. The FortiClient endpoints will synchronize the destination from EMS.

### Testing and results

Once connected, the FortiClient retrieves the list of hosted ZTNA services, including the SaaS service, and adds corresponding ZTNA connection rules for the configured SaaS applications.

Connect to Gmail from a browser. The traffic is allowed.

After closing the session, the corresponding traffic logs can be viewed from the FortiGate GUI or from the CLI.

```
# execute log filter field subtype ztna
# exec log display
1: date=2026-03-31 time=09:06:21 eventtime=1774973182173477239 tz="-0700" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=55150
srcintf="port3" srcintfrole="wan" dstcountry="United States" srccountry="Reserved"
dstip=142.251.186.95 dstport=443 dstintf="port3" dstintfrole="wan" sessionid=1956
srcuuid="b458a65a-f759-51ea-d7df-ef2e750026d1" service="HTTPS" proxyapptype="ztna-proxy" proto=6
action="accept" policyid=17 policytype="policy" poluuid="59192848-2d11-51f1-b37c-286a7f89f5af"
policyname="ZTNA-SaaS-Access" appcat="unscanned" duration=1 vip="SaaS:443" vipincomingip=10.0.3.15
accessproxy="ZTNA-SaaS-Access" clientdevicemanageable="manageable" clientcert="yes" wanin=0
rcvdbyte=0 wanout=1509 lanin=3852 sentbyte=3852 lanout=3129
```

Connect to Gmail from a browser again. This time, compose an email and attach a file. This action will be blocked.

After closing the session, the corresponding *UTM > CASB* logs can be viewed from the FortiGate GUI or from the CLI.

```
# exec log filter reset
# exec log filter category utm-casb
# exec log display
1: date=2026-03-31 time=09:08:42 eventtime=1774973321505383780 tz="-0700" logid="2500010000"
type="utm" subtype="casb" eventtype="casb" level="warning" vd="root" policyid=17
poluuid="59192848-2d11-51f1-b37c-286a7f89f5af" policytype="policy" sessionid=2007 srcip=10.0.3.2
dstip=142.251.116.19 srcport=55181 dstport=443 srcintf="port3" srcintfrole="wan"
srcuuid="b458a65a-f759-51ea-d7df-ef2e750026d1" dstintf="port3" dstintfrole="wan" proto=6
url="https://mail.google.com/_/upload?authuser=0&dcp=asu-n" action="block" profile="Gmail-CASB"
saasapp="google-gmail" useractivity="google-gmail-upload-local-file" subaction="monitor"
tenantmatch="missed" activitycategory="activity-control" msg="CASB access was blocked because it
contained banned activity."
```

<!-- page 2062 -->
## ZTNA application gateway with KDC to access shared drives

Fortinet technical support cannot troubleshoot third-party applications involved in this solution.

Kerberos Key Distribution Center (KDC) proxy protocol can be used to remotely authenticate domain users and issue Kerberos tickets. A remote user can use the same Kerberos ticket to authenticate when remotely accessing shared drives through ZTNA application gateway.

The following options are available when setting up ZTNA application gateway on TCP 445 for remote access to mapped drives:

- Create the mapped drive using the server’s IP address, which uses Windows NT LAN Manager (NTLM) to authenticate users.

- Create the mapped drive using the server’s FQDN (or DNS name), which requires Kerberos authentication.

The preferred way to create mapped drives is using the server’s DNS name. KDC proxy protocol can be a reliable way to initiate Kerberos authentication for remote users to seamlessly access mapped drives and requires the following steps:

**1.** Set up the KDC proxy service on a server. **2.** Set up the ZTNA application gateway for mapped drives.

The KDC Proxy only works for domain-joined workstations.

### Setting up the KDC proxy service

The following steps are required to set up the KDC proxy service on a server:

**1.** Deploy a server that is joined to the domain and create a trusted certificate. **2.** Configure the KDC proxy service on the server. **3.** Configure clients to use the KDC proxy. **4.** If client machines cannot retrieve group policy updates, configure registry keys on the clients.

### Deploying a server and creating a certificate

Deploy a server that is joined to the domain. At a minimum, the server must have a public network interface with a domain name pointed to it. Clients will connect to the server over the internet. For networking, you can forward port 443 if necessary.

Create a trusted certificate for the public domain name of the proxy endpoint:

- Domain: fortitest.net

- KDC proxy: kdcproxy.fortitest.net

<!-- page 2063 -->

The KDC proxy service is present on the server, but not configured.

### Configuring the KDC proxy service on the server

The KDC proxy service must be configured before it can be started.

**To configure the server:**

**1.** Start an elevated command prompt, and configure a URL ACL for the endpoint:

```
netsh http add urlacl url=https://+:443/KdcProxy user="NT authority\Network Service"
```

**2.** Associate the certificate created previously with the endpoint:

```
netsh http add sslcert ipport=0.0.0.0:443 certhash=<thumbprint of your certificate> appid=
{generated Guid}
```

This association instructs `HTTP.SYS` to use the certificate when connections occur over HTTPS. For example: `netsh http add sslcert ipport=0.0.0.0:443` `certhash=aaaabbbbccccddddeeeeffff0000111122223333 appid={aaaaaaaa-bbbb-cccc-dddd-aaaabbbbcccc}`

For `appid` you should generate a random GUID here. From PowerShell try `[Guid]::NewGuid()`. The `certhash` is the thumbprint of your certificate. If the certificate contains extensions for CRL or AIA, those URLs should be reachable from the remote client.

**3.** If not using smart card certificates (or Windows Hello) for authentication, disable the certificate authentication requirement:

```
REG ADD "HKLM\SYSTEM\CurrentControlSet\Services\KPSSVC\Settings" /v HttpsClientAuth /t REG_
DWORD /d 0x0 /f
```

**4.** Additionally if not using certificates, enable password authentication:

```
REG ADD "HKLM\SYSTEM\CurrentControlSet\Services\KPSSVC\Settings" /v
DisallowUnprotectedPasswordAuth /t REG_DWORD /d 0x0 /f
```

**5.** Configure the KDC Proxy Service (KPSSVC) to start automatically:

```
sc config kpssvc start=auto
```

**6.** Start the service:

```
net start kpssvc
```

### Configuring clients to use a KDC proxy

Clients must be configured to use a KDC proxy. This can be done through GPO or through modifying the registry directly. The GPO path is:

<!-- page 2064 -->

```
Computer Configuration\Policies\Administrative Templates\System\Kerberos\Specify KDC proxy servers
for Kerberos clients
```

Enabling this policy requires setting a realm-to-value mapping. The realm is your domain name, starting with a period (for example `".fortitest.net"`), or a `"*"` to include all domains in a wildcard format. The value is specially crafted:

```
<https kdcproxy.fortitest.net:kdcproxy />
```

Deploy the policy, and reboot the client. Wait a while for caching to complete, and then log in. You should find users are now authenticating over the KDC proxy endpoint.

To verify from a logged in session, launch a command prompt and try the following command:

```
klist get krbtgt
```

### Configuring registry keys on clients

If you are trying to deploy these settings on a client machine that cannot retrieve group policy updates, manually configure the registry keys for the client:

```
[HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System\Kerberos]
"KdcProxyServer_Enabled"=dword:00000001
[HKEY_LOCAL_
MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System\Kerberos\KdcProxy\ProxyServers]
```

`"*"="<https kdcproxy.fortitest.net />"` or `".fortitest.net"="<https kdcproxy.fortitest.net />"`

```
[HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System\Kerberos\Parameters]
"NoRevocationCheck"=dword:00000000
```

### Setting up the ZTNA application gateway for mapped drives

The following steps are required to set up ZTNA application gateway for mapped drives on the FortiGate:

**1.** Configure FortiClient to have the ZTNA destination rule. **2.** Configure a ZTNA server and proxy policy on FortiGate.

### Configuring a ZTNA destination rule on FortiClient

The ZTNA destination rule can be configured by using FortiClient EMS or by manually configuring FortiClient. The destination host matches the server’s FQDN on port 445, and the proxy gateway should be the FortiGate WAN port on the chosen external port.

Another rule is required for the KDC proxy communication with the destination host defined as the FQDN of the KDC proxy server and port 443.

The map network drive configuration should be the last step after configuring the FortiGate. The following example shows the mapped drive:

<!-- page 2065 -->

The following example shows a ZTNA destination configured in FortiClient with the *Proxy Gateway*:

<!-- page 2066 -->

The following example shows the registry settings:

<!-- page 2067 -->

### Configuring FortiGate

A ZTNA server and a proxy policy are required to verify and forward the incoming requests on port 10445 to the file server on port 445 as well as to the KDC proxy server on port 443.

**To configure the ZTNA server:**

**1.** Go to *Policy & Objects > ZTNA > Traffic Forwarding > Traffic Forwarding Server*. **2.** Click *Create new*. **3.** Set the *Name* to *Mapped Drive Using KDC*. **4.** Set the *Host* to *172.31.200.180*. **5.** In the ZTNA port table, click *Create New* and configure the following:

| **Option** | **Value** |
|---|---|
| *Interface* | port3 |
| *IP address* | 172.31.200.180 |
| *Port* | 10445 |
| *Default certificate* | Select the certificate which endpoints will be presented when accessing the ZTNA port. |
| *Name* | KDC:10445 |

**6.** Click *OK*. **7.** Go to *Policy & Objects > ZTNA > Traffic Forwarding > Destination*. **8.** Click *Create new* to define a new destination for the file server access:

| **Option** | **Value** |
|---|---|
| *Name* | File-Server |
| *Type* | On-premise |
| *Address* | Use the dropdown and then the + button to define a new address object: • Name: fileserver • Type: FQDN • FQDN: fileserver.fortitest.net |
| *Port* | 445 |
| *Protocol* | TCP |

**9.** Click *OK*. **10.** Click *Create new* to define another new destination for the KDC proxy server:

| **Option** | **Value** |
|---|---|
| *Name* | KDC_Proxy_Server |
| *Type* | On-premise |
| **Option** | **Value** |
| *Address* | Use the dropdown and then the + button to define a new address object: • Name: kdcproxy • Type: FQDN • FQDN: kdcproxy.fortitest.net |
| *Port* | 443 |
| *Protocol* | TCP |

<!-- page 2068 -->

**11.** Click *OK*.

**To configure the proxy policy:**

**1.** Go to *Policy & Objects > Firewall Policy*. **2.** Click *Create new*. **3.** Configure the following:

| **Name** | Mapped Drive Using KDC |
|---|---|
| **Type** | ZTNA |
| **Incoming Interface** | FGT-WAN (port1) |
| **Source** | all |
| **Destination** | FileServer KDC_Proxy_Server |
| **ZTNA Port** | KDC:10445 |
| **ZTNA Destination** | File-Server KDC_Proxy_Server |
| **Schedule** | always |
| **Action** | Accept |
| **Log Allowed Traffic** | Enabled All Sessions |
| **Enable this policy** | Enabled |

<!-- page 2069 -->

**4.** Click *OK*.

## Custom replacement message for ZTNA virtual hosts

Each ZTNA virtual host can be configured to display messages from a custom replacement message group.

First create a replacement message group, and customize one ore more messages in the group. Then configure one or more ZTNA virtual hosts to use the replacement message group.

```
config firewall access-proxy-virtual-host
    edit <host name>
        set replacemsg-group <replacemsg group>
    next
end
```

When a client fails a ZTNA check with the virtual host, the replacement message is displayed.

<!-- page 2070 -->

### Example

In this example, a ZTNA virtual host named *server1.ztna.local* is mapped to a replacement message group named *test-vhost*, and the group includes a customized *ZTNA Empty Certificate Error Page* message. The message is customized with a Company Y logo.

When clients fail a ZTNA check with the ZTNA virtual host (server1.ztna.local) because of an empty certificate, the custom replacement message is displayed.

Go to *System > Feature Visibility*. Search for and enable *Replacement Message Groups*. See Feature visibility on page 4435 for more information.

**To customize replacement messages for ZTNA virtual hosts:**

**1.** Upload a logo to the FortiGate to use in replacement messages: **a.** Go to *System > Replacement Messages* and click *Manage Images*. **b.** Click *Create New*. **c.** Name and upload an image file. **d.** Click *OK*. The logo is uploaded to the FortiGate. **2.** Create a replacement message group named, for example, *test-vhost*: **a.** Go to *System > Replacement Message Groups* and click *Create New*. **b.** Specify a name for the group, such as *test-vhost*. **c.** Set *Group Type* to *Security*. **d.** Click *OK*. **3.** Customize one or more messages in the *test-vhost* group: In this example, the *ZTNA Empty Certificate Error Page* message is edited to add a custom logo. **a.** Double-click the *test-vhost* replacement message group to open it for editing. **b.** Select the *ZTNA Empty Certificate Error Page* message and click *Edit*. **c.** In the right pane, edit the URL for the `.logo` section by typing the logo name to select the uploaded logo, for example, *logo-company-y*.

```
...
}
.logo {
  background: url(%%IMAGE:logo-company-y%%) no-repeat left center;
  height: 267px;
  object-fit: contain;
}
...
```

<!-- page 2071 -->
**d.** Click *Save*. A green checkmark is displayed in the *Modified* column to indicate a customized message. **4.** Configure a ZTNA server with a ZTNA virtual host named *server1.ztna.local*. See Configure a ZTNA server on page 1855. In the *Service/server* mapping, be sure to set *Virtual Host* to *Specify*, and enter the name or IP address of the host that the request must match. For example, if server1.ztna.local is entered as the host, then only requests to server1.ztna.local will match. **5.** Map the ZTNA virtual host to the replacement message group in the CLI. In this example, the ZTNA virtual host named `server1.ztna.local` is configured to use the `test-vhost` replacement message group.

```
config firewall access-proxy-virtual-host
    edit "server1.ztna.local"
        set replacemsg-group "test-vhost"
    next
end
```

**6.** Create a ZTNA policy to allow traffic to the ZTNA server. See Configure a ZTNA policy on page 1860. **7.** When a client fails to access the ZTNA virtual host named *server1.ztna.local* because of an empty certificate error, the following custom replacement message with the Company Y logo is displayed.

<!-- page 2072 -->

## ZTNA single sign-on with Entra ID

In this enhancement, Windows users signed in to their workstations using Microsoft Entra ID domain are automatically allowed access to ZTNA-protected TCP resources by using the same IdP login information. FortiGate queries Entra ID using the client’s login token to look up and validate the user. This allows single sign-on (SSO) and eliminates the extra step for each user to authenticate when they access a TCP application.

Prerequisites include:

- FortiClient 7.4.3 and later

- FortiOS 7.6.1 and later

- Domain configured on Microsoft Entra ID

- Enterprise application configured on Microsoft Entra ID

- Various permissions enabled in Microsoft Entra ID

- Windows clients that are able to join to the Entra ID domain

<!-- page 2073 -->

### Topology and communications

### Entra ID configurations

Create an Azure enterprise application to obtain Entra ID values.

**To create an Azure enterprise application:**

**1.** Click *Create your own application*, and select the *Register an application to integrate with Microsoft Entra* *ID (App you're developing)* option.

<!-- page 2074 -->

**2.** Open the *App registrations* page, and locate your app. On the *Overview* page, you can obtain the *Application (client) ID* and the *Directory (tenant) ID*.

In the this example, the values from the *ZTNA_entra_ID* app can be applied to the FortiClient EMS ZTNA Destinations profile in later steps:

| **Entra ID portal field** | **Corresponding FortiClient** **XML profile element** | **Value** |
|---|---|---|
| Application (client) ID | <client_id> | 45d0ae67-e3f3-xxxx-xxxx-xxxxxxxxxxxx |
| Directory (tenant) ID | <tenant_name> | 7c6bb73f-2328-xxxx-xxxx-xxxxxxxxxxxx |

Users and groups can be assigned to the enterprise application. In this example, the user ztnauser@fosdevqa.onmicrosoft.com belongs to a group assigned to the ZTNA_entra_ID app.

<!-- page 2075 -->

The user belongs to the Entra ID domain that is used by the user workstation to join the domain.

### FortiClient EMS configurations

In FortiClient EMS 7.4.3 and later, the client ID and tenant ID can be specified in the `azure_app` attribute in XML.

**To configure FortiClient EMS:**

**1.** Go to *Endpoint Profiles > ZTNA Destinations*. **2.** Create a new profile or edit an existing one. **3.** Click *XML*, and then click *Edit*. **4.** Configure the profile as follows: Configure `<client_id>` and `<tenant_name>` with the Application (client) ID and Directory (tenant) ID values for the enterprise application in the Entra ID portal. Bold lines in the XML sample highlight key fields to support this feature:

```
<forticlient_configuration>
    <ztna>
             …
        <azure_auto_login>
            <enabled>1</enabled>
            <azure_app>
                <client_id>45d0ae67-e3f3-xxxx-xxxx-xxxxxxxxxxxx</client_id>
                <tenant_name>7c6bb73f-2328-xxxx-xxxx-xxxxxxxxxxxx</tenant_name>
            </azure_app>
        </azure_auto_login>
        …
    </ztna>
<forticlient_configuration>
```

<!-- page 2076 -->
Not shown here, but TCP forwarding destinations are defined in the ZTNA destination profile.

### Windows endpoint configuration

The endpoint client should already be joined to the Entra ID domain.

Once logged in and FortiClient is registered to EMS, click the user avatar to display information about the user, including the login domain name.

<!-- page 2077 -->

### FortiGate configuration

FortiGate ZTNA server configurations remain the same. EMS connectivity and ZTNA server configurations are not explained in this topic. The major difference in FortiGate configurations is in the authentication scheme, rule, and user group. Therefore, the configuration process starts with authentication scheme and rule.

**To configure the authentication scheme and rule:**

**1.** Go to *Policy & Objects > Authentication*, and click the *Authentication Schemes* tab. **2.** Click *Create new*. **3.** Enter the name. **4.** For method, click *+* and select the method *Microsoft Entra Single Sign-On*. **5.** Create a new *User External Identity Provider*: **a.** Click the drop-down and click *Create*. **b.** Enter a name. **c.** Leave the default values of *Microsoft Graph* and *v1.0*, which are enabled by default.

<!-- page 2078 -->

**d.** Click *OK*. **6.** Select the newly created External Identity Provider. **7.** Click *OK* to save. **8.** Click the *Authentication Rule* tab. Click *Create new*. **a.** Configure the following:

| **Field** | **Value** |
|---|---|
| Name | Name of the rule |
| Source Address | *all* to apply this rule to all source traffic |
| Incoming Interface | *any* to apply this on any interface |
| Protocol | HTTP |
| Authentication Scheme | Disabled |
| IP-based Authentication | Enabled |
| SSO Authentication Scheme | Enabled. Set to the name of the new authentication scheme |
| Enable this rule | Enabled |

**b.** Click *OK* to save.

Next, you must configure the user group that is authorized to access the protected TCP application. The user group is queried against Entra ID using Microsoft Graph v1.0.

**To configure the user group:**

**1.** Go to *User & Authentication > User Groups*, and click *Create new*. **2.** Enter a name. **3.** Keep type as default (Firewall).

<!-- page 2079 -->

**4.** Under *Remote Groups*, click *Add*. **a.** For *Remote Server*, select the User External Identity Provider that was previously created. **b.** Optionally for *Groups*, specify the group name/ID corresponding to the user group object ID on Entra ID to filter by group. **c.** Click *OK*. **5.** Click *OK* to save.

Finally, you must apply the user group to a ZTNA policy. In this example, a full ZTNA policy is configured.

**To configure a full ZTNA policy:**

**1.** Go to *Policy & Objects > Proxy Policy*, and click *Create new*. **2.** Configure the following:

| **Field** | **Value** |
|---|---|
| Name | Name of the policy |
| Type | ZTNA |
| Incoming Interface | Interface used by FortiGate to listen for the ZTNA connections. |
| Source | Address: Specify the source, or select *all* to allow all traffic sources. User: select the user group that was created in the previous step. |
| Security Posture Tag | Choose any tags that may be applicable. |
| Destination | Specify a destination server, or select *all* for all servers. |
| ZTNA Server | Specify the ZTNA server to allow access to. |
| Schedule | always |
| Action | ACCEPT |

**3.** Configure other optional settings as needed. **4.** Click *OK* to save.

**Sample CLI configurations**

```
config user external-identity-provider
    edit "entra_id"
        set type ms-graph
        set version v1.0
    next
end
config authentication scheme
    edit "entra_id"
        set method entra-sso
        set external-idp "entra_id"
    next
end
config authentication rule
    edit "entra_id"
        set srcaddr "all"
        set dstaddr "all"
        set ip-based disable
        set sso-auth-method "entra_id"
        set web-auth-cookie enable
    next
end
config user group
    edit "aad_group"
        set member "entra_id"
        config match
            edit 1
                set server-name "entra_id"
                set group-name "22e10685-49d3-4af8-b75b-57f22cb8aa32"
            next
        end
    next
end
config firewall proxy-policy
    edit 3
        set name "fzt"
        set proxy access-proxy
        set access-proxy "ztna_4"
        set srcintf "port2"
        set srcaddr "all"
        set dstaddr "all"
        set ztna-ems-tag "EMS7_ZTNA_ZT_OS_LINUX" "EMS7_ZTNA_ZT_OS_MAC" "EMS7_ZTNA_ZT_OS_WIN"
        set action accept
        set schedule "always"
        set logtraffic all
        set srcaddr6 "all"
        set dstaddr6 "all"
        set groups "aad_group"
        set ssl-ssh-profile "custom-deep-inspection"
    next
end
```

<!-- page 2080 -->
### Testing and verification

In this example, a user logged in to Windows as ztnauser@fosdevqa.onmicrosoft.com in the AzureAD domain attempts to access a host 172.16.200.209:22 through SSH.

As the screenshot shows, the user can connect to the server through SSH without logging in again.

<!-- page 2081 -->

From the FortiGate, go to *Log & Report > ZTNA Traffic* to view corresponding traffic logs. Alternatively, use the CLI to run:

```
# execute log filter field subtype ztna
# execute log display
1: date=2024-11-18 time=14:46:53 eventtime=1731970013042933838 tz="-0800" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="vdom1" srcip=10.1.100.214 srcport=51765
srcintf="port2" srcintfrole="lan" dstcountry="Reserved" srccountry="Reserved" dstip=172.18.62.66
dstport=4443 dstintf="port1" dstintfrole="lan" sessionid=100630 service="tcp/4443"
proxyapptype="ztna-proxy" proto=6 action="accept" policyid=3 policytype="proxy-policy"
poluuid="5a72570a-932a-51ef-4e9e-a2d01c654769" policyname="fzt" trandisp="dnat"
tranip=172.16.200.209 tranport=22 appcat="unscanned" duration=121
user="ztnauser@fosdevqa.onmicrosoft.com" group="aad_group" gatewayid=2 vip="ztna_4"
accessproxy="ztna_4" clientdeviceid="0D48C06390CA42D78158BE90C480A3F0"
clientdevicemanageable="manageable" clientdeviceems="FCTEMS8821001322" clientdevicetags="ZT_PO_AV_
ENABLED/ZT_OS_WIN/ZT_FILE_TESTFILE/ZT_EMS_MGMT/all_registered_clients" clientcert="yes"
emsconnection="online" wanin=1729 rcvdbyte=1729 wanout=1412 lanin=6820 sentbyte=6820 lanout=4279
fctuid="0D48C06390CA42D78158BE90C480A3F0" unauthuser="ZTNAuser" unauthusersource="forticlient"
srcdomain="fosdevqa.onmicrosoft.com" srcremote=204.101.161.19
```

## ZTNA host usage

Every ZTNA Web Server and ZTNA Traffic Forwarding Server is bound to a `firewall access-proxy-virtual-host` object (often referred to as a *vhost*) through its `host` setting. In most deployments each server references its own, unique virtual host. Two less common but supported patterns exist beyond this default: leaving the `host` field unset on one server to create a catch-all destination behind a ZTNA port, and pointing two or more ZTNA server objects at the same virtual host object so that they share one FQDN. This document describes how to configure both patterns correctly, and how to recognize the misconfiguration that results when a shared FQDN is entered as two separate host values instead of one shared object.

<!-- page 2082 -->

The access proxy VIP terminates the client TLS session and WAD matches the incoming SNI/Host header against the `host` value of each `access-proxy-virtual-host` object associated with that VIP/port. If a server's `host` is left unset, that server becomes the default match for any request that resolves to the ZTNA port but does not match a more explicit host on another server; only one server per ZTNA port may have an empty host. If two server objects reference the same virtual host object, WAD resolves both through that single object, so both servers are reachable at that one FQDN. If two virtual host objects happen to hold the same `host` string but are not the same object, WAD registers both but only honors the first-matched virtual host for incoming requests — the second server becomes unreachable.

In FortiOS 8.0.1 and later, the Host field can be set in the GUI to a free-text string with a suggestion tooltip listing existing `access-proxy-virtual-host` objects, so an admin can now select and reuse an existing host from the GUI. Deleting a ZTNA Web Server also now removes its own associated host object.

### CLI syntax

```
config firewall access-proxy-virtual-host
    edit <name>
        set host <fqdn | ip-address>
        set host-type {substring | fqdn* | wildcard}
        set ssl-certificate <certificate>
        set empty-cert-action {accept | block* | accept-unmanageable}
        set client-cert {enable* | disable}
    next
end
```

| **Parameter** | **Description** | **Values/Default** |
|---|---|---|
| `host` | The FQDN or IP address clients use to reach this server. Omit this setting entirely to configure a catch- all entry. | String; default empty |
| `host-type` | How `host` is matched against the incoming request. `fqdn` only matches on subdomain boundaries (`test.com` matches `vhost1.test.com` but not `test.com.vhost`); `substring` matches both. | `substring`, `fqdn`*, `wildcard` |
| `ssl-certificate` | Certificate presented to the client for this virtual host. | Certificate name |
| `empty-cert-action` | Action when the client presents no certificate, overriding the VIP-level setting. | `accept`, `block`*, `accept-` `unmanageable` |
| `client-cert` | Whether to request a client certificate for this virtual host, overriding the VIP-level setting. | `enable`*, `disable` |

```
config ztna web-proxy
    edit <name>
        set vip <access-proxy VIP>
        set host <access-proxy-virtual-host name, or leave unset for catch-all>
        config api-gateway
            ...
        end
    next
end
config ztna traffic-forward-proxy
    edit <name>
        set vip <access-proxy VIP>
        set host <access-proxy-virtual-host name>
    next
end
```

<!-- page 2083 -->
| **Parameter** | **Description** | **Values/Default** |
|---|---|---|
| `vip` | The access-proxy VIP this server is reachable through. | VIP name |
| `host` | The `access-proxy-virtual-host` object this server matches on. Two or more server objects may reference the same host object to share an FQDN. Leave unset (do not `set host`) for a catch-all entry — only one server per `vip`/port may do this. | Virtual host name; default empty |

### GUI configuration

**1.** Go to *Policy & Objects > ZTNA > Servers & Portals*. **2.** Under *Web Server* or *Traffic Forwarding Server*, click *Create New*. **3.** In the *Host* field, begin typing the FQDN. If a virtual host object with that host value already exists, it appears in a *SUGGESTIONS* tooltip — select it to reuse the existing object instead of creating a duplicate.

**4.** Click *OK* to save.

The catch-all pattern (empty host) is not available in the GUI. Host remains a required field on the create/edit dialog; it can only be left unset using the CLI.

<!-- page 2084 -->

### Scope & limitations

Only one ZTNA server entry per ZTNA port/VIP may have an empty host, and it can only be configured from the CLI.

### Example 1: Catch-all ZTNA Web Server with no host configured

A single ZTNA port serves one explicit web application at `app1.ztnademo.com`, plus a second, general-purpose web server that should catch any other request that resolves to the same port — for example, before a more specific virtual host is provisioned, or as a default landing destination.

### Topology

### Pre-requisites

- FortiOS CLI access (this pattern cannot be configured from the GUI).

- An existing access-proxy VIP/ZTNA port, or one created as part of this example.

### Configuration

```
config firewall vip
    edit "ztna_port1"
        set type access-proxy
        set server-type https
        set extip 172.18.62.66
        set extintf "any"
        set extport 8443
        set ssl-certificate "ztna-wildcard"
    next
end
config firewall access-proxy-virtual-host
    edit "app1_vhost"
        set ssl-certificate "ztna-wildcard"
        set host "app1.ztnademo.com"
    next
end
config ztna web-proxy
    edit "App1-Server"
        set vip "ztna_port1"
        set host "app1_vhost"
        config api-gateway
            edit 1
                config realservers
                    edit 1
                        set ip 10.88.0.10
                    next
                end
            next
        end
    next
    edit "Catchall-Server"
        set vip "ztna_port1"
        config api-gateway
            edit 1
                config realservers
                    edit 1
                        set ip 10.88.0.20
                    next
                end
            next
        end
    next
end
```

<!-- page 2085 -->
### Results / Output

On a client, ensure that app1.ztnademo.com resolves to 172.18.62.66. Then, use a web browser to navigate to https://app1.ztnademo.com:8443. This matches the configured vhost, which is applied in the "App1-Server" web-proxy. User traffic is directed to 10.88.0.10.

On the same client, use a web browser to navigate to https://172.18.62.66:8443. Alternatively, you can browse to https://app2.ztnademo.com:8443, provided app2.ztnademo.com resolves to 172.18.62.66. User traffic does not match the App1-Server web-proxy, and is caught by the "Catchall-Server" webproxy, and user traffic is forwarded to 10.88.0.20.

### Example 2: Shared host field between a ZTNA Web Server and a ZTNA Traffic Forwarding Server

An organization wants both a web application and a raw TCP forwarding destination reachable through the same FQDN, `app1.ztnademo.com`, on the same access proxy VIP. The correct approach references one shared `access-proxy-virtual-host` object from both server objects.

### Pre-requisites

- An existing access-proxy VIP.

<!-- page 2086 -->

### GUI configuration steps

**1.** Create the ZTNA Web Server first, entering `app1.ztnademo.com` in the Host field. This creates a new virtual host object. **2.** Create the ZTNA Traffic Forwarding Server. In the Host field, begin typing `app1.ztnademo.com` and select the existing entry from the *SUGGESTIONS* tooltip rather than accepting it as new text.

### CLI configuration

```
config firewall access-proxy-virtual-host
    edit "app1_vhost"
        set ssl-certificate "ztna-wildcard"
        set host "app1.ztnademo.com"
    next
end
config ztna web-proxy
    edit "App1-Server"
        set vip "ztna_port1"
        set host "app1_vhost"
        config api-gateway
            edit 1
                config realservers
                    edit 1
                        set ip 10.88.0.5
                    next
                end
            next
        end
    next
end
config ztna traffic-forward-proxy
    edit "TFS-Server"
        set vip "ztna_port1"
        set host "app1_vhost"
    next
end
```

### Results / Output

With the correct, single shared virtual host object, both server types are reachable at `app1.ztnademo.com` and each service resolves to its own real server.

### Troubleshooting and debugging

- To confirm whether a duplicate-host misconfiguration exists, list all virtual host objects and check for repeated `host` values referencing different objects:

<!-- page 2087 -->

```
show firewall access-proxy-virtual-host
```

Finding two or more object names with an identical `host` value is the signal that the shared-host pattern was configured incorrectly (two objects instead of one shared object).

- To confirm which virtual host is actually receiving traffic for a given host string, use:

```
diag deb en
diag test app wad 2200
diag test app wad 194
```

and inspect the `sni-hits` / `uri-hits` counters per virtual host.

- Remediation for the duplicate-object case: point the second ZTNA server's `host` setting at the first (already-registered) virtual host object, then remove the now-unused duplicate object:

```
config ztna traffic-forward-proxy
    edit "<tfap-name>"
        set host "<web-proxy-vhost-name>"
    next
end
```
