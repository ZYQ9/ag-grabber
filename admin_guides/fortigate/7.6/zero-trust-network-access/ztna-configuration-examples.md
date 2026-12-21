---
product: "FortiOS"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/14c24d37-e9b8-11f1-831c-8acd96f18539/FortiOS-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/7.6.9/administration-guide"
chapter: "Zero Trust Network Access"
title: "ZTNA configuration examples"
pages: [1661, 1775]
---

# ZTNA configuration examples

<!-- page 1661 -->

This section includes the following ZTNA configuration examples:

- ZTNA HTTPS access proxy example on page 1662

- ZTNA HTTPS access proxy with basic authentication example on page 1673

- ZTNA TCP forwarding access proxy example on page 1681

- ZTNA TCP forwarding access proxy with FQDN example on page 1688

- ZTNA SSH access proxy example on page 1691

- ZTNA application gateway with SAML authentication example on page 1698

<!-- page 1662 -->

- ZTNA application gateway with SAML and MFA using FortiAuthenticator example on page 1704

- Secure LDAP connection from FortiAuthenticator with zero trust tunnel example on page 1721

- ZTNA IP MAC based access control example on page 1721

- ZTNA IPv6 examples on page 1729

- ZTNA Zero Trust application gateway example on page 1736

- ZTNA SaaS application access control with Inline CASB on page 1736

- ZTNA application gateway with KDC to access shared drives on page 1743

- Custom replacement message for ZTNA virtual hosts on page 1749

- ZTNA single sign-on with Entra ID on page 1752

- ZTNA UDP traffic forwarding on page 1761

## ZTNA HTTPS access proxy example

In this example, an HTTPS access proxy is configured to demonstrate its function as a reverse proxy on behalf of the web server it is protecting. It verifies user identity, device identity, and trust context, before granting access to the protected source.

This example shows access control that allows or denies traffic based on security posture tags. Traffic is allowed when the FortiClient endpoint is tagged as *Low Importance* using Classification tags, and denied when the endpoint is tagged with *Malicious-File-Detected*.

This example assumes that the FortiGate EMS fabric connector is already successfully connected.

To configure ZTNA in the GUI, go to *System > Feature Visibility* and enable *Zero Trust* *Network Access*.

**To configure a Zero Trust tagging rule on the FortiClient EMS:**

**1.** Log in to the FortiClient EMS. **2.** Go to *Zero Trust Tags > Zero Trust Tagging Rules*, and click *Add*. **3.** In the *Name* field, enter *Malicious-File-Detected*. **4.** In the *Tag Endpoint As* dropdown list, select *Malicious-File-Detected*. EMS uses this tag to dynamically group together endpoints that satisfy the rule, as well as any other rules that are configured to use this tag. **5.** Click *Add Rule* then configure the rule:

<!-- page 1663 -->

**a.** For *OS*, select *Windows*. **b.** From the *Rule Type* dropdown list, select *File* and click the + button. **c.** Enter a file name, such as *C:\virus.txt*. **d.** Click *Save*.

**6.** Click *Save*.

**To configure FortiClient EMS to share classification tags:**

**1.** Go to *Administration > Fabric Devices*. **2.** Select the FortiGate device. **3.** Click *Edit*. **4.** Under *Tag Types Being Shared*, add *Classification Tags*.

**5.** Click *Save*.

**To configure a ZTNA server for HTTPS access proxy in the GUI:**

**1.** Go to *Policy & Objects > ZTNA* and select the *ZTNA Server* tab. **2.** Click *Create New*. **3.** Set *Name* to *ZTNA-webserver*. **4.** Set *Interface* to *port3*. The *IP address* and *Port* fields are automatically set to the IP of the selected interface and the default port of 443.

<!-- page 1664 -->

**a.** Set *External IP* to *10.0.3.10*. **b.** Set *External port* to *9443*.

Verify that the IP address and port do not conflict with management access to the interface. Otherwise, change the IP address to another address on that subnet.

**5.** Select the *Default certificate*. Clients will be presented with this certificate when they connect to the access proxy VIP. **6.** Add server mapping: **a.** In the *Service/server mapping* table, click *Create New*. **b.** Set *Service* to *HTTPS*. **c.** Set *Virtual Host* to *Any Host*. **d.** Configure the path as needed. For example, to map to *webserver.ztnademo.com/fortigate*, enter */fortigate*. **e.** In the *Server* section, set *Address type* to *IP*. **f.** Set *IP address* to *10.88.0.3*. **g.** Set *Port* to *9443*.

**h.** Click *OK*. The server mapping is displayed.

<!-- page 1665 -->

**7.** Click *OK*.

**To configure simple ZTNA policies to allow and deny traffic based on security posture tags in the GUI:**

**1.** Go to *Policy & Objects > Firewall Policy*. **2.** Create a rule to deny traffic: **a.** Click *Create New*. **b.** Set *Name* to *ZTNA-Deny-malicious*. **c.** Set *Action* to *DENY*. **d.** Set *Type* to *ZTNA*. **e.** Set *Incoming Interface* to *port3*. **f.** Set *Source* to *all*. **g.** Add the security posture tag *Malicious-File-Detected*. This tag is dynamically retrieved from EMS when you first created the Zero Trust Tagging Rule. **h.** Select the ZTNA server *ZTNA-webserver*. **i.** Enable *Log Violation Traffic*.

<!-- page 1666 -->

**j.** Click *OK*. **3.** Create a rule to allow traffic: **a.** Click *Create New*. **b.** Set *Name* to *ZTNA-Allow-Simple*. **c.** Set *Type* to *ZTNA*. **d.** Set *Incoming Interface* to *port3*. **e.** Set *Source* to *all*. This can also be set to specific IP addresses to only allow those addresses to connect to this HTTPS access proxy. **f.** Add the *Class* tag *Low*. **g.** Select the ZTNA server *ZTNA-webserver*. **h.** Configure the remaining options as needed. **i.** Click *OK*. **4.** On the firewall policy list, make sure that the deny rule (*ZTNA-Deny-malicious*) is above the allow rule (*ZTNA-Allow-Simple*).

**To configure HTTPS access in the CLI:**

**1.** Configure the access proxy VIP:

```
config firewall vip
    edit "ZTNA-webserver"
        set type access-proxy
        set extip 10.0.3.10
        set extintf "port3"
        set server-type https
        set extport 9443
        set ssl-certificate "ztna-wildcard"
    next
end
```

<!-- page 1667 -->
**2.** Configure the server and path mapping:

```
config firewall access-proxy
    edit "ZTNA-webserver"
        set vip "ZTNA-webserver"
        set log-blocked-traffic enable
        config api-gateway
            edit 1
                config realservers
                    edit 1
                        set ip 10.88.0.3
                        set port 9443
                    next
                end
            next
        end
    next
end
```

**3.** Configure ZTNA policies:

```
config firewall policy
     edit 9
        set name "ZTNA-Deny-Malicious"
        set srcintf "port3"
        set dstintf "any"
        set srcaddr "all"
        set dstaddr "ZTNA-webserver"
        set ztna-ems-tag "EMS1_ZTNA_Malicious-File-Detected"
        set schedule "always"
        set logtraffic all
    next
    edit 10
        set name "ZTNA-Allow-Simple"
        set srcintf "port3"
        set dstintf "any"
        set action accept
        set srcaddr "all"
        set dstaddr "ZTNA-webserver"
        set ztna-ems-tag "EMS1_CLASS_Low"
        set schedule "always"
        set logtraffic all
        set nat enable
    next
end
```

For configuration examples using full ZTNA policy, see Configure a ZTNA policy on page 1595.

<!-- page 1668 -->

### Testing the remote access to the HTTPS access proxy

After FortiClient EMS and FortiGate are configured, the HTTPS access proxy remote connection can be tested.

**Access allowed:**

**1.** On the remote Windows PC, open FortiClient. **2.** On the *Zero Trust Telemetry* tab, make sure that you are connected to the EMS server.

It is not necessary to configure a *ZTNA Destination* on FortiClient for the HTTPS access proxy use case. In fact, configuring a *ZTNA Destination* rule for the website may interfere with its operation.

**3.** Open a browser and enter the address of the server and the access port. When entering the FQDN, make sure that the DNS can resolve the address to the IP address of the FortiGate. In this example, webserver.ztnademo.com resolves to 10.0.3.10. **4.** The browser prompts for the client certificate to use. Select the EMS signed certificate, then click *OK*.

The certificate is in the *User Configuration* store, under *Personal > Certificates*. The details show the SN of the certificate, which matches the record on the FortiClient EMS and the FortiGate.

<!-- page 1669 -->

**5.** The client is verified by the FortiGate to authenticate your identity. **6.** The FortiGate matches your security posture by verifying your security posture tag and matching the corresponding ZTNA rule, and you are allowed access to the web server.

**Access denied:**

**1.** On the remote Windows PC, trigger the Zero Trust Tagging Rule by creating the file in C:\virus.txt. **2.** Open a browser and enter the address http://webserver.ztnademo.com:9443. **3.** The client is verified by the FortiGate to authenticate your identity. **4.** FortiGate checks your security posture. Because EMS has tagged the PC with the *Malicious-File-Detected* tag, it matches the *ZTNA-Deny-malicious* rule. **5.** You are denied access to the web server.

<!-- page 1670 -->

### Logs and debugs

**Access allowed:**

```
# diagnose endpoint ec-shm list
Record 0:
                IP Address = 10.0.3.2
                MAC Address = 02:09:0f:00:03:03
                MAC list =
                VDOM =
                        (-1)
                EMS serial number: FCTEMS8822001975
                EMS tenant id: 00000000000000000000000000000000
                Client cert SN: 2B8D4FF0E71FE7E064288FE1B4F87E25232092D0
                Public IP address: 34.23.223.220
                Quarantined: no
                Online status: online
                Registration status: registered
                On-net status: on-net
                Gateway Interface:
                FortiClient version: 7.2.0
                AVDB version: 1.0
                FortiClient app signature version: 23.544
                FortiClient vulnerability scan engine version: 2.34
                FortiClient UID: 9A016B5A6E914B42AD4168C066EB04CA
                Host Name: WIN10-01
                OS Type: WIN64
                …
                Number of Routes: (0)
online records: 1; offline records: 0; quarantined records: 0; out-of-sync records: 0
# diagnose test application fcnacd 7
Entry #1:
 - UID: 9A016B5A6E914B42AD4168C066EB04CA
 - EMS Fabric ID: FCTEMS8822001975:00000000000000000000000000000000
 - Sys upd time: 2023-05-03 07:32:24.0367058
 - Tag upd time: 2023-05-03 07:32:24.0367058
lls_idx_mask = 0x00000001
#ID:0
UID:
         9A016B5A6E914B42AD4168C066EB04CA
State:
         sysinfo:1, tag:1, tagsz:1, out-of-sync:0
Owner:
Cert SN: 2B8D4FF0E71FE7E064288FE1B4F87E25232092D0
online:
         Yes
Route IP:0.0.0.0
vfid:
         0
has more:No
Tags:
idx:0, ttdl:1
                name:Domain-Users
idx:1, ttdl:1
                name:Remote-Allowed
idx:2, ttdl:1
                name:Group-Membership-Domain-Users
idx:3, ttdl:2
                name:Low
idx:4, ttdl:2
                name:Remote
idx:5, ttdl:1
                name:all_registered_clients
# diagnose wad dev query-by uid 9A016B5A6E914B42AD4168C066EB04CA FCTEMS8822001975
00000000000000000000000000000000
                                  Attr of type=0, length=83, value
(ascii)=9A016B5A6E914B42AD4168C066EB04CA
Attr of type=4, length=0, value(ascii)=
Attr of type=6, length=1, value(ascii)=true
Attr of type=5, length=40, value(ascii)=2B8D4FF0E71FE7E064288FE1B4F87E25232092D0
Attr of type=3, length=66, value(ascii)=ZTNA_Domain-Users_
FCTEMS882200197500000000000000000000000000000000
Attr of type=3, length=68, value(ascii)=ZTNA_Remote-Allowed_
FCTEMS882200197500000000000000000000000000000000
Attr of type=3, length=83, value(ascii)=ZTNA_Group-Membership-Domain-Users_
FCTEMS882200197500000000000000000000000000000000
Attr of type=3, length=58, value(ascii)=CLASS_Low_FCTEMS882200197500000000000000000000000000000000
Attr of type=3, length=61, value(ascii)=CLASS_Remote_
FCTEMS882200197500000000000000000000000000000000
Attr of type=3, length=76, value(ascii)=ZTNA_all_registered_clients_
FCTEMS882200197500000000000000000000000000000000
Response termination due to no more data
# execute log filter category 0
# execute log filter field subtype ztna
# execute log display
1: date=2023-05-03 time=00:42:22 eventtime=1683099742638807678 tz="-0700" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=35553
srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.88.0.3
dstport=9443 dstintf="port2" dstintfrole="dmz" sessionid=7258 srcuuid="b458a65a-f759-51ea-d7df-
ef2e750026d1" service="tcp/9443" proxyapptype="http" proto=6 action="accept" policyid=10
policytype="policy" poluuid="92d54e0e-e949-51ed-5dba-7b4724d33d52" policyname="ZTNA-Allow-Simple"
duration=599 gatewayid=1 realserverid=1 vip="ZTNA-webserver" accessproxy="ZTNA-webserver"
clientdeviceid="9A016B5A6E914B42AD4168C066EB04CA" clientdevicemanageable="manageable"
clientdevicetags="EMS1_ZTNA_all_registered_clients/EMS1_CLASS_Remote" emsconnection="online"
wanin=301677 rcvdbyte=301677 wanout=3177 lanin=2716 sentbyte=2716 lanout=302368
fctuid="9A016B5A6E914B42AD4168C066EB04CA" appcat="unscanned"
```

<!-- page 1672 -->
**Access denied:**

```
# diagnose test application fcnacd 7
Entry #1:
 - UID: 9A016B5A6E914B42AD4168C066EB04CA
 - EMS Fabric ID: FCTEMS8822001975:00000000000000000000000000000000
 - Sys upd time: 2023-05-03 07:32:24.0367058
 - Tag upd time: 2023-05-03 07:45:20.0034279
lls_idx_mask = 0x00000001
#ID:0
UID:
         9A016B5A6E914B42AD4168C066EB04CA
State:
         sysinfo:1, tag:1, tagsz:1, out-of-sync:0
Owner:
Cert SN: 2B8D4FF0E71FE7E064288FE1B4F87E25232092D0
online:
         Yes
Route IP:0.0.0.0
vfid:
         0
has more:No
Tags:
idx:0, ttdl:1
                name:Domain-Users
idx:1, ttdl:1
                name:Remote-Allowed
idx:2, ttdl:1
                name:Group-Membership-Domain-Users
idx:3, ttdl:2
                name:Low
idx:4, ttdl:1
                name:Malicious-File-Detected
idx:5, ttdl:2
                name:Remote
idx:6, ttdl:1
                name:all_registered_clients
# diagnose wad dev query-by uid 9A016B5A6E914B42AD4168C066EB04CA FCTEMS8822001975
00000000000000000000000000000000
Attr of type=0, length=83, value(ascii)=9A016B5A6E914B42AD4168C066EB04CA
Attr of type=4, length=0, value(ascii)=
Attr of type=6, length=1, value(ascii)=true
Attr of type=5, length=40, value(ascii)=2B8D4FF0E71FE7E064288FE1B4F87E25232092D0
Attr of type=3, length=66, value(ascii)=ZTNA_Domain-Users_
FCTEMS882200197500000000000000000000000000000000
Attr of type=3, length=68, value(ascii)=ZTNA_Remote-Allowed_
FCTEMS882200197500000000000000000000000000000000
Attr of type=3, length=83, value(ascii)=ZTNA_Group-Membership-Domain-Users_
FCTEMS882200197500000000000000000000000000000000
Attr of type=3, length=58, value(ascii)=CLASS_Low_FCTEMS882200197500000000000000000000000000000000
Attr of type=3, length=77, value(ascii)=ZTNA_Malicious-File-Detected_
FCTEMS882200197500000000000000000000000000000000
Attr of type=3, length=61, value(ascii)=CLASS_Remote_
FCTEMS882200197500000000000000000000000000000000
Attr of type=3, length=76, value(ascii)=ZTNA_all_registered_clients_
FCTEMS882200197500000000000000000000000000000000
Response termination due to no more data
# execute log display
1: date=2023-05-03 time=00:46:26 eventtime=1683099986322746507 tz="-0700" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=35731
srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.0.3.10
dstport=9443 dstintf="root" dstintfrole="undefined" sessionid=7574 srcuuid="b458a65a-f759-51ea-
d7df-ef2e750026d1" dstuuid="96e98cb0-e937-51ed-3e8b-9ee64af51512" service="tcp/9443"
proxyapptype="http" proto=6 action="deny" policyid=9 policytype="proxy-policy" poluuid="3aa15b1a-
e949-51ed-6b93-77ca8d2c4d6e" policyname="ZTNA-Deny-Malicious" duration=0 vip="ZTNA-webserver"
accessproxy="ZTNA-webserver" clientdeviceid="9A016B5A6E914B42AD4168C066EB04CA"
clientdevicemanageable="manageable" clientdevicetags="EMS1_ZTNA_all_registered_clients/EMS1_CLASS_
Remote" emsconnection="online" msg="Traffic denied because of proxy-policy action is deny. Matched
tag: EMS1_ZTNA_Malicious-File-Detected" wanin=0 rcvdbyte=0 wanout=0 lanin=2375 sentbyte=2375
lanout=2506 fctuid="9A016B5A6E914B42AD4168C066EB04CA" appcat="unscanned" crscore=30
craction=131072 crlevel="high"
```

<!-- page 1673 -->
## ZTNA HTTPS access proxy with basic authentication example

This example expands on the previous example (ZTNA HTTPS access proxy example on page 1662), adding LDAP authentication to the ZTNA rule. Users are allowed based on passing the client certificate authentication check, user authentication, and security posture check.

Users that are in the AD security group *ALLOWED-VPN* are allowed access to the access proxy. Users that are not part of this security group are not allowed access.

This example assumes that the FortiGate EMS fabric connector is already successfully connected.

LDAP/Active Directory Users and Groups:

- Domain: fortiad.info

- Users (Groups):

- tsmith (Domain Users, Remote-Allowed)

- lhansen (Domain Users)

<!-- page 1674 -->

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
| **Secure Connection** | Enabled • Set *Protocol* to *LDAPS* • Enable *Certificate* and select the CA certificate to validate the server certificate. |
| **Server identity check** | Optionally, enable to verify the domain name or IP address against the server certificate. |

**3.** Click *Test Connectivity* to verify the connection to the server. **4.** Click *OK*.

<!-- page 1675 -->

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

<!-- page 1676 -->
### Authentication scheme and rules

After the LDAP server and user group have been configured, an authentication scheme and rule must be configured.

To configure authentication schemes and rules in the GUI, go to *System > Feature* *Visibility* and enable *Explicit Proxy*.

### Authentication scheme

The authentication scheme defines the method of authentication that is applied. In this example, basic HTTP authentication is used so that users are prompted for a username and password the first time that they connect to a website through the HTTPS access proxy.

**To configure an authentication scheme in the GUI:**

**1.** Go to *Policy & Objects > Authentication* and select the *Authentication Schemes* tab. **2.** Click *Create New*. **3.** Set the name to *ZTNA-Auth-scheme*. **4.** Set *Method* to *Basic*. **5.** Set *User database* to *Other* and select *LDAP-fortiad* as the LDAP server.

**6.** Click *OK*.

<!-- page 1677 -->

**To configure an authentication scheme in the CLI:**

```
config authentication scheme
    edit "ZTNA-Auth-scheme"
        set method basic
        set user-database "LDAP-fortiad"
    next
end
```

### Authentication rule

The authentication rule defines the proxy sources and destination that require authentication, and what authentication scheme is applied. In this example, active authentication through the basic HTTP prompt is used and applied to all sources.

**To configure an authentication rule in the GUI:**

**1.** Go to *Policy & Objects > Authentication* and click *Create New*. **2.** Set the name to *ZTNA-Auth-rule*. **3.** Set *Source Address* to *all*. **4.** Set *Protocol* to *HTTP*. **5.** Enable *Authentication Scheme* and select *ZTNA-Auth-scheme*. **6.** Click *OK*.

**To configure an authentication rule in the CLI:**

```
config authentication rule
    edit "ZTNA-Auth-rule"
        set srcaddr "all"
        set active-auth-method "ZTNA-Auth-scheme"
    next
end
```

### Applying the user group to a ZTNA policy

A user or user group must be applied to the ZTNA policy that you need to control user access to. The authenticated user from the authentication scheme and rule must match the user or user group in the ZTNA policy.

In this example, the user group is applied to the two simple ZTNA policies that were configured in ZTNA HTTPS access proxy example on page 1662.

**To apply a user group to the simple ZTNA policies in the GUI:**

**1.** Go to *Policy & Objects > Firewall Policy*. **2.** Edit the *ZTNA-Deny-malicious* rule. **3.** Click in the *Source* field, select the *User* tab, select the *LDAP-Remote-Allowed-Group* group, then click *Close*.

<!-- page 1678 -->

**4.** Click *OK*. **5.** Edit the *ZTNA-Allow-Simple* rule. **6.** Click in the *Source* field, select the *User* tab, select the *LDAP-Remote-ALlowed-Group* group, then click *Close*. **7.** Click *OK*.

**To apply a user group to the simple ZTNA policies in the CLI:**

```
config firewall policy
     edit 9
        set name "ZTNA-Deny-Malicious"
        set srcintf "port3"
        set dstintf "any"
        set srcaddr "all"
        set dstaddr "ZTNA-webserver"
        set ztna-ems-tag "EMS1_ZTNA_Malicious-File-Detected"
        set schedule "always"
        set logtraffic all
        set groups "LDAP-Remote-Allowed-Group"
    next
    edit 10
        set name "ZTNA-Allow-Simple"
        set srcintf "port3"
        set dstintf "any"
        set action accept
        set srcaddr "all"
        set dstaddr "ZTNA-webserver"
        set ztna-ems-tag "EMS1_CLASS_Low"
        set schedule "always"
        set logtraffic all
        set nat enable
        set groups "LDAP-Remote-Allowed-Group"
    next
end
```

For configuration examples using full ZTNA policy, see Configure a ZTNA policy on page 1595.

### Testing remote access to the HTTPS access proxy with user authentication

### Scenario 1: access allowed - user tsmith

**1.** On a remote Windows PC, open the FortiClient app, select the *Zero Trust Telemetry* tab, and confirm that you are connected to the EMS server.

It is not necessary to configure a *ZTNA Destination* on the FortiClient for the HTTPS access proxy use case. In fact, configuring a *ZTNA Destination* rule for the website may interfere with its operation.

<!-- page 1679 -->

**2.** In a browser, enter the address of the server and the access port. If entering an FQDN, make sure that DNS can resolve the address to the IP address of the FortiGate. In this example, *webserver.ztnademo.com* resolves to 10.0.3.10. **3.** When the browser asks for the client certificate to use, select the EMS signed certificate, then click *OK*. The client certificate is verified by the FortiGate to authenticate your identity. **4.** When prompted, enter the username *tsmith* and the password, and click *Sign in*. As *tsmith* is a member of the *Remote-Allowed-Group* group in Active Directory, it will match the *LDAP-* *Remote-Allowed-Group* user group. After the user authentication passes, the FortiGate performs a posture check on the ZTNA group. When that passes, you are allowed access to the website.

**Verifying the results**

```
#
   diagnose firewall auth list
10.0.3.2, tsmith
        type: fw, id: 0, duration: 12, idled: 12
        expire: 288, allow-idle: 300
        packets: in 0 out 0, bytes: in 0 out 0
        group_id: 3
        group_name: LDAP-Remote-Allowed-Group
# diagnose test app fcnacd 7
Entry #1:
 - UID: 9A016B5A6E914B42AD4168C066EB04CA
 - EMS Fabric ID: FCTEMS8822001975:00000000000000000000000000000000
 - Sys upd time: 2023-05-03 22:34:31.2279124
 - Tag upd time: 2023-05-03 23:43:09.6251663
lls_idx_mask = 0x00000001
#ID:0
UID:
         9A016B5A6E914B42AD4168C066EB04CA
State:
         sysinfo:1, tag:1, tagsz:1, out-of-sync:0
Owner:
Cert SN: 2B8D4FF0E71FE7E064288FE1B4F87E25232092D0
online:
         Yes
Route IP:0.0.0.0
vfid:
         0
has more:No
Tags:
idx:0, ttdl:1
                name:Domain-Users
idx:1, ttdl:1
                name:Remote-Allowed
idx:2, ttdl:1
                name:Group-Membership-Domain-Users
idx:3, ttdl:2
                name:Low
idx:5, ttdl:2
                name:Remote
idx:6, ttdl:1
                name:all_registered_clients
```

The `user_name` is the windows log in username learned by FortiClient. It might not match the username used in firewall user authentication.

<!-- page 1680 -->

```
# execute log filter category 0
# execute log filter field subtype ztna
# execute log display
1: date=2023-05-03 time=16:49:37 eventtime=1683157776498494503 tz="-0700" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=48054
srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.88.0.3
dstport=9443 dstintf="port2" dstintfrole="dmz" sessionid=19221 srcuuid="b458a65a-f759-51ea-d7df-
ef2e750026d1" service="tcp/9443" proxyapptype="http" proto=6 action="accept" policyid=10
policytype="policy" poluuid="92d54e0e-e949-51ed-5dba-7b4724d33d52" policyname="ZTNA-Allow-Simple"
duration=149 user="tsmith" group="LDAP-Remote-Allowed-Group" authserver="LDAP-fortiad" gatewayid=1
realserverid=1 vip="ZTNA-webserver" accessproxy="ZTNA-webserver"
clientdeviceid="9A016B5A6E914B42AD4168C066EB04CA" clientdevicemanageable="manageable"
clientdevicetags="EMS1_ZTNA_all_registered_clients/EMS1_CLASS_Remote" emsconnection="online"
wanin=301802 rcvdbyte=301802 wanout=3340 lanin=2876 sentbyte=2876 lanout=337447
fctuid="9A016B5A6E914B42AD4168C066EB04CA" appcat="unscanned"
```

### Scenario 2: access denied – user lhansen

**1.** If scenario 1 has just been tested, log in to the FortiGate and deauthenticate the user: **a.** Go to *Dashboard > Assets & Identities* and expand the *Firewall Users* widget. **b.** Right-click on the user *tsmith* and select deauthenticate. **2.** On a remote Windows PC, open the FortiClient app, select the *Zero Trust Telemetry* tab, and confirm that you are connected to the EMS server. **3.** In a browser, enter the address *webserver.ztnademo.com*. **4.** When the browser asks for the client certificate to use, select the EMS signed certificate, then click *OK*. This option might not appear if you have already selected the certificate when testing scenario 1. The client certificate is verified by the FortiGate to authenticate your identity. **5.** When prompted, enter the username *lhansen* and the password, and click *Sign in*. As *lhansen* is not a member of the *Remote-Allowed* group in Active Directory, it will not match the *LDAP-* *Remote-Allowed-Group* user group. Because no other policies are matched, this user is implicitly denied

**Verifying the results**

Go to *Dashboard > Assets & Identities*, expand the *Firewall Users* widget, and confirm that user *lhansen* is listed, but no applicable user group is returned.

```
  # execute log display
  1: date=2023-05-03 time=16:56:46 eventtime=1683158205537262334 tz="-0700" logid="0005000024"
  type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=48243
  srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.0.3.10
  dstport=9443 dstintf="root" dstintfrole="undefined" sessionid=19434 srcuuid="b458a65a-f759-51ea-
  d7df-ef2e750026d1" dstuuid="96e98cb0-e937-51ed-3e8b-9ee64af51512" service="tcp/9443"
  proxyapptype="http" proto=6 action="deny" policyid=0 policytype="proxy-policy" duration=10
  user="lhansen" authserver="LDAP-fortiad" vip="ZTNA-webserver" accessproxy="ZTNA-webserver"
  clientdeviceid="9A016B5A6E914B42AD4168C066EB04CA" clientdevicemanageable="manageable"
  clientdevicetags="EMS1_ZTNA_all_registered_clients/EMS1_CLASS_Remote" emsconnection="online"
  msg="Traffic denied because of failed to match a proxy-policy" wanin=0 rcvdbyte=0 wanout=0
lanin=2689 sentbyte=2689 lanout=72739 fctuid="9A016B5A6E914B42AD4168C066EB04CA" appcat="unscanned"
crscore=30 craction=131072 crlevel="high"
```

<!-- page 1681 -->
## ZTNA TCP forwarding access proxy example

In this example, a TCP forwarding access proxy (TFAP) is configured to demonstrate an HTTPS reverse proxy that forwards TCP traffic to the designated resource. The access proxy tunnels TCP traffic between the client and the FortiGate over HTTPS, and forwards the TCP traffic to the protected resource. It verifies user identity, device identity, and trust context, before granting access to the protected source.

TCP forwarding access proxy supports communication between the client and the access proxy without SSL/TLS encryption. The connection still begins with a TLS handshake. The client uses the HTTP 101 response to switch protocols and remove the HTTPS stack. Further end to end communication between the client and server are encapsulated in the specified TCP port, but not encrypted by the access proxy. This improves performance by reducing the overhead of encrypting an already secured underlying protocol, such as RDP, SSH, or FTPS. Users should still enable the encryption option for end to end protocols that are insecure.

In this example, RDP (Remote Desktop Protocol) and SMB (Server Message Block) protocol access are configured to one server, and SSH access to the other server. Encryption is disabled for RDP and SSH, and enabled for SMB.

FortiClient (Windows) must be running 7.0.3 or later to detect SMB.

You cannot use ZTNA connection rules and TCP forwarding on a Windows 7 endpoint.

This example assumes that the FortiGate EMS fabric connector is already successfully connected.

**To configure the ZTNA server for TCP access proxy in the GUI:**

**1.** Go to *Policy & Objects > ZTNA* and select the *ZTNA Server* tab. **2.** Click *Create New*. **3.** Set *Name* to *ZTNA-tcp-server*.

<!-- page 1682 -->

**4.** Set *Interface* to *port3*. The *IP address* and *Port* fields are automatically set to the IP address of the selected interface and the default port 443. **a.** Set *External IP* to *10.0.3.11*. **b.** Set *External port* to *8443*.

Verify that the IP address and port do not conflict with management access to the interface. Otherwise, change the IP address to another address on that subnet.

**5.** Select the *Default certificate*. Clients will be presented with this certificate when they connect to the access proxy VIP. **6.** Add server mapping: **a.** In the *Service/server mapping* table, click *Create New*. **b.** Set *Service* to *TCP Forwarding*. **c.** In the *Server* section, click *Address* and create a new address for the FortiAnalyzer server at 10.88.0.2. **d.** Set *Ports* to *22*. **e.** Click *OK*. **7.** Click *OK*. **8.** Use the CLI to add another server for the winserver server at 10.88.0.1 with ports 445 and 3389 to correspond to SMB and RDP:

```
config firewall access-proxy
    edit "ZTNA-tcp-server"
        config api-gateway
            edit 1
                config realservers
                    edit 0
           set address "winserver"
           set mappedport 445 3389
                    next
                end
            next
        end
    next
end
```

**9.** In the GUI, edit the ZTNA server named *ZTNA-tcp-server*, and verify the server mapping for winserver.

**To configure a simple ZTNA policy to allow traffic to the TCP access proxy in the GUI:**

**1.** Go to *Policy & Objects > Firewall Policy*, and click *Create New*. **2.** Set *Name* to *ZTNA_remote*. **3.** Set *Type* to *ZTNA*. **4.** Set *Incoming Interface* to *port3*. **5.** Set *Source* to *all*. **6.** Select the ZTNA server *ZTNA-tcp-server*. **7.** Configure the remaining options as needed. **8.** Click *OK*.

<!-- page 1683 -->

**To configure the access proxy VIP in the CLI:**

```
config firewall vip
    edit "ZTNA-tcp-server"
        set type access-proxy
        set extip 10.0.3.11
        set extintf "port3"
        set server-type https
        set extport 8443
        set ssl-certificate "Fortinet_SSL"
    next
end
```

**To configure the server addresses in the CLI:**

```
config firewall address
    edit "FAZ"
        set subnet 10.88.0.2 255.255.255.255
    next
    edit "winserver"
        set subnet 10.88.0.1 255.255.255.255
    next
end
```

**To configure access proxy server mappings in the CLI:**

```
config firewall access-proxy
    edit "ZTNA-tcp-server"
        set vip "ZTNA-tcp-server"
        config api-gateway
            edit 1
                set url-map "/tcp"
                set service tcp-forwarding
                config realservers
                    edit 1
                        set address "FAZ"
                        set mappedport 22
                    next
                    edit 2
                        set address "winserver"
                        set mappedport 445 3389
                    next
                end
            next
        end
    next
end
```

The mapped port (`mappedport`) restricts the mapping to the specified port or port range. If `mappedport` is not specified, then any port will be matched.

<!-- page 1684 -->

**To configure a ZTNA rule (proxy policy) in the CLI:**

```
config firewall policy
    edit 11
        set name "ZTNA_remote"
        set srcintf "port3"
        set dstintf "any"
        set action accept
        set srcaddr "all"
        set dstaddr "ZTNA-tcp-server"
        set schedule "always"
        set logtraffic all
        set nat enable
    next
end
```

For configuration examples using full ZTNA policy, see Configure a ZTNA policy on page 1595.

### Test the connection to the access proxy

Before connecting, users must have a ZTNA connection rule in FortiClient.

ZTNA TCP forwarding rules can be provisioned from the EMS server. See Provisioning ZTNA TCP forwarding rules via EMS for details.

**To create a ZTNA Destination in FortiClient:**

**1.** On the *ZTNA Destination* tab, click *Add Destination*. **2.** Set *Destination Name* to *SSH-FAZ*. **3.** Set *Destination Host* to *10.88.0.2:22*. This is the real IP address and port of the server. **4.** Set *Proxy Gateway* to *10.0.3.11:8443*. This is the access proxy address and port that are configured on the FortiGate. **5.** Leave *Encryption* disabled. This option determines whether or not the Client to FortiGate access proxy connection is encrypted in HTTPS.

<!-- page 1685 -->

**6.** Click *Create*. **7.** Create a second rule with the following settings:

- *Rule Name*: *RDP-winserver*

- *Destination Host*: *10.88.0.1:3389*

- *Proxy Gateway*: *10.0.3.11:8443*

- *Encryption*: Disabled **8.** Create a third rule with the following settings:

- *Rule Name*: *SMB-winserver*

- *Destination Host*: *10.88.0.1:445*

- *Proxy Gateway*: *10.0.3.11:8443*

- *Encryption*: Enabled

<!-- page 1686 -->

After creating the ZTNA connection rules, you can SSH, RDP, and SMB directly to the server IP address and port.

<!-- page 1687 -->

### Logs

```
# execute log filter category 0
# execute log filter field subtype ztna
# execute log display
```

**SSH:**

```
1: date=2023-05-04 time=11:56:35 eventtime=1683226594376318600 tz="-0700" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=62958
srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.88.0.2
dstport=22 dstintf="port2" dstintfrole="dmz" sessionid=31382 srcuuid="b458a65a-f759-51ea-d7df-
ef2e750026d1" service="SSH" proxyapptype="http" proto=6 action="accept" policyid=11
policytype="policy" poluuid="a63a424a-eaa9-51ed-cf84-b36eec5d2195" policyname="ZTNA_remote"
duration=178 gatewayid=1 vip="ZTNA-tcp-server" accessproxy="ZTNA-tcp-server"
clientdevicemanageable="manageable" wanin=2821 rcvdbyte=2821 wanout=2705 lanin=4556 sentbyte=4556
lanout=5087 appcat="unscanned"
```

<!-- page 1688 -->
**RDP:**

```
1: date=2023-05-04 time=11:59:14 eventtime=1683226753600713941 tz="-0700" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=63053
srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.88.0.1
dstport=3389 dstintf="port2" dstintfrole="dmz" sessionid=31513 srcuuid="b458a65a-f759-51ea-d7df-
ef2e750026d1" service="RDP" proxyapptype="http" proto=6 action="accept" policyid=11
policytype="policy" poluuid="a63a424a-eaa9-51ed-cf84-b36eec5d2195" policyname="ZTNA_remote"
duration=13 gatewayid=1 vip="ZTNA-tcp-server" accessproxy="ZTNA-tcp-server"
clientdevicemanageable="manageable" wanin=1588 rcvdbyte=1588 wanout=1040 lanin=2893 sentbyte=2893
lanout=3854 appcat="unscanned"
```

**SMB:**

```
1: date=2023-05-04 time=12:15:07 eventtime=1683227707205696615 tz="-0700" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=63113
srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.88.0.1
dstport=445 dstintf="port2" dstintfrole="dmz" sessionid=31635 srcuuid="b458a65a-f759-51ea-d7df-
ef2e750026d1" service="SMB" proxyapptype="http" proto=6 action="accept" policyid=11
policytype="policy" poluuid="a63a424a-eaa9-51ed-cf84-b36eec5d2195" policyname="ZTNA_remote"
duration=801 gatewayid=1 vip="ZTNA-tcp-server" accessproxy="ZTNA-tcp-server"
clientdevicemanageable="manageable" wanin=37670 rcvdbyte=37670 wanout=27153 lanin=33484
sentbyte=33484 lanout=44429 appcat="unscanned"
```

## ZTNA TCP forwarding access proxy with FQDN example

When defining ZTNA connection rules on FortiClient for TCP forwarding, it is sometimes desirable to configure the destination host address as an FQDN address instead of an IP address. Since the real servers are often servers in the corporate network, this layer of obfuscation prevents internal IPs from easily leaking to the public, and also makes the destination more easily recognizable by the end users.

One obstacle to overcome is getting remote hosts to resolve an internal FQDN that is typically only resolvable by an internal DNS in the corporate network. This can be solved with the following:

**1.** When an FQDN address is added in FortiClient’s ZTNA Destination, FortiClient will intercept connections destined for the FQDN address and replace the destination with a special IP address (such as 10.235.0.1). **2.** FortiClient listens to any traffic destined for the FQDN and its port and forwards the traffic using the TCP forwarding URL with FQDN to the ZTNA application gateway. **3.** The ZTNA application gateway will resolve the FQDN, matching the traffic to the ZTNA real server configuration with the same domain and address. **4.** If a valid ZTNA real server entry is found, traffic is forwarded to the real server.

<!-- page 1689 -->

### Example

In this example, a FortiAnalyzer in the internal network is added to the FortiGate access proxy for TCP forwarding. A ZTNA Destination is configured on the FortiClient, with the destination host field pointing to the FQDN addresses of the internal servers. The FQDN address is also resolvable by the FortiGate and the same FQDN is used in the real server mapping.

This example assumes that the FortiGate EMS Fabric connector is already successfully connected.

This features requires a minimum FortiClient and FortiClient EMS version of 7.0.3.

**To configure the TCP forwarding access proxy:**

**1.** Go to *Policy & Objects > ZTNA* and select the *ZTNA Server* tab. **2.** Click *Create new*. **3.** Set *Name* to *ZTNA-webserver*. **4.** Configure the network settings: **a.** Set *Interface* to *WAN (port3)*. **b.** Set *IP address* to *10.0.3.10*. **c.** Set *Port* to *9043*. **5.** Select the *Default certificate*. Clients will be presented with this certificate when they connect to the application gateway VIP. **6.** Add server mapping: **a.** In the *Service/server mapping* table, click *Create new*. **b.** For *Service*, select *TCP Forwarding*. **c.** Under *Server*: **i.** For *Address*, create a new FQDN address called *FAZ-FQDN* for the FortiAnalyzer at fortianalyzer.ztnademo.com, then click *OK*. **ii.** Apply the new address object as the address for the new server. **iii.** Set *Ports* to *22*. **iv.** Click *OK*. **7.** Click *OK* to complete.

**To configure the ZTNA rule:**

**1.** Go to *Policy & Objects > Proxy Policy*. **2.** Click *Create new*. **3.** Set *Name* to *ZTNA-Admin-Access*. **4.** Set *Incoming Interface* to *WAN (port3)*.

<!-- page 1690 -->

**5.** Set *Source* to *all*. **6.** Set *Destination* to the same *FAZ-FQDN* address created before. **7.** Select the ZTNA server *ZTNA-webserver*. **8.** Configure the remaining options as needed. **9.** Click *OK*.

### Testing the connection to the TCP forwarding access proxy

Before connecting, users must have a ZTNA Destination in FortiClient.

ZTNA TCP forwarding rules can be provisioned from the EMS server. See FQDN-based ZTNA TCP forwarding services for more details.

**To create the ZTNA rules in FortiClient and connect:**

**1.** From the *ZTNA Destination* tab, click *Add Destination*. **2.** Create a rule for the FortiAnalyzer: **a.** Set *Destination Name* to *SSH*. **b.** Set *Destination Host* to *fortianalyzer.ztnademo.com:22*. **c.** Set *Proxy Gateway* to *10.0.3.10*. **d.** Click *Create*. **3.** Upon creating the ZTNA rules, FortiClient now resolves fortianalyzer.ztnademo.com to a special address, overriding any DNS resolution for this host. From the Windows command prompt:

```
> ping fortianalyzer.ztnademo.com
Pinging fortianalyzer.ztnademo.com [10.235.0.1] with 32 bytes of data:
```

Note that the ping will not be successful. **4.** FortiClient will listen to the traffic to this FQDN and forward them to the TCP forwarding access proxy. **5.** Have the remote user connect to fortianalyzer.ztnademo.com from Powershell. The connection will be successful.

From the FortiGate, go to *Log & Report > ZTNA Traffic* to view the logs. Alternatively, use the CLI to display the most recent ZTNA logs:

<!-- page 1691 -->

```
# execute log filter category 0
# execute log filter field subtype ztna
# execute log display
1: date=2024-09-16 time=12:02:24 eventtime=1726513343785273146 tz="-0700" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=17805
srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.88.0.2
dstport=22 dstintf="port2" dstintfrole="dmz" sessionid=56690 srcuuid="b458a65a-f759-51ea-d7df-
ef2e750026d1" service="SSH" proxyapptype="http" proto=6 action="accept" policyid=2
policytype="proxy-policy" poluuid="63e2dc6c-6f47-51ef-1470-bc6c947cfab9" policyname="ZTNA-Admin-
Access" duration=909 user="tsmith" group="ZTNA-SAML-Admin" gatewayid=3 vip="ZTNA-webserver"
accessproxy="ZTNA-webserver" clientdevicemanageable="manageable" clientcert="yes" wanin=2797
rcvdbyte=2797 wanout=2121 lanin=4154 sentbyte=4154 lanout=5953 appcat="unscanned"
```

## ZTNA SSH access proxy example

ZTNA can be configured with SSH access proxy to provide a seamless SSH connection to the server.

Advantages of using an SSH access proxy instead of a TCP forwarding access proxy include:

- Establishing device trust context with user identity and device identity checks.

- Applying SSH deep inspection to the traffic through the SSH related profile.

- Performing optional SSH host-key validation of the server.

- Using one-time user authentication to authenticate the ZTNA SSH access proxy connection and the SSH server connection.

### Perform SSH host-key validation of the server

To act as a reverse proxy for the SSH server, the FortiGate must perform SSH host-key validation to verify the identity of the SSH server. The FortiGate does this by storing the public key of the SSH server in its SSH host-key configurations. When a connection is made to the SSH server, if the public key matches one that is used by the server, then the connection is established. If there is no match, then the connection fails.

<!-- page 1692 -->

### One-time user authentication

SSH access proxy allows user authentication to occur between the client and the access proxy, while using the same user credentials to authenticate with the SSH server. The following illustrates how this works:

**1.** The remote endpoint registers to FortiClient EMS and receives the client certificate. **2.** The remote endpoint tries to connect to the SSH access proxy. It must use the same username that is later used for access proxy authentication. **3.** The FortiGate challenges the endpoint with device identity validation. **4.** The remote endpoint provides the EMS issued certificate for device identification. **5.** The FortiGate challenges the endpoint with user authentication. For example, this could be done with basic or SAML authentication. **6.** The users enters their credentials on the remote endpoint. **7.** The FortiGate authenticates the user and collects the username. **8.** Using the FortiGate's CA or the customer's CA certificate, the FortiGate signs an SSH certificate and embeds the username in its principal. **9.** The FortiGate attempts to connect to the SSH server using the certificate authentication. **10.** The SSH server verifies the authenticity of the certificate, and matches the username principal against its authorized_keys file. **11.** If the username matches a record in the file, then the SSH connection is established. If no match is found, then the SSH connection fails.

### Example

In this example, an SSH connection is established using SSH access proxy with host-key validation and one-time authentication.

- The SSH server is a Linux based server that uses sshd to provide remote access

- For SSH host-key validation, the public key of the SSH server has been imported into the FortiGate.

- For one-time authentication using certificate authentication:

- The SSH server must allow certificate authentication.

- The SSH server must have the proper entry in its authorized_keys file that contains the user principal and the FortiGate CA's public key.

- The entry is present in the user directory corresponding to the user that is trying to log in.

<!-- page 1693 -->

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
        set password ENC <hidden password>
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

**4.** Allow remote SSH log in with certificate authentication and principal name: **a.** Log in to the SSH server using the account that will be granted remote SSH access (in this example: *radCurtis*): **b.** Locate the account's authorized_keys file in the *~/.ssh* directory:

```
$ ls -la ~/.ssh
total 12
drwxrwxr-x 2 radCurtis radCurtis 4096 Aug 10 19:14 .
drwxr-xr-x 5 radCurtis radCurtis 4096 Aug 10 19:13 ..
-rw-rw-r-- 1 radCurtis radCurtis
                                  419 Aug 10 19:14 authorized_keys
```

**c.** If the directory and file do not exist, create the directory:

```
$ mkdir ~/.ssh
```

**d.** Create an entry containing the following keywords and add them to the authorized_keys file:

<!-- page 1694 -->

```
echo 'cert-authority,principals="radCurtis" ssh-rsa AAAAB3**********JLXlxj3' >>
authorized_keys
```

Where:

- `cert-authority` - indicates that this entry is used in certificate authentication by validating the certificate using the public key provided in this entry.

- `principals="radCurtis"` - indicates the user that must match with the username embedded in the SSH certificate.

- `ssh-rsa AAAAB3**********JLXlxj3` - indicates the FortiGate CA’s public key that is used to validate the SSH certificate. **5.** Restart the sshd service:

```
$ sudo systemctl stop sshd
$ sudo systemctl start sshd
```

The SSH server can now accept SSH connection from *radCurtis@<server IP>*, where the SSH certificate used by the FortiGate to log in contains radCurtis embedded as a principal.

When a user connects from a SSH client using *<username>@<server IP>*, sshd will locate the authorized_keys file in the directory */home/<username>/.ssh/authorized_* *keys*. If the authorized_keys is not in that directory, authentication will fail on the SSH server side. If you suspect that authentication is failing on the SSH server, use the following commands to manually start sshd in debug mode to troubleshoot:

```
$ sudo systemctl stop sshd
$ /usr/sbin/sshd -ddd -p 22
```

**To configure the FortiGate :**

**1.** Configure a new VIP to allow access to the SSH access proxy over 192.168.2.87:443:

```
config firewall vip
    edit "ZTNA_SSH"
        set type access-proxy
        set extip 192.168.2.87
        set extintf "any"
        set server-type https
        set extport 443
        set ssl-certificate "Fortinet_SSL"
    next
end
```

**2.** Configure the address object for the SSH server:

```
config firewall address
    edit "SSH_server"
        set subnet 192.168.20.1 255.255.255.255
    next
end
```

<!-- page 1695 -->
**3.** Configure the host-key that will be used to authenticate the SSH server. The public-key was retrieved when pre-configure the Linux SSH server (step 1b).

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

**5.** Configure the access-proxy server setting:

```
config firewall access-proxy
    edit "ZTNA_SSH"
        set vip "ZTNA_SSH"
        config api-gateway
            edit 1
                set url-map "tcp"
                set service tcp-forwarding
                config realservers
                    edit 1
                        set address "SSH_server"
                        set type ssh
                        set ssh-client-cert "ssh-access-proxy"
                        set ssh-host-key-validation enable
                        set ssh-host-key "ed25519"
                    next
                end
            next
        end
    next
end
```

**6.** Configure the RADIUS setting, user setting, and user group to apply user authentication to the access proxy connection using RADIUS:

<!-- page 1696 -->

```
config user radius
    edit "Win2k16-Radius"
        set server "192.168.20.6"
        set secret ENC <secret>
    next
end
config user local
    edit "radCurtis"
        set type radius
        set radius-server "Win2k16-Radius"
    next
end
config user group
        edit "radius_group"
        set member "radCurtis" "Win2k16-Radius"
    next
end
```

**7.** Create the authentication scheme and rule to perform the authentication:

```
config authentication scheme
    edit "basic_auth"
        set method basic
        set user-database "Win2k16-Radius"
    next
end
config authentication rule
    edit "ztna-basic"
        set srcaddr "all"
        set ip-based disable
        set active-auth-method "basic_auth"
        set web-auth-cookie enable
    next
end
```

**8.** Configure the full ZTNA policy to allow traffic to the SSH server, and apply user authentication, posture check, and a security profile where necessary:

```
config firewall proxy-policy
    edit 5
        set name "SSH-proxy"
        set proxy access-proxy
        set access-proxy "ZTNA_SSH"
        set srcintf "port1"
        set srcaddr "all"
        set dstaddr "all"
        set ztna-ems-tag "FCTEMS8821001056_ems138_av_tag"
        set action accept
        set schedule "always"
        set groups "radius_group"
        set utm-status enable
        set ssl-ssh-profile "custom-deep-inspection"
    next
end
```

<!-- page 1697 -->
**To check the results:**

**1.** On the remote client, open FortiClient, go to the *Zero Trust Telemetry* tab, and make sure that it is connected to the EMS server. **2.** Go to the *ZTNA Destination* tab and click *Add Destination*. **3.** Configure the Destination, then click *Create*:

| **Rule Name** | SSH-Linux |
|---|---|
| **Destination Host** | 192.168.20.1:22 |
| **Proxy Gateway** | 192.168.2.87:443 |
| **Mode** | Transparent |
| **Encryption** | Disabled (recommended) |

When Encryption is disabled, the connection between the client and FortiGate application gateway is not encapsulated in HTTPS after the client and FortiGate connection is established. This allows for less overhead, because SSH is already a secure connection. **4.** Open an SSH client, such as PuTTy, and make an SSH connection to *radCurtis@192.168.20.1* on port *22*. **5.** After device authentication is performed and passes in the background, FortiClient prompts the user to sign in. Enter the username, *radCurtis*, and password, then click *Sign in*.

After successful user authentication, the SSH connection is established without an additional log in.

**6.** On the FortiGate, check the logged in user:

<!-- page 1698 -->

**a.** Go to *Dashboard > Assets & Identities* and expand the *Firewall Users* widget. **b.** Check the WAD proxy user list:

```
# diagnose wad user list
ID: 2, VDOM: root, IPv4: 10.10.10.25
  user name
              : radCurtis
  worker
              : 0
  duration
              : 614
  auth_type
              : Session
  auth_method : Basic
  pol_id
              : 5
  g_id
              : 12
  user_based
              : 0
  expire
              : 53
  LAN:
    bytes_in=3403 bytes_out=5699
  WAN:
    bytes_in=3681 bytes_out=3132
```

**7.** The successful connection is logged in the forward traffic logs after the SSH connection has disconnected:

```
# execute log display
25 logs found.
10 logs returned.
1: date=2021-08-11 time=17:59:56 eventtime=1628729996110159120 tz="-0700" logid="0000000024"
type="traffic" subtype="forward" level="notice" vd="root" srcip=10.10.10.25 srcport=50627
srcintf="port1" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved"
dstip=192.168.20.1 dstport=22 dstintf="root" dstintfrole="undefined" sessionid=1926338
srcuuid="5445be2e-5d7b-51ea-e2c3-ae6b7855c52f" service="SSH" proto=6 action="accept"
policyid=5 policytype="proxy-policy" poluuid="16fb5550-e976-51eb-e76c-d45e96dfa5dc"
policyname="SSH-proxy" duration=67 user="radCurtis" group="radius_group" authserver="Win2k16-
Radius" wanin=3681 rcvdbyte=3681 wanout=3132 lanin=3403 sentbyte=3403 lanout=5699
appcat="unscanned"
```

## ZTNA application gateway with SAML authentication example

SAML can be used with ZTNA as an authentication method. This allows user credentials to be stored remotely on an Identity Provider (IdP), with the FortiGate acting as the Service Provider (SP) to redirect users to the IdP for authentication. Once authenticated, the FortiGate as the trust broker can perform policy enforcement and authorization based on the SAML assertion that is returned.

For a basic configuration:

**1.** Configure a SAML SSO object on the FortiGate. **2.** Apply the SAML SSO object to an authentication scheme. **3.** Apply SAML to the ZTNA server object. **4.** Create a user group that uses the SAML SSO object as its remote authentication server. **5.** Apply the user group to a ZTNA policy.

<!-- page 1699 -->

For a more advanced configuration, the group attribute returned from the SAML assertion from the IdP can be ignored and instead, the authenticated user can be queried using a different method, such as LDAP, to acquire its user group. The returned user group is then used for authorization on the ZTNA policy.

In this example, the configuration steps are:

**1.** Configure a SAML SSO object on the FortiGate. **2.** Configure an LDAP server object on the FortiGate. **3.** Apply the SAML SSO object to an authentication scheme, with the user-database configured to the LDAP server object. **4.** Apply SAML to the ZTNA server object. **5.** Create a user group that uses the LDAP server object as its remote authentication server. **6.** Apply the user group to a ZTNA policy.

### Example

In this example, an HTTPS access proxy is configured, and SAML authentication is applied to authenticate the client. The FortiGate acts as the SAML SP and a SAML authenticator serves as the IdP. In addition to verifying the user and device identity with the client certificate, the user is also authorized based on user credentials to establish a trust context before granting access to the protected resource. The user group returned from the SAML assertion is overridden by the group returned from querying the LDAP server directly.

This example assumes that the FortiGate EMS fabric connector is already successfully connected.

**To configure the access proxy VIP:**

```
config firewall vip
    edit "ZTNA_server01"
        set type access-proxy
        set extip 172.18.62.32
        set extintf "any"
        set server-type https
        set extport 7831
        set ssl-certificate "Fortinet_SSL"
    next
end
```

<!-- page 1700 -->
**To configure access proxy server mappings:**

```
config firewall access-proxy
    edit "ZTNA_server01"
        set vip "ZTNA_server01"
        config api-gateway
            edit 1
                set service https
                config realservers
                    edit 1
                        set ip 172.18.62.25
                        set port 443
                    next
                end
            next
        end
    next
end
```

**To configure a SAML server:**

When SAML authentication is used in a ZTNA access-proxy configuration, FortiGate will automatically create a virtual host for the SAML domain and the login path for api-gateway matching. `fgt9.myqalab.local:7831/XX/YY/ZZ/saml/login/` produces:

- virtual-host: `fgt9.myqalab.local:7831`

- api-gateway: `/XX/YY/ZZ/saml/login/` For this reason, the SAML domain must not be the same as the ZTNA server domain.

```
config user saml
    edit "saml_ztna"
        set cert "Fortinet_CA_SSL"
        set entity-id "https://fgt9.myqalab.local:7831/samlap"
        set single-sign-on-url "https://fgt9.myqalab.local:7831/XX/YY/ZZ/saml/login/"
        set single-logout-url "https://fgt9.myqalab.local:7831/XX/YY/ZZ/saml/logout/"
        set idp-entity-id "http://MYQALAB.LOCAL/adfs/services/trust"
        set idp-single-sign-on-url "https://myqalab.local/adfs/ls"
        set idp-single-logout-url "https://myqalab.local/adfs/ls"
        set idp-cert "REMOTE_Cert_4"
        set digest-method sha256
        set adfs-claim enable
        set user-claim-type upn
        set group-claim-type group-sid
    next
end
```

<!-- page 1701 -->
**To map the SAML server into an access proxy configuration:**

```
config firewall access-proxy
    edit "ZTNA_server01"
        config api-gateway
             edit 3
                set service samlsp
                set saml-server "saml_ztna"
            next
        end
    next
end
```

**To configure an LDAP server and an LDAP server group to verify user groups:**

```
config user ldap
    edit "ldap-10.1.100.198"
        set server "10.1.100.198"
        set cnid "cn"
        set dn "dc=myqalab,dc=local"
        set type regular
        set username "cn=fosqa1,cn=users,dc=myqalab,dc=local"
        set password **********
        set group-search-base "dc=myqalab,dc=local"
    next
end
config user group
    edit "ldap-group-saml"
        set member "ldap-10.1.100.198"
    next
end
```

**To configure the authentication rule and scheme to match the new SAML server:**

```
config authentication rule
    edit "saml_ztna"
        set srcintf "port10"
        set srcaddr "all"
        set ip-based disable
        set active-auth-method "saml_ztna"
        set web-auth-cookie enable
    next
end
config authentication scheme
    edit "saml_ztna"
        set method saml
        set saml-server "saml_ztna"
        set saml-timeout 30
        set user-database "ldap-10.1.100.198"
    next
end
```

<!-- page 1702 -->
**To enable user group authentication in an access-proxy type firewall proxy-policy:**

```
config firewall proxy-policy
    edit 6
        set name "ZTNA_remote"
        set proxy access-proxy
        set access-proxy "ZTNA_server01"
        set srcintf "any"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set groups "ldap-group-saml"
        set utm-status enable
        set ssl-ssh-profile "certificate-inspection"
    next
end
```

### Testing the connection

**To test the connection:**

It is not necessary to configure a *ZTNA Destination* on the FortiClient for the HTTPS access proxy use case. In fact, configuring a *ZTNA Destination* rule for the website may interfere with its operation.

**1.** On a client PC, try to access the webpage through the HTTPS access proxy. For example, go to http://172.18.62.32:7831 in a browser. **2.** The client PC is prompted for a client certificate. After the certificate is validated, you are redirected to a SAML log in portal.

<!-- page 1703 -->

**3.** Enter your user credentials. The SAML server authenticates and sends a SAML assertion response message to the FortiGate. **4.** The FortiGate queries the LDAP server for the user group, and then verifies the user group against the groups or groups defined in the proxy policy. **5.** The user is proxied to the webpage on the real web server.

### Logs and debugs

Use the following command to check the user information after the user has been authenticated:

```
# diagnose wad user list
ID: 7, VDOM: vdom1, IPv4: 10.1.100.143
  user name
              : test1@MYQALAB.local
  worker
              : 0
  duration
              : 124
  auth_type
              : Session
  auth_method : SAML
  pol_id
              : 6
  g_id
              : 13
  user_based
              : 0
  expire
              : no
  LAN:
    bytes_in=25953 bytes_out=14158
  WAN:
    bytes_in=8828 bytes_out=6830
```

**Event log:**

```
1: date=2021-03-24 time=19:02:21 eventtime=1616637742066893182 tz="-0700" logid="0102043025"
type="event" subtype="user" level="notice" vd="vdom1" logdesc="Explicit proxy authentication
successful" srcip=10.1.100.143 dstip=172.18.62.32 authid="saml" user="test1@MYQALAB.local"
group="N/A" authproto="HTTP(10.1.100.143)" action="authentication" status="success"
reason="Authentication succeeded" msg="User test1@MYQALAB.local succeeded in authentication"
```

**Traffic log:**

<!-- page 1704 -->

```
1: date=2021-03-24 time=19:09:06 eventtime=1616638146541253587 tz="-0700" logid="0000000010"
type="traffic" subtype="forward" level="notice" vd="vdom1" srcip=10.1.100.143 srcport=58084
srcintf="port10" srcintfrole="undefined" dstcountry="Reserved" srccountry="Reserved"
dstip=172.18.62.25 dstport=443 dstintf="vdom1" dstintfrole="undefined" sessionid=8028
service="HTTPS" wanoptapptype="web-proxy" proto=6 action="accept" policyid=6 policytype="proxy-
policy" poluuid="8dcfe762-8d0b-51eb-82bf-bfbee59b89f2" duration=8 user="test1@MYQALAB.local"
group="ldap-group-saml" authserver="ldap-10.1.100.198" wanin=10268 rcvdbyte=10268 wanout=6723
lanin=7873 sentbyte=7873 lanout=10555 appcat="unscanned"
```

## ZTNA application gateway with SAML and MFA using FortiAuthenticator example

ZTNA application gateway supports device verification using device certificates that are issued by EMS. To authenticate users, administrators can use either basic or SAML authentication. An advantage of SAML authentication is that multi-factor authentication (MFA) can be provided by the SAML Identity Provider (IdP).

In these examples, a FortiAuthenticator is used as the IdP, and MFA is applied to user authentication for remote users accessing the web, RDP, and SSH resources over the ZTNA application gateway. It is assumed that the FortiGate EMS fabric connector has already been successfully connected.

- Configuring FortiAuthenticator on page 1705

- Configuring the FortiGate SAML settings on page 1709

- Example 1 - Applying SAML and MFA to ZTNA HTTPS access proxy on page 1714

- Example 2 - Applying SAML and MFA to a ZTNA TCP forwarding access proxy for RDP connections on page 1716

- Example 3 - Applying SAML and MFA to a ZTNA SSH access proxy on page 1719

DNS resolutions:

- webserver.ztnademo.com:9443 -> 10.0.3.10:9443

- fac.ztnademo.com -> 10.0.3.7

<!-- page 1705 -->

The FortiAuthenticator (FAC) integrates with Active Directory (AD) on the Windows Domain Controller, which is also acting as the EMS server. Users are synchronized from the AD to the FAC, and remote users are configured with token-based authentication. SAML authentication is configured on the FortiGate, pointing to the FAC as the SAML IdP. The SAML server is applied to the ZTNA application gateway authentication scheme and rule, to provide the foundation for applying user authentication on individual ZTNA policies.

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

<!-- page 1706 -->

**6.** On the *Import Remote LDAP User* screen, configure the following settings: **a.** For *Remote LDAP Server*, select *FortiAD*. **b.** For *Action*, select *Import users*. **i.** Click *Go*. **ii.** Select the users to import. **iii.** Click *OK*. The screen displays the users that are imported.

For more details, see LDAP in the FortiAuthenticator Administration Guide.

**To configure a remote LDAP user to use MFA:**

**1.** Go to *Authentication > User Management > Remote Users*, and edit a user. **2.** Enable *One-Time Password (OTP) authentication*. **a.** Set *Deliver token codes from*. **b.** Set *Deliver token by*. For this example, select *FortiToken > Mobile*, select the Token from the drop-down list, and set the *Activation delivery method* to email. **3.** In the *User Information* section, add the email address that will be used for the FortiToken activation.

<!-- page 1707 -->

**4.** Click *OK*. An activation email is sent to the user that they can use to install the token to their FortiToken Mobile app. For more details, see Remote users in the FortiAuthenticator Administration Guide.

**To configure SAML IdP:**

**1.** Go to *Authentication > SAML IdP > General* and enable *Enable SAML Identity Provider portal*. **2.** The *Server address* is the device FQDN or IP address (configured in the System Information widget at *System > Dashboard > Status*). In this example, it is *fac.ztnademo.com*. **3.** Set *Username input format* to *username@realm*. **4.** Click *Add a realm* in the *Realms* table: **a.** Set *Realm* to the just created LDAP realm (*FortiAD*). **b.** Optionally, enable *Filter* and select the required users groups. In this example, *Sales* is configured. **5.** Set *Default IdP certificate* to the certificate that will be used in the HTTPS connection to the IdP portal.

**6.** Click *OK*.

<!-- page 1708 -->

**7.** Go to *Authentication > SAML IdP > Service Providers*, and click *Create New* to create a service provider (SP) for the FortiGate SP. **8.** Configure the following, which must match what will be configured on the FortiGate:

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

**9.** Click *OK*. **10.** Edit the just created SP object and, under *Assertion Attribute*, click *Add Assertion Attribute*. **11.** Set *SAML attribute* to the username and set *User attribute* to *Username*, then click *OK*. **12.** Click *OK*.

For more details, see Configuring SAML settings in the SAML Interoperability Guide.

<!-- page 1709 -->

### Configuring the FortiGate SAML settings

On FortiGate, a SAML user is used to define the SAML SP and IdP settings. This user is then applied to the ZTNA proxy using an authentication scheme, rule, and settings. A ZTNA server is then created to allow access to the SAML SP server so that end users can reach the FortiGate SP's captive portal. The SAML user must then be added to a ZTNA policy to trigger authentication when accessing the ZTNA application gateway.

**To create a new SAML user/server from the GUI:**

**1.** On the FortiGate, go to *User & Authentication > Single Sign-On*. **2.** Click *Create New*. **3.** Set *Name* to *ZTNA-FAC-SAML*. **4.** Set *Address* to *webserver.ztnademo.com:9443*. The *Entity ID*, *Assertion consumer service URL* and *Single logout service URL* will be updated. These should be the same URLs you inputted into FAC. **5.** Enable *Certificate*, then select the certificate used for the client. In this example, the *ztna-wildcard* certificate is a local certificate that is used to sign SAML messages that are exchanged between the client and the FortiGate SP.

**6.** Use the settings from the Identity Provider to fill the custom *Identity Provider Details*. In this example, we select *Fortinet Product*, and fill in the fields as follows:

| **Address** | fac.ztnademo.com |
|---|---|
| **Prefix** | ztna |
| **IdP certificate** | REMOTE_Cert_1 |

- Where the `REMOTE_Cert_1` certificate is a remote certificate that is used to identify the IdP; in this example, fac.ztnademo.com. **7.** Set *Attribute used to identify users* to *username*. Attributes to identify users and groups are case sensitive.

<!-- page 1710 -->

**8.** Click *Submit* to save the settings.

**To create a new SAML user/server from the CLI:**

```
config user saml
    edit "ZTNA-FAC-SAML"
        set cert "ztna-wildcard"
        set entity-id "http://webserver.ztnademo.com:9443/remote/saml/metadata/"
        set single-sign-on-url "https://webserver.ztnademo.com:9443/remote/saml/login"
        set single-logout-url "https://webserver.ztnademo.com:9443/remote/saml/logout"
        set idp-entity-id "http://fac.ztnademo.com/saml-idp/ztna/metadata/"
        set idp-single-sign-on-url "https://fac.ztnademo.com/saml-idp/ztna/login/"
        set idp-single-logout-url "https://fac.ztnademo.com/saml-idp/ztna/logout/"
        set idp-cert "REMOTE_Cert_1"
        set user-name "username"
        set digest-method sha1
    next
end
```

**To create a user group for the SAML user object:**

**1.** Under *User & Authentication > User Groups*, click *Create New*. **2.** Set *Name* to *ztna-saml-users*. **3.** Under *Remote Groups*, click *Add*. **4.** For *Remote Server*, select *ZTNA-FAC-SAML*. **5.** Click *OK*. **6.** Click *OK* again to save.

<!-- page 1711 -->

**To apply the SAML server to proxy authentication from the GUI:**

**1.** Go to *Policy & Objects > Authentication*. **2.** Go to the *Authentication Schemes* tab and click *Create New*. **3.** Set the name to *ZTNA-SAML-scheme*. **4.** Set *Method* to *SAML*. **5.** Set *SAML SSO server* to *ZTNA-FAC-SAML*. **6.** Click *OK*. **7.** Go to *Policy & Objects > Authentication*. **8.** Click *Create New*. **9.** Set the *Name* to *ZTNA-SAML-rule*. **10.** Set *Source Address* to *all*. **11.** Set *Incoming interface* to *port3*. **12.** Set *Protocol* to *HTTP*. **13.** Enable *Authentication Scheme* and select *ZTNA-SAML-scheme*. **14.** Set *IP-based Authentication* to *Disable*. **15.** Click *OK*.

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

<!-- page 1712 -->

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

**To configure a ZTNA application gateway to allow SAML authentication requests to the SP:**

**1.** Configure the ZTNA server: **a.** Go to *Policy & Objects > ZTNA*, select the *ZTNA Server* tab, and click *Create New*. **b.** Configure the following:

| **Name** | ZTNA-access |
|---|---|
| **Interface** | Any |
| **IP address** | 10.0.3.10 |
| **Port** | 9443 |
| **SAML** | Enabled |
| **SAML SSO server** | ZTNA-FAC-SAML |
| **Default certificate** | ztna-wildcard |

**c.** Click *OK*. **2.** Define the full ZTNA policy to allow access to the ZTNA server: **a.** Go to *Policy & Objects > Proxy policy* and click *Create New*. **b.** Configure the following:

| **Name** | ZTNA-Rule |
|---|---|
| **Type** | ZTNA |
| **Incoming Interface** | port3 |
| **Source (Address)** | all |
| **Source (User)** | ztna-saml-users |
| **Destination** | all |
| **ZTNA Server** | ZTNA-access |
| **Action** | Accept |
| **Log Allowed Traffic** | All Sessions |

<!-- page 1713 -->

**c.** Click *OK*.

**To configure a VIP and a firewall policy to forward IdP authentication traffic to the FortiAuthenticator:**

Remote clients connect to the FortiAuthenticator IdP behind the FortiGate using a VIP. In this example, users connect to the FQDN fac.ztnademo.com that resolves to the VIP's external IP address.

**1.** Configure the VIP to forward traffic to the FortiAuthenticator: **a.** Go to *Policy & Objects > Virtual IPs* and navigate to the *Virtual IP* tab. **b.** Click *Create new* . **c.** Configure the following:

| **Name** | FAC-VIP |
|---|---|
| **Interface** | Any |
| **External IP address/range** | 10.0.3.7 |
| **Map to > IPv4** **address/range** | 10.88.0.7 |
| **Port Forwarding** | Enabled |
| **Protocol** | TCP |
| **External service port** | 443 |
| **Map to IPv4 port** | 443 |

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

<!-- page 1714 -->

**c.** Click *OK*.

### Example 1 - Applying SAML and MFA to ZTNA HTTPS access proxy

In this HTTPS access proxy example, two real servers are implemented with round robin load balancing performed between them. The HTTPS access proxy is configured on the same ZTNA server as was configured in the authentication step. The same ZTNA rule and firewall policy also apply.

**To configure the ZTNA server for HTTPS access proxy with load balancing:**

**1.** Go to *Policy & Objects > ZTNA* and select the *ZTNA Server* tab. **2.** Edit the ZTNA-access server. **3.** In the *Service/server mapping* table, click *Create New*: **a.** Set *Service* to *HTTPS*. **b.** Set *Virtual Host* to *Any Host*. **c.** In the *Server* section, select *IP*: **i.** Set *IP address* to *10.88.0.3*. **ii.** Set *Port* to *9443*. **iii.** Click *OK*. **4.** Click *OK*. **5.** Use the CLI to configure the second server with IP *10.88.0.4*.

```
config firewall access-proxy
    edit "ZTNA-access"
        config api-gateway
            edit 1
                config realservers
                    edit 0
                        set ip 10.88.0.4
                        set port <real server 2 port>
                    next
                end
            next
        end
    next
end
```

**6.** In the GUI, edit the ZTNA-access server and verify the server mapping. **a.** In the *Service/server* mapping table, edit the entry. The *Load balancing* option is visible, and additional real servers can be added by clicking *Create new*. **b.** Click *Cancel*.

**Testing and verification:**

From the remote endpoint, user Tom Smith attempts to connect to the web server over ZTNA:

<!-- page 1715 -->

**1.** On the remote Windows computer, open FortiClient and register to the EMS server.

It is not necessary to configure a *ZTNA Destination* on the FortiClient for the HTTPS access proxy use case. In fact, configuring a *ZTNA Destination* rule for the website may interfere with its operation.

**2.** Open a browser and attempt to connect to the web server at *https://webserver.ztnademo.com:9443*. **3.** Device authentication prompts the user for their device certificate. Select the certificate issued by EMS and click *OK*. **4.** FortiGate receives the SAML request and redirects the user to the IdP login screen. Enter the username and password for Tom Smith and click *Login*. **5.** A second prompt opens asking for the *Token Code*. Enter the code then click *Verify*.

**6.** The FortiAuthenticator IdP verifies the login, then sends the SAML assertion back to the user. **7.** The browser redirects the assertion to the FortiGate SP, which decides if the user is allowed access. **8.** On a successful log in, FortiGate redirects the user to the web page that they are trying to access.

**Logs and debugs:**

On the FortiGate, a successful connection can be seen in *Log & Report > Forward Traffic log*, or by using the CLI:

```
# execute log filter category 0
# execute log filter field subtype srcip
# execute log display
...
2: date=2023-05-09 time=00:47:56 eventtime=1683618475812847145 tz="-0700" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=17201
srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.88.0.4
dstport=9443 dstintf="port2" dstintfrole="dmz" sessionid=141588 service="tcp/9443"
proxyapptype="http" proto=6 action="accept" policyid=1 policytype="proxy-policy" policyname="ZTNA-
Rule" duration=83 user="tsmith" group="ztna-saml-users" authserver="ZTNA-FAC-SAML" gatewayid=1
realserverid=2 vip="ZTNA-access" accessproxy="ZTNA-access" clientdevicemanageable="manageable"
wanin=316227 rcvdbyte=316227 wanout=6477 lanin=14843 sentbyte=14843 lanout=315122
appcat="unscanned"
…
8: date=2023-05-09 time=00:46:09 eventtime=1683618369392379538 tz="-0700" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=17177
srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.88.0.3
dstport=9443 dstintf="port2" dstintfrole="dmz" sessionid=141526 service="tcp/9443"
proxyapptype="http" proto=6 action="accept" policyid=1 policytype="proxy-policy"
poluuid="08a04362-ee38-51ed-77fa-737e2656f04a" policyname="ZTNA-Rule" duration=63 user="tsmith"
group="ztna-saml-users" authserver="ZTNA-FAC-SAML" gatewayid=1 realserverid=1 vip="ZTNA-access"
accessproxy="ZTNA-access" clientdevicemanageable="manageable" wanin=313997 rcvdbyte=313997
wanout=4894 lanin=14676 sentbyte=14676 lanout=314865 appcat="unscanned"
…
10: date=2023-05-09 time=00:45:26 eventtime=1683618326285366024 tz="-0700" logid="0000000013"
type="traffic" subtype="forward" level="notice" vd="root" srcip=10.0.3.2 srcport=17181
srcintf="port3" srcintfrole="wan" dstip=10.0.3.7 dstport=443 dstintf="port2" dstintfrole="dmz"
srccountry="Reserved" dstcountry="Reserved" sessionid=141539 proto=6 action="client-rst"
policyid=6 policytype="policy" poluuid="2e840d4e-1184-51ec-63b9-9b805a8b7344" policyname="WAN_to_
FAC" service="HTTPS" trandisp="dnat" tranip=10.88.0.7 tranport=443 duration=10 sentbyte=3449
rcvdbyte=4372 sentpkt=13 rcvdpkt=13 appcat="unscanned"
```

<!-- page 1716 -->
Log number ten shows that authentication first passes through the WAN_to_FAC policy. Log numbers two and eight show the traffic allowed through the ZTNA proxy-policy over two successive sessions. Note that they have different destination IP addresses (`dstip`), indicating that ZTNA was performing server load balancing.

Use the following command to show if the FortiGate's WAD process has an active record of the SAML user login:

```
# diagnose wad user list
ID: 8, VDOM: root, IPv4: 10.0.3.2
  user name
              : tsmith
  worker
              : 1
  duration
              : 332
  auth_type
              : Session
  auth_method : SAML
  pol_id
              : 1
  g_id
              : 4
  user_based
              : 0
  expire
              : 390
  LAN:
    bytes_in=29519 bytes_out=629987
  WAN:
    bytes_in=958636 bytes_out=19201
```

### Example 2 - Applying SAML and MFA to a ZTNA TCP forwarding access proxy for RDP connections

In this TCP forwarding access proxy example, RDP connections are allowed to be forwarded to the Windows/EMS server. Traffic to TCP/3389 is allowed through the ZTNA proxy.

**To configure the ZTNA server for TCP forwarding on TCP/3389:**

**1.** Create a firewall address for the Windows/EMS server: **a.** Go to *Policy & Objects > Addresses* and select *Address*. **b.** Click *Create new*. **c.** Configure the following:

<!-- page 1717 -->

| **Name** | winserver |
|---|---|
| **Interface** | any |
| **Type** | Subnet |
| **IP/Netmask** | 10.88.0.1/32 |

**d.** Click *OK*. **2.** Go to *Policy & Objects > ZTNA* and select the *ZTNA Server* tab. **3.** Edit the ZTNA-access server. **4.** In the *Service/server mapping* table, click *Create New*: **a.** Set *Service* to *TCP Forwarding*. **b.** In the *Server* section, set *Address* to *winserver*. **c.** Set *Ports* to *3389*. **d.** Click *OK*. **5.** Click *OK*.

**Testing and verification:**

On the remote endpoint, manually configure a ZTNA destination to forward RDP traffic to the ZTNA application gateway. The rules can also be pushed from the EMS server; for details see Provisioning ZTNA TCP forwarding rules via EMS.

Configure the ZTNA Destination:

**1.** On the remote Windows computer, open FortiClient. **2.** Register to the EMS server. **3.** On the *ZTNA Destination* tab, click *Add Destination* to add a TCP forwarding rule. **4.** Configure the following:

| **Rule Name** | RDP-server |
|---|---|
| **Destination Host** | 10.88.0.1:3389 |
| **Proxy Gateway** | 10.0.3.10:9443 |
| **Mode** | Transparent |
| **Encryption** | Disabled *Encryption* can be enabled or disabled. When it is disabled, the client to access proxy connection is not encrypted in HTTPS. Because RDP is encrypted by default, disabling *Encryption* does not reduce security. |

**5.** Click *Create*.

Connect over RDP:

**1.** On the remote PC, open a new RDP connection. **2.** Enter the IP address 10.88.0.1. By default, RDP session use port 3389. When the connection to the ZTNA application gateway is established, FortiGate will redirect the SAML login request to the FortiAuthenticator IdP. A FortiClient prompt will open with the FortiAuthenticator login screen.

<!-- page 1718 -->

**3.** Enter the username and password then click *Login*. **4.** A second prompt opens asking for the *Token Code*. Enter the code from your FortiToken app, then click *Verify*. **5.** FortiAuthenticator verifies the token code, determines if the login is successful, then sends the SAML assertion back to the client. **6.** The client redirects the response back to the FortiGate SP. **7.** If the log in was successful, the user can now log on to the RDP session.

**Logs and debugs:**

On the FortiGate, a successful connection can be seen in *Log & Report > Forward Traffic log*, or by using the CLI:

```
# execute log filter category 0
# execute log filter field srcip 10.0.3.2
# execute log display
...
8: date=2023-05-09 time=01:14:34 eventtime=1683620074907124357 tz="-0700" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=17556
srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.88.0.1
dstport=3389 dstintf="port2" dstintfrole="dmz" sessionid=142359 service="RDP" proxyapptype="http"
proto=6 action="accept" policyid=1 policytype="proxy-policy" poluuid="08a04362-ee38-51ed-77fa-
737e2656f04a" policyname="ZTNA-Rule" duration=85 user="tsmith" group="ztna-saml-users" gatewayid=3
vip="ZTNA-access" accessproxy="ZTNA-access" clientdevicemanageable="manageable" wanin=0 rcvdbyte=0
wanout=0 lanin=3639 sentbyte=3639 lanout=3797 appcat="unscanned"
9: date=2023-05-09 time=01:14:16 eventtime=1683620056835075857 tz="-0700" logid="0000000013"
type="traffic" subtype="forward" level="notice" vd="root" srcip=10.0.3.2 srcport=17571
srcintf="port3" srcintfrole="wan" dstip=10.0.3.7 dstport=443 dstintf="port2" dstintfrole="dmz"
srccountry="Reserved" dstcountry="Reserved" sessionid=142389 proto=6 action="client-rst"
policyid=6 policytype="policy" poluuid="2e840d4e-1184-51ec-63b9-9b805a8b7344" policyname="WAN_to_
FAC" service="HTTPS" trandisp="dnat" tranip=10.88.0.7 tranport=443 duration=10 sentbyte=3368
rcvdbyte=4376 sentpkt=13 rcvdpkt=13 appcat="unscanned"
```

Use the following command to show if the FortiGate's WAD process has an active record of the SAML user login:

```
# diagnose wad user list
ID: 9, VDOM: root, IPv4: 10.0.3.2
  user name
              : tsmith
  worker
              : 1
  duration
              : 164
  auth_type
              : Session
  auth_method : SAML
  pol_id
              : 1
  g_id
              : 4
  user_based
              : 0
  expire
              : no
  LAN:
    bytes_in=80950 bytes_out=233010
  WAN:
    bytes_in=219973 bytes_out=58315
```

<!-- page 1719 -->
### Example 3 - Applying SAML and MFA to a ZTNA SSH access proxy

In this SSH access proxy example, SSH connections can be forwarded to the FortiAnalyzer (10.88.0.2).

**To configure the ZTNA server for SSH access proxy:**

**1.** Create a firewall address for the web server: **a.** Go to *Policy & Objects > Addresses* and select *Address*. **b.** Click *Create new*. **c.** Configure the following:

| **Name** | FAZ |
|---|---|
| **Interface** | any |
| **Type** | Subnet |
| **IP/Netmask** | 10.88.0.2/32 |

**d.** Click *OK*. **2.** Go to *Policy & Objects > ZTNA* and select the *ZTNA Server* tab. **3.** Edit the ZTNA-access server. **4.** In the *Service/server mapping* table, edit the *TCP Forwarding* entry: **a.** In the *Servers* table click *Create New*: **i.** Set *Address* to *FAZ*. **ii.** Set *Ports* to *22*. **iii.** Optionally, enable *Additional SSH Options* to configure other SSH options as needed. **iv.** Click *OK*. **b.** Click *OK*. **5.** Click *OK*.

**Testing and verification:**

On the remote endpoint, manually configure ZTNA destination to forward SSH traffic to the ZTNA access proxy. The destination can also be pushed from the EMS server; for details see Provisioning ZTNA TCP forwarding rules via EMS.

Configure the ZTNA Destination:

**1.** On the remote Windows computer, open FortiClient. **2.** Register to the EMS server. **3.** On the *ZTNA Destination* tab, click *Add Destination* to add a TCP forwarding rule. **4.** Configure the following:

| **Rule Name** | SSH-FAZ |
|---|---|
| **Destination Host** | 10.88.0.2:22 |
| **Proxy Gateway** | 10.0.3.10:9443 |
| **Mode** | Transparent |
| **Encryption** | Disabled |

<!-- page 1720 -->

**5.** Click *Create*.

Connect over SSH:

**1.** On the remote PC, open a new SSH connection. **2.** Enter the host admin@10.88.0.2 on port 22. When the connection to the ZTNA application is established, FortiGate will redirect the SAML login request to the FortiAuthenticator IdP. A FortiClient prompt will open with the FortiAuthenticator login screen. **3.** Enter the username and password then click *Login*. **4.** A second prompt opens asking for the *Token Code*. Enter the code from your FortiToken app, then click *Verify*. **5.** FortiAuthenticator verifies the token code, determines if the login is successful, then sends the SAML assertion back to the client. **6.** The client redirects the response back to the FortiGate SP. **7.** If the log in was successful, the user can now log on to the SSH session.

**Logs and debugs:**

On the FortiGate, a successful connection can be seen in *Log & Report > Forward Traffic log*, or by using the CLI:

```
# execute log filter category 0
# execute log filter field srcip 10.0.3.2
# execute log display
...
5: date=2023-05-09 time=10:06:04 eventtime=1683651963820802005 tz="-0700" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=22536
srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.88.0.2
dstport=22 dstintf="port2" dstintfrole="dmz" sessionid=151696 service="SSH" proxyapptype="http"
proto=6 action="accept" policyid=1 policytype="proxy-policy" policyname="ZTNA-Rule" duration=9
user="tsmith" group="ztna-saml-users" gatewayid=3 vip="ZTNA-access" accessproxy="ZTNA-access"
clientdevicemanageable="manageable" wanin=2981 rcvdbyte=2981 wanout=2753 lanin=4663 sentbyte=4663
lanout=5247 appcat="unscanned"
```

Use the following command to show if the FortiGate's WAD process has an active record of the SAML user login:

```
# diagnose wad user list
ID: 10, VDOM: root, IPv4: 10.0.3.2
  user name
              : tsmith
  worker
              : 1
  duration
              : 387
  auth_type
              : Session
  auth_method : SAML
  pol_id
              : 1
  g_id
              : 4
  user_based
              : 0
  expire
              : no
  LAN:
    bytes_in=23261 bytes_out=14024
  WAN:
    bytes_in=3242 bytes_out=2541
```

<!-- page 1721 -->
## Secure LDAP connection from FortiAuthenticator with zero trust tunnel example

When an on-premise Active Directory or LDAP server must be accessed remotely, a secure connection is important. LDAP without security should not be exposed on the internet, as user information and passwords are transferred in plain text.

This example describes how to configure a secure LDAP connection from a remote FortiAuthenticator to an on-premise AD server.

The on-premise FortiGate acts as a ZTNA application gateway to allow the FortiAuthenticator access to the AD using a TCP forwarding access proxy. Traditionally, this requires endpoints to have FortiClient installed with ZTNA destinations configured in order to connect and authenticate with a client certificate. In this scenario, the FortiAuthenticator will operate a local certificate authority, which generates a client certificate for the connection. The local root CA certificate is exported and installed on the FortiGate in order to authenticate and trust the client connection. This replaces the need for a FortiClient EMS server to manage the client certificate and act as the certificate authority.

For detailed configuration steps, see Setting up a zero trust tunnel on the FortiAuthenticator page.

## ZTNA IP MAC based access control example

In this example, firewall policies are configured that use security posture tags to control access between on-net devices and an internal web server. This mode does not require the use of the access proxy, and only uses security posture tags for access control. Traffic is passed when the FortiClient endpoint meets two conditions.

**1.** It is tagged with the *Domain-Users* security posture tag, identifying the device as logged on to the Domain. **2.** It has the *High* importance classification tag indicating the device is High importance and low risk.

Traffic is denied when the FortiClient endpoint is tagged with *Malicious-File-Detected*.

<!-- page 1722 -->

This example assumes that the FortiGate EMS fabric connector is already successfully connected.

This feature is not supported on FortiGate models with 2 GB RAM or less. See Proxy-related features not supported on FortiGate 2 GB RAM models on page 114 for more information.

To configure ZTNA in the GUI, go to *System > Feature Visibility* and enable *Zero Trust* *Network Access*.

**To configure Zero Trust tagging rules on the FortiClient EMS:**

**1.** Log in to the FortiClient EMS. **2.** Go to *Zero Trust Tags > Zero Trust Tagging Rules*, and click *Add*. **3.** In the *Name* field, enter *Malicious-File-Detected*. **4.** In the *Tag Endpoint As* dropdown list, select *Malicious-File-Detected*. **5.** Click *Add Rule* then configure the rule: **a.** For *OS*, select *Windows*. **b.** From the *Rule Type* dropdown list, select *File* and click the + button. **c.** Enter a file name, such as *C:\virus.txt*. **d.** Click *Save*.

**6.** Click *Save*. **7.** Click *Add* again to add another rule. **8.** In the *Name* field, enter *Domain-Users*. **9.** In the *Tag Endpoint As* dropdown list, enter *Domain-Users* and press `Enter`. **10.** Click *Add Rule*, then configure the rule: **a.** For *OS*, select *Windows*. **b.** From the *Rule Type* dropdown list, select *User in AD Group*.

<!-- page 1723 -->

**c.** For *AD Group*, select the *Domain-Users* AD group. **d.** Click *Save*.

**To configure a classification tag on the FortiClient EMS:**

**1.** Go to *Endpoint > All Endpoints*. **2.** Select the WIN10-01 computer that will be granted access. This computer should be already registered to FortiClient EMS. **3.** In the *Summary* tab, under *Classification Tags*, click *Add* and then set to High Importance.

**4.** Go to *Administration > Fabric Devices*. **5.** Select the connecting FortiGate, then click *Edit*. **6.** Under *Tag Types Being Shared*, add *Classification Tags*. **7.** Click *Save*.

**To configure a firewall policy with IP/MAC based access control to deny traffic in the GUI:**

**1.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **2.** Set *Name* to *block-internal-malicious-access*. **3.** Set *Action* to *DENY*. **4.** Set *Type* to *Standard*. **5.** Set *Incoming Interface* to *port1*. **6.** Set *Outgoing Interface* to *port2*. **7.** Set *Source* to *all*. **8.** Set *Security posture tag* to *EMS1_ZTNA_Malicious-File-Detected*. **9.** Set *Destination* to the address of the Web server. If no address is created, create a new address object for 10.88.0.3/32. **10.** Set *Service* to *ALL*. **11.** Enable *Log Violation Traffic*. **12.** Configuring the remaining settings as needed. **13.** Click *OK*.

**To configure a firewall policy with IP/MAC based access control to allow access in the GUI:**

**1.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **2.** Set *Name* to *allow-internal-access*. **3.** Set *Action* to *ACCEPT*. **4.** Set *Type* to *Standard*.

<!-- page 1724 -->

**5.** Set *Incoming interface* to *port1*. **6.** Set *Outgoing interface* to *port2*. **7.** Set *Source* to *all*. **8.** Set *Security posture tag* to *EMS1_ZTNA_Domain-Users*, and set the *And any of* field to *EMS1_CLASS_High*. The secondary group of tags is used with a logical And operator. The secondary group tags can be same or different types than the primary group. **9.** Set *Destination* to the address of the Web server. **10.** Set *Service* to *ALL*. **11.** Enable *Log allowed traffic* and set it to *All Sessions*. **12.** Configuring the remaining settings as needed. **13.** Click *OK*.

**To configure firewall policies with IP/MAC based access control to block and allow access in the CLI:**

```
config firewall policy
    edit 10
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
    edit 12
        set name "allow-internal-access"
        set srcintf "port1"
        set dstintf "port2"
        set action accept
        set ztna-status enable
        set srcaddr "all"
        set dstaddr "Webserver"
        set ztna-ems-tag "EMS1_ZTNA_Domain-Users"
        set ztna-ems-tag-secondary "EMS1_CLASS_High"
        set schedule "always"
        set service "ALL"
        set logtraffic all
    next
end
```

When multiple tags are selected with `set ztna-ems-tag <tags>`, matching occurs using a logical OR operator. Any single tag that matches will return true. The `set ztna-ems-tag-secondary <tags>` command allows a second group of tags to be specified that is used with a logical And operator. The secondary group tags can be same or different types than the primary group. The `set ztna-tags-match-logic {and | or}` command does not change the logical operator. It is applied by WAD to tags selected for ZTNA proxy-policy.

<!-- page 1725 -->

### Testing the access to the web server from the on-net client endpoint

**Access allowed:**

**1.** On the WIN10-01 PC, open FortiClient. **2.** On the *Zero Trust Telemetry* tab, make sure that you are connected to the EMS server. **3.** Open a browser and enter the address of the server. **4.** The FortiGate matches your security posture by verifying your security posture tags and matching the corresponding `allow-internal-access` firewall policy, and you are allowed access to the web server.

**Access denied:**

**1.** On the WIN10-01 PC, trigger the Zero Trust Tagging Rule by creating the file in C:\virus.txt. **2.** Open a browser and enter the address of the server. **3.** FortiGate checks your security posture. Because EMS has tagged the PC with the *Malicious-File-Detected* tag, it matches the *block-internal-malicious-access* firewall policy. **4.** You are denied access to the web server.

<!-- page 1726 -->

### Logs and debugs

**Access allowed:**

```
# diagnose endpoint ec-shm list
Record 0:
                IP Address = 10.0.1.2
                MAC Address = 02:09:0f:00:01:02
                MAC list =
                VDOM = root (0)
                EMS serial number: FCTEMS8822001975
                EMS tenant id: 00000000000000000000000000000000
                Client cert SN: 2B8D4FF0E71FE7E064288FE1B4F87E25232092D0
                Public IP address: 34.23.223.220
                Quarantined: no
                Online status: online
                Registration status: registered
                On-net status: on-net
                Gateway Interface: port1
                FortiClient version: 7.2.0
                …
                Number of Routes: (1)
                        Gateway Route #0:
                                - IP:10.0.1.2, MAC: 02:09:0f:00:01:02, VPN: no
                                - Interface:port1, VFID:0, SN: FGVM02TM22013111
online records: 1; offline records: 0; quarantined records: 0; out-of-sync records: 0
# diagnose wad dev query-by uid 9A016B5A6E914B42AD4168C066EB04CA FCTEMS8822001975
00000000000000000000000000000000
Attr of type=0, length=83, value(ascii)=9A016B5A6E914B42AD4168C066EB04CA
Attr of type=4, length=0, value(ascii)=
Attr of type=6, length=1, value(ascii)=true
Attr of type=5, length=40, value(ascii)=2B8D4FF0E71FE7E064288FE1B4F87E25232092D0
Attr of type=3, length=66, value(ascii)=ZTNA_Domain-Users_
FCTEMS882200197500000000000000000000000000000000
Attr of type=3, length=68, value(ascii)=ZTNA_Remote-Allowed_
FCTEMS882200197500000000000000000000000000000000
Attr of type=3, length=83, value(ascii)=ZTNA_Group-Membership-Domain-Users_
FCTEMS882200197500000000000000000000000000000000
Attr of type=3, length=59, value(ascii)=CLASS_High_
FCTEMS882200197500000000000000000000000000000000
Attr of type=3, length=61, value(ascii)=CLASS_Remote_
FCTEMS882200197500000000000000000000000000000000
Attr of type=3, length=76, value(ascii)=ZTNA_all_registered_clients_
FCTEMS882200197500000000000000000000000000000000
Response termination due to no more data
# diagnose firewall dynamic list
List all dynamic addresses:
IP dynamic addresses in VDOM root(vfid: 0):
…
CMDB name: EMS1_CLASS_High
TAG name: High
EMS1_CLASS_High: ID(134)
        RANGE(10.0.1.0-10.0.0.255)
        ADDR(10.0.1.2)
Total IP dynamic range blocks: 1.
Total IP dynamic addresses: 0.
...
CMDB name: EMS1_ZTNA_Domain-Users
TAG name: Domain-Users
EMS1_ZTNA_Domain-Users: ID(186)
        RANGE(10.0.1.0-10.0.0.255)
        ADDR(10.0.1.2)
Total IP dynamic range blocks: 1.
Total IP dynamic addresses: 0.
# diagnose test application fcnacd 7
Entry #1:
 - UID: 9A016B5A6E914B42AD4168C066EB04CA
 - EMS Fabric ID: FCTEMS8822001975:00000000000000000000000000000000
 - Sys upd time: 2023-05-11 01:39:29.5936762
 - Tag upd time: 2023-05-11 06:24:59.1435977
lls_idx_mask = 0x00000001
#ID:0
UID:
         9A016B5A6E914B42AD4168C066EB04CA
State:
         sysinfo:1, tag:1, tagsz:1, out-of-sync:0
Owner:
Cert SN: 2B8D4FF0E71FE7E064288FE1B4F87E25232092D0
online:
         Yes
Route IP:10.0.1.2
vfid:
         0
has more:No
Tags:
idx:0, ttdl:1
                name:Domain-Users
idx:1, ttdl:1
                name:Remote-Allowed
idx:2, ttdl:1
                name:Group-Membership-Domain-Users
idx:3, ttdl:2
                name:High
idx:5, ttdl:2
                name:Remote
idx:6, ttdl:1
                name:all_registered_clients
# execute log filter field srcip 10.0.1.2
# execute log display
35: date=2023-05-10 time=23:22:14 eventtime=1683786134265076528 tz="-0700" logid="0000000013"
type="traffic" subtype="forward" level="notice" vd="root" srcip=10.0.1.2 srcport=14358
srcintf="port1" srcintfrole="undefined" dstip=10.88.0.3 dstport=9443 dstintf="port2"
dstintfrole="dmz" srcuuid="b458a65a-f759-51ea-d7df-ef2e750026d1" dstuuid="592dfb72-0775-51ec-aa79-
94bd9894388c" srccountry="Reserved" dstcountry="Reserved" sessionid=177080 proto=6 action="server-
rst" policyid=12 policytype="policy" poluuid="aae1d38a-efc2-51ed-e820-ff7964c9bdeb"
policyname="allow-internal-access" service="tcp/9443" trandisp="noop" duration=130 sentbyte=2821
rcvdbyte=310602 sentpkt=31 rcvdpkt=222 appcat="unscanned" sentdelta=0 rcvddelta=40
```

<!-- page 1728 -->
**Access denied:**

```
# diagnose wad dev query-by uid 9A016B5A6E914B42AD4168C066EB04CA FCTEMS8822001975
00000000000000000000000000000000
Attr of type=0, length=83, value(ascii)=9A016B5A6E914B42AD4168C066EB04CA
Attr of type=4, length=0, value(ascii)=
Attr of type=6, length=1, value(ascii)=true
Attr of type=5, length=40, value(ascii)=2B8D4FF0E71FE7E064288FE1B4F87E25232092D0
Attr of type=3, length=66, value(ascii)=ZTNA_Domain-Users_
FCTEMS882200197500000000000000000000000000000000
Attr of type=3, length=68, value(ascii)=ZTNA_Remote-Allowed_
FCTEMS882200197500000000000000000000000000000000
Attr of type=3, length=83, value(ascii)=ZTNA_Group-Membership-Domain-Users_
FCTEMS882200197500000000000000000000000000000000
Attr of type=3, length=59, value(ascii)=CLASS_High_
FCTEMS882200197500000000000000000000000000000000
Attr of type=3, length=77, value(ascii)=ZTNA_Malicious-File-Detected_
FCTEMS882200197500000000000000000000000000000000
Attr of type=3, length=61, value(ascii)=CLASS_Remote_
FCTEMS882200197500000000000000000000000000000000
Attr of type=3, length=76, value(ascii)=ZTNA_all_registered_clients_
FCTEMS882200197500000000000000000000000000000000
# diagnose firewall dynamic list
 List all dynamic addresses:
 …
CMDB name: EMS1_ZTNA_Malicious-File-Detected
TAG name: Malicious-File-Detected
EMS1_ZTNA_Malicious-File-Detected: ID(205)
        RANGE(10.0.1.0-10.0.0.255)
        ADDR(10.0.1.2)
Total IP dynamic range blocks: 1.
Total IP dynamic addresses: 0.
# diagnose test application fcnacd 7
Entry #1:
…
State:
         sysinfo:1, tag:1, tagsz:1, out-of-sync:0
Owner:
Cert SN: 2B8D4FF0E71FE7E064288FE1B4F87E25232092D0
online:
         Yes
Route IP:10.0.1.2
vfid:
         0
has more:No
Tags:
idx:0, ttdl:1
                name:Domain-Users
idx:1, ttdl:1
                name:Remote-Allowed
idx:2, ttdl:1
                name:Group-Membership-Domain-Users
idx:3, ttdl:2
                name:High
idx:4, ttdl:1
                name:Malicious-File-Detected
idx:5, ttdl:2
                name:Remote
idx:6, ttdl:1
                name:all_registered_clients
# execute log filter field srcip 10.0.1.2
# execute log display
1: date=2023-05-10 time=23:37:02 eventtime=1683787022146761572 tz="-0700" logid="0000000013"
type="traffic" subtype="forward" level="notice" vd="root" srcip=10.0.1.2 srcport=14609
srcintf="port1" srcintfrole="undefined" dstip=10.88.0.3 dstport=9443 dstintf="port2"
dstintfrole="dmz" srcuuid="b458a65a-f759-51ea-d7df-ef2e750026d1" dstuuid="592dfb72-0775-51ec-aa79-
94bd9894388c" srccountry="Reserved" dstcountry="Reserved" sessionid=177409 proto=6 action="deny"
policyid=10 policytype="policy" poluuid="92938512-ef9a-51ed-6a39-bafb9147e9aa" policyname="block-
internal-malicious-access" service="tcp/9443" trandisp="noop" duration=0 sentbyte=0 rcvdbyte=0
sentpkt=0 rcvdpkt=0 appcat="unscanned" crscore=30 craction=131072 crlevel="high"
```

<!-- page 1729 -->
## ZTNA IPv6 examples

IPv6 can be configured in ZTNA in several scenarios:

- IPv6 Client — IPv6 Access Proxy — IPv6 Server

- IPv6 Client — IPv6 Access Proxy — IPv4 Server

- IPv4 Client — IPv4 Access Proxy — IPv6 Server

These examples show the basic configuration for each scenario. It is assumed that the EMS fabric connector is already successfully connected.

<!-- page 1730 -->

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
        set host "qa6.test.com"
    next
end
```

The client uses this address to connect to the access proxy. **3.** Configure an IPv6 access proxy and IPv6 api-gateway, apply the VIP6 and virtual host to it, and assign an IPv6 address to the realserver:

```
config firewall access-proxy6
    edit "zs6"
        set vip "zv6"
        config api-gateway6
            edit 1
                set virtual-host "vhost_ipv6"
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

**4.** Apply the IPv6 access proxy to a proxy policy:

```
config firewall proxy-policy
    edit 1
        set name "ztna_rule"
        set proxy access-proxy
        set access-proxy6 "zs6"
        set srcintf "port2"
        set action accept
        set schedule "always"
        set logtraffic all
        set srcaddr6 "all"
        set dstaddr6 "all"
        set utm-status enable
        set ssl-ssh-profile "custom-deep-inspection"
        set webfilter-profile "monitor-all"
    next
end
```

<!-- page 1731 -->
**5.** Apply the IPv6 VIP to a firewall policy:

```
config firewall policy
    edit 4
        set name "ZTNA"
        set srcintf "port2"
        set dstintf "any"
        set action accept
        set srcaddr6 "all"
        set dstaddr6 "zv6"
        set schedule "always"
        set service "ALL"
        set inspection-mode proxy
        set logtraffic all
        set nat enable
    next
end
```

**To test the configuration:**

**1.** On an IPv6 client, ensure that the address qa6.test.com resolves to the IPv6 VIP address of 2000:172:18:62::66. **2.** In a browser, connect to https://qa6.test.com:6443. **3.** After device certificate verification, the browser will open up the webpage on the IPv6 real server. **4.** In the Forward Traffic Log, the following log is available:

```
3: date=2021-06-25 time=13:38:18 eventtime=1624653498459580215 tz="-0700" logid="0000000024"
type="traffic" subtype="forward" level="notice" vd="root" srcip=2000:10:1:100::214
srcport=55957 srcintf="port2" srcintfrole="undefined" dstcountry="Reserved"
srccountry="Reserved" dstip=2000:172:16:200::209 dstport=443 dstintf="root"
dstintfrole="undefined" sessionid=92406 service="HTTPS" proto=6 action="accept" policyid=1
policytype="proxy-policy" poluuid="7afdac8c-d5db-51eb-dfc6-67bb86e4bdcf" policyname="ztna_
rule" duration=5 wanin=2031 rcvdbyte=2031 wanout=1332 lanin=1247 sentbyte=1247 lanout=950
appcat="unscanned" utmaction="allow" countweb=1 utmref=65445-0
```

<!-- page 1732 -->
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
        set host "qa6.test.com"
    next
end
```

The client uses this address to connect to the access proxy. **3.** Configure an IPv6 access proxy and IPv6 api-gateway, apply the VIP6 and virtual host to it, and assign an IPv4 address to the realserver:

```
config firewall access-proxy6
    edit "zs6"
        set vip "zv6"
        config api-gateway6
            edit 1
                set virtual-host "vhost_ipv6"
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

**4.** Apply the IPv6 access proxy to a proxy policy:

```
config firewall proxy-policy
    edit 1
        set name "ztna_rule"
        set proxy access-proxy
        set access-proxy6 "zs6"
        set srcintf "port2"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set logtraffic all
        set srcaddr6 "all"
        set dstaddr6 "all"
        set utm-status enable
        set ssl-ssh-profile "custom-deep-inspection"
        set webfilter-profile "monitor-all"
    next
end
```

<!-- page 1733 -->
**5.** Apply the IPv6 VIP to a firewall policy:

```
config firewall policy
    edit 4
        set name "ZTNA"
        set srcintf "port2"
        set dstintf "any"
        set action accept
        set srcaddr6 "all"
        set dstaddr6 "zv6"
        set schedule "always"
        set service "ALL"
        set inspection-mode proxy
        set logtraffic all
        set nat enable
    next
end
```

**To test the configuration:**

**1.** On an IPv6 client, ensure that the address qa6.test.com resolves to the IPv6 VIP address of 2000:172:18:62::66. **2.** In a browser, connect to https://qa6.test.com:6443. **3.** After device certificate verification, the browser will open up the webpage on the IPv4 real server. **4.** In the Forward Traffic Log, the following log is available:

```
2: date=2021-06-25 time=13:46:54 eventtime=1624654014129553521 tz="-0700" logid="0000000024"
type="traffic" subtype="forward" level="notice" vd="root" srcip=2000:10:1:100::214
srcport=60530 srcintf="port2" srcintfrole="undefined" dstcountry="Reserved"
srccountry="Reserved" dstip=172.16.200.209 dstport=443 dstintf="root" dstintfrole="undefined"
sessionid=219 service="HTTPS" proto=6 action="accept" policyid=1 policytype="proxy-policy"
poluuid="7afdac8c-d5db-51eb-dfc6-67bb86e4bdcf" policyname="ztna_rule" duration=5 wanin=2028
rcvdbyte=2028 wanout=1321 lanin=1236 sentbyte=1236 lanout=947 appcat="unscanned"
utmaction="allow" countweb=1 utmref=65443-14
```

<!-- page 1734 -->
### Example 3: IPv4 Client — IPv4 Access Proxy — IPv6 Server

**To configure the FortiGate:**

**1.** Configure the IPv4 access proxy VIP:

```
config firewall vip
    edit "zv4"
        set type access-proxy
        set extip 172.18.62.66
        set extintf “any”
        set server-type https
        set extport 4443
        set ssl-certificate "cert"
    next
end
```

**2.** Configure a virtual host:

```
config firewall access-proxy-virtual-host
    edit "vhost_ipv4"
        set ssl-certificate "cert"
        set host "qa.test.com"
    next
end
```

The client uses this address to connect to the access proxy. **3.** Configure an IPv4 access proxy and IPv6 api-gateway, apply the VIP and virtual host to it, and assign an IPv6 address to the realserver:

```
config firewall access-proxy
    edit "zs4"
        set vip "zv4"
        config api-gateway6
            edit 1
                set virtual-host "vhost_ipv4"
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

**4.** Apply the IPv4 access proxy to a proxy policy:

```
config firewall proxy-policy
    edit 1
        set name "ztna_rule"
        set proxy access-proxy
        set access-proxy "zs4"
        set srcintf "port2"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set logtraffic all
        set srcaddr6 "all"
        set dstaddr6 "all"
        set utm-status enable
        set ssl-ssh-profile "custom-deep-inspection"
        set webfilter-profile "monitor-all"
    next
end
```

<!-- page 1735 -->
**5.** Apply the IPv4 VIP to a firewall policy:

```
config firewall policy
    edit 4
        set name "ZTNA"
        set srcintf "port2"
        set dstintf "any"
        set action accept
        set srcaddr "all"
        set dstaddr "zv4"
        set schedule "always"
        set service "ALL"
        set inspection-mode proxy
        set logtraffic all
        set nat enable
    next
end
```

**To test the configuration:**

**1.** On an IPv4 client, ensure that the address qa6.test.com resolves to the IPv4 VIP address of 172.18.62.66. **2.** In a browser, connect to https://qa6.test.com:6443. **3.** After device certificate verification, the browser will open up the webpage on the IPv6 real server. **4.** In the Forward Traffic Log, the following log is available:

```
1: date=2021-06-25 time=13:52:30 eventtime=1624654350689576485 tz="-0700" logid="0000000024"
type="traffic" subtype="forward" level="notice" vd="root" srcip=10.1.100.206 srcport=53492
srcintf="port2" srcintfrole="undefined" dstcountry="Reserved" srccountry="Reserved"
dstip=2000:172:16:200::209 dstport=443 dstintf="root" dstintfrole="undefined" sessionid=726
service="HTTPS" proto=6 action="accept" policyid=1 policytype="proxy-policy"
poluuid="7afdac8c-d5db-51eb-dfc6-67bb86e4bdcf" policyname="ztna_rule" duration=0 wanin=1901
rcvdbyte=1901 wanout=736 lanin=569 sentbyte=569 lanout=3040 appcat="unscanned"
utmaction="allow" countweb=1 utmref=65443-28
```

<!-- page 1736 -->
## ZTNA Zero Trust application gateway example

The Zero Trust application gateway (ZTAG) for SaaS applications delivers Zero Trust Network Access (ZTNA) to companies that deploy SaaS applications and services in the cloud. A Zero Trust application gateway is deployed in the cloud, protecting resources on the private subnets by enforcing security and access control.

A Zero Trust application gateway can be deployed directly on AWS, Azure, and VMware. The deployment template can configure the necessary ZTNA settings to get the ZTNA configurations started.

## ZTNA SaaS application access control with Inline CASB

The FortiGate ZTNA application gateway can be configured to act as an inline cloud access security broker (CASB) by providing access control to software-as-a-service (SaaS) traffic using ZTNA access control rules and an inline CASB profile. A CASB sits between users and their cloud service to enforce security policies as they access cloud-based resources.

The following components are required to use the ZTNA inline CASB feature:

- The FortiGuard Inline CASB Database (ICDB) used by the FortiGate and FortiClient EMS. This database includes all FQDNs related to specific SaaS applications and corresponding FortiGuard packages for FortiOS and FortiClient.

- A FortiGate ZTNA TCP forwarding access proxy configuration that specifies SaaS application destinations using application names defined in the ICDB.

- ZTNA connection rules for SaaS traffic that are provisioned using FortiClient EMS (version 7.2.2 and later).

- FortiClient (version 7.2.0 and later) installed on the user's machine to receive the ZTNA connection rules for SaaS traffic from FortiClient EMS.

### Syntax

Users can configure the ZTNA application gateway using the SaaS proxy access type and conveniently specify SaaS application destinations by application name or by application group name without needing to manually search for and enter FQDNs specific to each SaaS application. This can be configured in the GUI or in the CLI.

<!-- page 1737 -->

**To configure a ZTNA service/server mapping to use SaaS from the GUI:**

**To configure a ZTNA application gateway to use SaaS from the CLI:**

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

### Example

In this example, the FortiGate is configured as a ZTNA application gateway with a VIP of 10.0.3.15 and uses the SaaS access proxy type. SaaS application Gmail is allowed, but the action of uploading an attachment on Gmail is blocked.

<!-- page 1738 -->

**To configure the ZTNA server object from in the GUI:**

**1.** Go to *Policy & Objects > ZTNA*. **2.** Under *ZTNA Server*, click *Create new*. **3.** Input the following:

| Name | *ZTNA-SaaS-Access* |
|---|---|
| Interface | *Any* |
| IP Address | *10.0.3.15* |
| Port | *443* |
| Default Certificate | <choose a default certificate> |

**4.** Under *Service/server mapping*, click *Create new*.

<!-- page 1739 -->

**a.** Change the Service to *SaaS (CASB)*. **b.** Pick your Application(s). In this case, we will use the *gmail* application.

**c.** Click *OK*. **5.** Click *OK*.

**To configure the Inline CASB profile from the GUI:**

**1.** Go to *System > Feature Visibility*. **2.** Under *Security Features*, enable *Inline-CASB*. **3.** Go to *Security Profiles > Inline-CASB* and click *Create new*. **4.** Name the new profile *Gmail-CASB*. **5.** Under *SaaS Applications*, click *Create new*. **6.** In *Select application* – select *Gmail*. **7.** Click Next **8.** In *Choose CASB control* – block uploading file by:

<!-- page 1740 -->

**a.** Under *Privilege Control*, select *upload-file*, and *Set Action to Block*. **b.** Click *OK*.

**9.** Click *OK*.

**To configure the ZTNA policy from the GUI:**

**1.** Go to *Policy & Objects > Firewall Policy*. **2.** Click *Create new*. **3.** Enter the following:

| Name | *ZTNA-SaaS-Access* |
|---|---|
| Type | *ZTNA* |
| Incoming Interface | *WAN (port3)* |
| Source | *All* |
| User/group | <include, if needed> |
| Security posture tag | <include, if needed> |
| ZTNA server | *ZTNA-SaaS-Access* |
| Inspection mode | *Proxy-based* |
| Inline-CASB | *Enabled* (Select *Gmail-CASB*) |
| SSL inspection | *custom-deep-inspection* |
| Log allowed traffic | *Enabled* (All sessions) |

**4.** Click *OK*. **5.** Click *OK* to confirm the use of full SSL Inspection. Ensure that your clients trust the CA that is used in the SSL Inspection profile.

Optionally, if user authentication is configured, the ZTNA rule (`set users` or `set groups`), configure the authentication scheme and rule (see Applying user authentication in the ZTNA Deployment guide).

<!-- page 1741 -->

Before connecting, the users must have corresponding ZTNA Destinations in FortiClient. In FortiClient EMS, configure SaaS applications in *Endpoint Profiles > ZTNA Destinations* and push application destinations to FortiClient.

**To configure the FortiClient EMS:**

**1.** On FortiClient EMS, go to *Endpoint Profiles > ZTNA Destinations*. **2.** Edit the *Default* profile. **3.** Besides *Name*, click *Advanced*. **4.** Click the eye icon beside *ZTNA Destination Profile* to enable this profile to be viewed on the FortiClient. **5.** Under *Destinations*, click *Add* . The *Add New Gateway* dialog is displayed. **6.** In *Proxy Gateway*, enter the following:

| **Enter the gateway proxy** **address** | 10.0.3.15:443 |
|---|---|
| **Select browser user-agent** **for SAML login** | Use FortiClient embedded browser |
| **Alias** | gmail |

**7.** Click *Next*. **8.** In *Private Applications*, click *Next*. **9.** In *SaaS Applications*, expand *Google* and then select *gmail*.

**10.** Click *Finish*. **11.** Click *Save*. The FortiClient endpoints will synchronize the destination from EMS.

<!-- page 1742 -->

### Testing and results

Once connected, the FortiClient retrieves the list of hosted ZTNA services, including the SaaS service, and adds corresponding ZTNA connection rules for the configured SaaS applications.

Connect to Gmail from a browser. The traffic is allowed.

After closing the session, the corresponding traffic logs can be viewed from the FortiGate GUI or from the CLI.

```
# execute log filter field subtype ztna
# exec log display
61 logs found.
10 logs returned.
1: date=2024-07-17 time=16:10:04 eventtime=1721257803289978959 tz="-0700" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=8726 srcintf="port3"
srcintfrole="wan" dstcountry="United States" srccountry="Reserved" dstip=172.217.14.238
dstport=443 dstintf="port3" dstintfrole="wan" sessionid=6589 srcuuid="b458a65a-f759-51ea-d7df-
ef2e750026d1" service="HTTPS" proxyapptype="http" proto=6 action="accept" policyid=17
policytype="policy" poluuid="a9c0d3a6-4490-51ef-e074-b05fba951bc7" policyname="ZTNA-SaaS-Access"
duration=0 gatewayid=1 vip="ZTNA-SaaS-Access" accessproxy="ZTNA-SaaS-Access"
clientdevicemanageable="manageable" saasname="gmail" clientcert="yes" wanin=0 rcvdbyte=0
wanout=556 lanin=4261 sentbyte=4261 lanout=3125 appcat="unscanned"
```

Connect to Gmail from a browser again. This time, compose an email and attach a file. This action will be blocked.

After closing the session, the corresponding *UTM > CASB* logs can be viewed from the FortiGate GUI or from the CLI.

```
# exec log filter reset
# exec log filter category utm-casb
# exec log display
1 logs found.
1 logs returned.
1: date=2024-07-17 time=16:15:24 eventtime=1721258124179495732 tz="-0700" logid="2500010000"
type="utm" subtype="casb" eventtype="casb" level="warning" vd="root" policyid=17
poluuid="a9c0d3a6-4490-51ef-e074-b05fba951bc7" policytype="policy" sessionid=6634 srcip=10.0.3.2
dstip=142.250.217.69 srcport=8770 dstport=443 srcintf="port3" srcintfrole="wan" srcuuid="b458a65a-
f759-51ea-d7df-ef2e750026d1" dstintf="port3" dstintfrole="wan" proto=6
url="https://mail.google.com/_/upload?authuser=0&dcp=asu-n" action="block" profile="Gmail-CASB"
saasapp="google-gmail" useractivity="google-gmail-upload-file" activitycategory="activity-control"
msg="CASB access was blocked because it contained banned activity."
```

<!-- page 1743 -->
## ZTNA application gateway with KDC to access shared drives

Fortinet technical support cannot troubleshoot third-party applications involved in this solution.

Kerberos Key Distribution Center (KDC) proxy protocol can be used to remotely authenticate domain users and issue Kerberos tickets. A remote user can use the same Kerberos ticket to authenticate when remotely accessing shared drives through ZTNA application gateway.

The following options are available when setting up ZTNA application gateway on TCP 445 for remote access to mapped drives:

- Create the mapped drive using the server’s IP address, which uses Windows NT LAN Manager (NTLM) to authenticate users.

- Create the mapped drive using the server’s FQDN (or DNS name), which requires Kerberos authentication.

The preferred way to create mapped drives is using the server’s DNS name. KDC proxy protocol can be a reliable way to initiate Kerberos authentication for remote users to seamlessly access mapped drives and requires the following steps:

**1.** Set up the KDC proxy service on a server. **2.** Set up the ZTNA application gateway for mapped drives.

The KDC Proxy only works for domain-joined workstations.

<!-- page 1744 -->

### Setting up the KDC proxy service

The following steps are required to set up the KDC proxy service on a server:

**1.** Deploy a server that is joined to the domain and create a trusted certificate. **2.** Configure the KDC proxy service on the server. **3.** Configure clients to use the KDC proxy. **4.** If client machines cannot retrieve group policy updates, configure registry keys on the clients.

### Deploying a server and creating a certificate

Deploy a server that is joined to the domain. At a minimum, the server must have a public network interface with a domain name pointed to it. Clients will connect to the server over the internet. For networking, you can forward port 443 if necessary.

Create a trusted certificate for the public domain name of the proxy endpoint:

- Domain: fortitest.net

- KDC proxy: kdcproxy.fortitest.net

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

<!-- page 1745 -->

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

<!-- page 1746 -->
### Setting up the ZTNA application gateway for mapped drives

The following steps are required to set up ZTNA application gateway for mapped drives on the FortiGate:

**1.** Configure FortiClient to have the ZTNA destination rule. **2.** Configure a ZTNA server and proxy policy on FortiGate.

### Configuring a ZTNA destination rule on FortiClient

The ZTNA destination rule can be configured by using FortiClient EMS or by manually configuring FortiClient. The destination host matches the server’s FQDN on port 445, and the proxy gateway should be the FortiGate WAN port on the chosen external port.

Another rule is required for the KDC proxy communication with the destination host defined as the FQDN of the KDC proxy server and port 443.

The map network drive configuration should be the last step after configuring the FortiGate. The following example shows the mapped drive:

The following example shows a ZTNA destination configured in FortiClient with the *Proxy Gateway*:

<!-- page 1747 -->

The following example shows the registry settings:

### Configuring FortiGate

A ZTNA server and a proxy policy are required to verify and forward the incoming requests on port 10445 to the file server on port 445 as well as to the KDC proxy server on port 443.

**To configure the ZTNA server:**

**1.** Go to *Policy & Objects > ZTNA* and navigate to the *ZTNA Server* tab. **2.** Click *Create new*. **3.** Set the *Name* to *Mapped Drive Using KDC*. **4.** Set the *Interface* to *FGT-WAN (port1)*. **5.** Set the *IP address* to *172.31.200.180*. **6.** Set the *Port* to *10445*. **7.** Set the *Default certificate* to *FGT_Web*.

<!-- page 1748 -->

**8.** Click *Create new* for *Service/server mapping*. **9.** Configure the first real server: **a.** Set the *Service* to *TCP Forwarding*. **b.** Set the *Virtual Host* to *Any Host*. **c.** Set the *Address* to *File-Server*. **d.** Set the *Ports* to *445*. **e.** Click *OK*. **10.** Configure the second real server in the CLI:

```
config firewall access-proxy
    edit "Mapped Drive Using KDC"
        config api-gateway
            edit 1
                config realservers
                    edit 2
                        set address "KDC_Proxy_Server"
                        set mappedport 443
                    next
                end
            next
        end
    next
end
```

**11.** Click *OK*.

The following example shows the ZTNA server:

**To configure the proxy policy:**

**1.** Go to *Policy & Objects > Proxy Policy*. **2.** Click *Create new*. **3.** Configure the following:

| **Name** | Mapped Drive Using KDC |
|---|---|

<!-- page 1749 -->

| **Type** | ZTNA |
|---|---|
| **Incoming Interface** | FGT-WAN (port1) |
| **Source** | all |
| **Security Posture Tag** | Any |
| **Destination** | FileServer KDC_Proxy_Server |
| **ZTNA Server** | Mapped Drive Using KDC |
| **Schedule** | always |
| **Action** | Accept |
| **Log Allowed Traffic** | Enabled All Sessions |
| **Enable this policy** | Enabled |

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

<!-- page 1750 -->
When a client fails a ZTNA check with the virtual host, the replacement message is displayed.

### Example

In this example, a ZTNA virtual host named *server1.ztna.local* is mapped to a replacement message group named *test-vhost*, and the group includes a customized *ZTNA Empty Certificate Error Page* message. The message is customized with a Company Y logo.

When clients fail a ZTNA check with the ZTNA virtual host (server1.ztna.local) because of an empty certificate, the custom replacement message is displayed.

Go to *System > Feature Visibility* and enable *Replacement Message Groups*. See Feature visibility on page 4017 for more information.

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

<!-- page 1751 -->
**d.** Click *Save*. A green checkmark is displayed in the *Modified* column to indicate a customized message. **4.** Configure a ZTNA server with a ZTNA virtual host named *server1.ztna.local*. See Configure a ZTNA server on page 1591. In the *Service/server* mapping, be sure to set *Virtual Host* to *Specify*, and enter the name or IP address of the host that the request must match. For example, if server1.ztna.local is entered as the host, then only requests to server1.ztna.local will match. **5.** Map the ZTNA virtual host to the replacement message group in the CLI. In this example, the ZTNA virtual host named `server1.ztna.local` is configured to use the `test-vhost` replacement message group.

```
config firewall access-proxy-virtual-host
    edit "server1.ztna.local"
        set replacemsg-group "test-vhost"
    next
end
```

**6.** Create a ZTNA policy to allow traffic to the ZTNA server. See Configure a ZTNA policy on page 1595. **7.** When a client fails to access the ZTNA virtual host named *server1.ztna.local* because of an empty certificate error, the following custom replacement message with the Company Y logo is displayed.

<!-- page 1752 -->

## ZTNA single sign-on with Entra ID

In this enhancement, Windows users signed in to their workstations using Microsoft Entra ID domain are automatically allowed access to ZTNA-protected TCP resources by using the same IdP login information. FortiGate queries Entra ID using the client’s login token to look up and validate the user. This allows single sign-on (SSO) and eliminates the extra step for each user to authenticate when they access a TCP application.

Prerequisites include:

- FortiClient 7.4.3 and later

- FortiOS 7.6.1 and later

- Domain configured on Microsoft Entra ID

- Enterprise application configured on Microsoft Entra ID

- Various permissions enabled in Microsoft Entra ID

- Windows clients that are able to join to the Entra ID domain

<!-- page 1753 -->

### Topology and communications

### Entra ID configurations

Create an Azure enterprise application to obtain Entra ID values.

**To create an Azure enterprise application:**

**1.** Click *Create your own application*, and select the *Register an application to integrate with Microsoft Entra* *ID (App you're developing)* option.

<!-- page 1754 -->

**2.** Open the *App registrations* page, and locate your app. On the *Overview* page, you can obtain the *Application (client) ID* and the *Directory (tenant) ID*.

In the this example, the values from the *ZTNA_entra_ID* app can be applied to the FortiClient EMS ZTNA Destinations profile in later steps:

| **Entra ID portal field** | **Corresponding FortiClient** **XML profile element** | **Value** |
|---|---|---|
| Application (client) ID | <client_id> | 45d0ae67-e3f3-xxxx-xxxx-xxxxxxxxxxxx |
| Directory (tenant) ID | <tenant_name> | 7c6bb73f-2328-xxxx-xxxx-xxxxxxxxxxxx |

Users and groups can be assigned to the enterprise application. In this example, the user ztnauser@fosdevqa.onmicrosoft.com belongs to a group assigned to the ZTNA_entra_ID app.

<!-- page 1755 -->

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

<!-- page 1756 -->
Not shown here, but TCP forwarding destinations are defined in the ZTNA destination profile.

### Windows endpoint configuration

The endpoint client should already be joined to the Entra ID domain.

Once logged in and FortiClient is registered to EMS, click the user avatar to display information about the user, including the login domain name.

<!-- page 1757 -->

### FortiGate configuration

FortiGate ZTNA server configurations remain the same. EMS connectivity and ZTNA server configurations are not explained in this topic. The major difference in FortiGate configurations is in the authentication scheme, rule, and user group. Therefore, the configuration process starts with authentication scheme and rule.

**To configure the authentication scheme and rule:**

**1.** Go to *Policy & Objects > Authentication*, and click the *Authentication Schemes* tab. **2.** Click *Create new*. **3.** Enter the name. **4.** For method, click *+* and select the method *Microsoft Entra Single Sign-On*. **5.** Create a new *User External Identity Provider*: **a.** Click the drop-down and click *Create*. **b.** Enter a name. **c.** Leave the default values of *Microsoft Graph* and *v1.0*, which are enabled by default.

<!-- page 1758 -->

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

<!-- page 1759 -->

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

<!-- page 1760 -->
### Testing and verification

In this example, a user logged in to Windows as ztnauser@fosdevqa.onmicrosoft.com in the AzureAD domain attempts to access a host 172.16.200.209:22 through SSH.

As the screenshot shows, the user can connect to the server through SSH without logging in again.

<!-- page 1761 -->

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

## ZTNA UDP traffic forwarding

ZTNA supports UDP traffic from FortiClient 7.4.1 and later endpoints. When UDP traffic to a destination is detected, FortiClient forms a UDP connection over QUIC to the FortiGate ZTNA gateway. After authentication, security posture check, and authorization, FortiGate forms a connection with the destination and the end-to-end UDP traffic passes through.

Prior to this enhancement, ZTNA access proxy traffic was limited to TCP-based applications. With UDP support enabled, the same access-proxy framework that secures TCP forwarding can now carry UDP-based application traffic, such as DNS and QUIC/HTTP3, using QUIC as the transport between the FortiClient endpoint and the FortiGate. This extends Zero Trust access to UDP services without requiring a full IPsec or SSL-VPN tunnel.

<!-- page 1762 -->

### Scope and limitations

- FortiClient endpoint must be running 7.4.1 or later.

- FortiClient EMS 7.4.1 and later supports the option to enable UDP on a ZTNA application.

- The FortiGate VIP associated with the ZTNA server configuration must have `h3-support` enabled to accept UDP/QUIC connections.

### CLI syntax

In order to support UDP traffic forwarding, the FortiGate VIP associated with the ZTNA server configurations must have `h3-support` enabled.

```
config firewall vip
  edit <ZTNA VIP>
    set type access-proxy
    set h3-support {enable | disable}
  next
end
```

| **Parameter** | **Description** | **Values/Default** |
|---|---|---|
| `<ZTNA VIP>` | Name of the ZTNA virtual IP object. | String |
| `type` | VIP type for the ZTNA access proxy. | `access-proxy` |
| `h3-support` | Enables HTTP/3 (QUIC) support on the VIP, allowing UDP traffic forwarding. | `enable` \| `disable` |

The remaining UDP applications can be configured under the `firewall access-proxy` configuration:

```
config firewall access-proxy
    edit <name>
        set vip <ZTNA VIP>
        config api-gateway
            edit 1
                set url-map "/tcp"
                set service tcp-forwarding
                config realservers
                    edit 1
                        set address <UDP application address>
                        set mappedport <UDP application port(s)>
                    next
                end
            next
        end
    next
end
```

<!-- page 1763 -->
| **Parameter** | **Description** | **Values/Default** |
|---|---|---|
| `<name>` | Name of the access proxy. | String |
| `vip` | The ZTNA VIP object bound to this access proxy. | String |
| `url-map` | URL path mapping for the API gateway entry. | `/tcp` |
| `service` | Forwarding service type. | `tcp-forwarding` |
| `address` | Address object of the UDP destination server. | String |
| `mappedport` | UDP port number(s) on the destination server. | Port number(s) |

### GUI configuration

**To enable UDP on a ZTNA application in FortiClient EMS:**

**1.** From *Fabric & Connectors > ZTNA Application Catalog*, locate the applications retrieved from the FortiGate. **2.** On the right side of the entry, click *Edit*. **3.** In the *Edit Application* popup, select *Enable UDP*.

**4.** Click *Finish* to save. **5.** If the application is used in a profile, confirm that the change will apply to the profile, and click *Yes* to proceed.

When applying the application to a ZTNA Destination Profile, confirm that the protocol displays both TCP & UDP.

<!-- page 1764 -->

### Example 1: ZTNA UDP forwarding to DNS, QUIC web, and iperf servers

This example demonstrates an endpoint reaching three different UDP destinations through a single FortiGate ZTNA gateway:

- a DNS resolver (8.8.8.8:53)

- a QUIC web server (quic.nginx.org:443)

- an iperf server (10.88.0.1:5001)

FortiClient detects the UDP traffic and tunnels it over QUIC to the FortiGate, which forwards it to each destination after authentication and authorization.

### Prerequisites

- FortiClient endpoint running 7.4.1 or later.

- FortiClient EMS 7.4.1 or later.

- The ZTNA VIP must have `h3-support` enabled.

- EMS application catalog must enable UDP on each ZTNA application.

- SSL certificate configured on the access proxy VIP (`ztna-wildcard` in this example).

### Configuration

**FortiGate configuration:**

```
config firewall vip
    edit "ZTNA-webserver"
        set type access-proxy
        set server-type https
        set extip 10.0.3.10
        set h3-support enable
        set extintf "port3"
        set extport 9043
        set ssl-certificate "ztna-wildcard"
    next
end
config firewall address
    edit "EMS"
        set color 21
        set subnet 10.88.0.1 255.255.255.255
    next
    edit "EMS-HA"
        set associated-interface "port2"
        set subnet 10.88.0.31 255.255.255.255
    next
    edit "DNS_8.8.8.8"
        set subnet 8.8.8.8 255.255.255.255
    next
    edit "quic.nginx.org"
        set type fqdn
        set fqdn "quic.nginx.org"
    next
end
config firewall access-proxy
    edit "ZTNA-webserver"
        set vip "ZTNA-webserver"
        config api-gateway
            edit 2
                set url-map "/tcp"
                set service tcp-forwarding
                config realservers
                    edit 4
                        set address "DNS_8.8.8.8"
                        set mappedport 53 52 176
                    next
                    edit 5
                        set address "quic.nginx.org"
                    next
                    edit 7
                        set address "EMS"
                        set mappedport 5001
                    next
                    edit 8
                        set address "EMS-HA"
                        set mappedport 5201
                    next
                end
            next
        end
    next
end
config firewall policy
    edit 9
        set name "ZTNA-Access"
        set srcintf "port3"
        set dstintf "any"
        set action accept
        set srcaddr "all"
        set dstaddr "ZTNA-webserver"
        set schedule "always"
        set logtraffic all
        set nat enable
    next
end
```

<!-- page 1766 -->
**FortiClient EMS configuration:**

**1.** From *Fabric & Connectors > ZTNA Application Catalog*, locate each application retrieved from the FortiGate. **2.** Edit each application, and select *Enable UDP*.

**3.** Go to *Endpoint Profiles > ZTNA Destinations*, and edit the *Default* profile. **4.** Under *Rules*, click *+Add*. Select the applications learned from the FortiGate, and then click *Finish*.

**5.** Click *Save* to save this profile, and push changes to managed FortiClients.

<!-- page 1767 -->

### Results / output

**To verify DNS traffic to 8.8.8.8:**

**1.** From the Windows client, perform an `nslookup` with server 8.8.8.8:

**2.** From logs under `C:\Program Files\Fortinet\FortiClient\logs\trace\fortitcs.log`, verify DNS traffic to 8.8.8.8:

```
[2024-10-18 13:14:28.7631989] [fortitcs] dns-src: 10.0.3.2:62261
[2024-10-18 13:14:28.7632605] [fortitcs] dns-dst: 8.8.8.8:53
[2024-10-18 13:14:28.7634133] [fortitcs] dns-info: &{5 0 167772930 62261 134744072 53 5476
21269 0 0}
[2024-10-18 13:14:28.7635253] [fortitcs] Not found virtual IP for
www.fortinet.com.fortiad.info.
[2024-10-18 13:14:28.7635697] [fortitcs] proxy-src: 10.0.3.2:62261
[2024-10-18 13:14:28.7635982] [fortitcs] proxy-dst: 8.8.8.8:53
[2024-10-18 13:14:28.7636256] [fortitcs] handleConnection: gatewayIP=10.0.3.10
gatewayPort=9043 encryption=0redirect=0 fqdn_name= path=tcp
[2024-10-18 13:14:28.7636570] [fortitcs] tunnKey: 8.8.8.8:53-10.0.3.2:62261-10.0.3.10:9043
[2024-10-18 13:14:28.7637298] [fortitcs] Establish: &{0 10.0.3.10:9043 tcp 8.8.8.8:53 udp }
[2024-10-18 13:14:28.7637620] [fortitcs] strPort: 53
[2024-10-18 13:14:28.7638829] [fortitcs] Request: GET /tcp?address=8.8.8.8&port=53&proto=udp
HTTP/1.1
Host: 10.0.3.10:9043
Accept: */*
User-Agent: Forticlient
[2024-10-18 13:14:28.7639791] [fortitcs] Establish: ph2
[2024-10-18 13:14:28.7640038] [fortitcs] Establish: ph3
[2024-10-18 13:14:28.7640366] [fortitcs] Found existing connection for 10.0.3.10:9043
[2024-10-18 13:14:28.7651388] [fortitcs] Establish: RoundTripOpt end!
[2024-10-18 13:14:28.7652400] [fortitcs] Establish: ph4
[2024-10-18 13:14:28.7652696] [fortitcs] Establish: ph5
[2024-10-18 13:14:28.7652965] [fortitcs] Establish: ph6
[2024-10-18 13:14:28.7653259] [fortitcs] Establish: ph7
[2024-10-18 13:14:28.7653529] [fortitcs] Establish: ph8
[2024-10-18 13:14:28.7653799] [fortitcs] Establish: ph9
[2024-10-18 13:14:28.7654354] [fortitcs] Establish: ph10
[2024-10-18 13:14:28.7654806] [fortitcs] Stream ID: 1
[2024-10-18 13:14:28.7655300] [fortitcs] handleConnection: end
[2024-10-18 13:14:28.7655849] [fortitcs] dns-handleDnsRequest: end
[2024-10-18 13:14:28.7799524] [fortitcs] Write to stream id: 1len: 118
…
```

<!-- page 1768 -->
**3.** From FortiGate, go to *Log & Report > ZTNA Traffic*, and view log details for the ZTNA-webserver:

<!-- page 1769 -->

```
FortiGate-VM64-KVM # execute log filter field subtype ztna
FortiGate-VM64-KVM # execute log display
582 logs found.
10 logs returned.
2.6% of logs has been searched.
1: date=2024-10-18 time=13:15:47 eventtime=1729282547041415918 tz="-0700" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=62260
srcintf="port3" srcintfrole="wan" dstcountry="United States" srccountry="Reserved"
dstip=8.8.8.8 dstport=53 dstintf="port3" dstintfrole="wan" sessionid=2149672
srcuuid="b458a65a-f759-51ea-d7df-ef2e750026d1" service="DNS" proxyapptype="http" proto=17
action="accept" policyid=9 policytype="policy" poluuid="e45c01da-0344-51ef-b73c-91581a6f68d8"
policyname="ZTNA-Access" appcat="unscanned" duration=79 vip="ZTNA-webserver"
accessproxy="ZTNA-webserver" clientdevicemanageable="manageable" clientcert="yes" wanin=0
rcvdbyte=0 wanout=0 lanin=11813 sentbyte=11813 lanout=8526
2: date=2024-10-18 time=13:14:47 eventtime=1729282487027716661 tz="-0700" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=62260
srcintf="port3" srcintfrole="wan" dstcountry="United States" srccountry="Reserved"
dstip=8.8.8.8 dstport=53 dstintf="port3" dstintfrole="wan" srcuuid="b458a65a-f759-51ea-d7df-
ef2e750026d1" service="DNS" proxyapptype="http" proto=17 action="accept" policyid=9
policytype="policy" poluuid="e45c01da-0344-51ef-b73c-91581a6f68d8" policyname="ZTNA-Access"
appcat="unscanned" duration=15 wanin=0 rcvdbyte=0 wanout=0 lanin=0 sentbyte=0 lanout=0
```

**To verify traffic to quic.nginx.org:**

**1.** From a browser, go to quic.nginx.org:

**2.** From FortiClient logs, verify traffic to quic.nginx.org:

<!-- page 1770 -->

```
[2024-10-18 13:25:51.1368546] [fortitcs] trace reinit -> pid: 13984
[2024-10-18 13:25:51.1445664] [fortitcs] handshake success!
[2024-10-18 13:25:51.1446311] [fortitcs] SAML address:
https://10.0.3.10:9043/tcp?address=quic.nginx.org&port=443&tls=0
[2024-10-18 13:25:51.1446788] [fortitcs] Cache address: https://10.0.3.10:9043
[2024-10-18 13:25:51.1452810] [fortitcs] Request: GET
/tcp?address=quic.nginx.org&port=443&tls=0 HTTP/1.1
Host: 10.0.3.10:9043
Accept: */*
Authorization: ******
Connection: Upgrade
Cookie:
Upgrade: tcp-forwarding/1.0
User-Agent: Forticlient
[2024-10-18 13:25:51.1461070] [fortitcs] Send tunnel cmd Success
[2024-10-18 13:25:51.2481341] [fortitcs] html Reply:
[2024-10-18 13:25:51.2481824] [fortitcs] Tunnel upgrade success
[2024-10-18 13:25:51.7557746] [fortitcs debug] 16 bytes data length=16
00000000
           45 77 63 C3 85 55 50 61 48 75 34 49 37 34 57 6E
                                                            Ewc..UPaHu4I74Wn
[2024-10-18 13:25:51.7559508] [fortitcs] Sent: 16 bytes to confirm tunnel created
[2024-10-18 13:25:51.7559964] [fortitcs] Forward quic.nginx.org:: local: 127.0.0.1:18458 ->
remote: 127.0.0.1:23755proxy: 10.0.3.2:23756 -> remote: 10.0.3.10:9043
[2024-10-18 13:25:52.0570035] [fortitcs] FindFQDNFromDoh: IP=10.235.0.1 Port=443
FQDN=quic.nginx.org
[2024-10-18 13:25:52.0571533] [fortitcs] UpdateDnsRedirectEntry: Ip=183173121 Port=443
RealIp=0 Fqdn=quic.nginx.org Flag=0
[2024-10-18 13:25:52.0575230] [fortitcs] proxy-src: 10.0.3.2:60721
[2024-10-18 13:25:52.0576011] [fortitcs] proxy-dst: 10.235.0.1:443
[2024-10-18 13:25:52.0576672] [fortitcs] FindFQDNFromDoh: IP=10.235.0.1 Port=443
FQDN=quic.nginx.org
[2024-10-18 13:25:52.0576992] [fortitcs] UpdateDnsRedirectEntry: Ip=183173121 Port=443
RealIp=0 Fqdn=quic.nginx.org Flag=0
[2024-10-18 13:25:52.0607618] [fortitcs] proxy-src: 10.0.3.2:60721
[2024-10-18 13:25:52.0608304] [fortitcs] proxy-dst: 10.235.0.1:443
[2024-10-18 13:25:52.0609950] [fortitcs] handleConnection: gatewayIP=10.0.3.10
gatewayPort=9043 encryption=0redirect=0 fqdn_name=quic.nginx.org path=tcp
[2024-10-18 13:25:52.0610356] [fortitcs] tunnKey: 10.235.0.1:443-10.0.3.2:60721-10.0.3.10:9043
[2024-10-18 13:25:52.0610893] [fortitcs] Establish: &{0 10.0.3.10:9043 tcp 10.235.0.1:443 udp
quic.nginx.org}
[2024-10-18 13:25:52.0611259] [fortitcs] strPort: 443
[2024-10-18 13:25:52.0612787] [fortitcs] Request: GET
/tcp?address=quic.nginx.org&port=443&proto=udp HTTP/1.1
Host: 10.0.3.10:9043
Accept: */*
User-Agent: Forticlient
[2024-10-18 13:25:52.0613189] [fortitcs] Establish: ph2
[2024-10-18 13:25:52.0613495] [fortitcs] Establish: ph3
[2024-10-18 13:25:52.0614189] [fortitcs] Establishing new connection to 10.0.3.10:9043
[2024-10-18 13:25:52.0667583] [fortitcs] handleConnection: gatewayIP=10.0.3.10
gatewayPort=9043 encryption=0redirect=0 fqdn_name=quic.nginx.org path=tcp
…
[2024-10-18 13:25:52.1573963] [fortitcs] Handshake complete for 10.0.3.10:9043
[2024-10-18 13:25:52.1589209] [fortitcs] Establish: RoundTripOpt end!
[2024-10-18 13:25:52.1589932] [fortitcs] Establish: ph4
[2024-10-18 13:25:52.1590219] [fortitcs] Establish: ph5
[2024-10-18 13:25:52.1591793] [fortitcs] Establish: ph6
[2024-10-18 13:25:52.1592123] [fortitcs] Establish: ph7
[2024-10-18 13:25:52.1592400] [fortitcs] Establish: ph8
[2024-10-18 13:25:52.1592667] [fortitcs] Establish: ph9
[2024-10-18 13:25:52.1593069] [fortitcs] Establish: ph10
[2024-10-18 13:25:52.1593630] [fortitcs] Stream ID: 0
[2024-10-18 13:25:52.1593998] [fortitcs] handleConnection: end
[2024-10-18 13:25:52.1594631] [fortitcs] tunnKey: 10.235.0.1:443-10.0.3.2:60721-10.0.3.10:9043
[2024-10-18 13:25:52.1595045] [fortitcs] Found existing tunnel for [src: 10.0.3.2:60721 dst:
10.235.0.1:443 gw: 10.0.3.10:9043]
[2024-10-18 13:25:52.1595323] [fortitcs] Stream ID: 0
[2024-10-18 13:25:52.1595623] [fortitcs] handleConnection: end
```

<!-- page 1771 -->
**3.** From FortiGate logs, verify traffic to quic.nginx.org:

```
FortiGate-VM64-KVM # execute log filter field subtype ztna
FortiGate-VM64-KVM # execute log display
585 logs found.
10 logs returned.
2.6% of logs has been searched.
1: date=2024-10-18 time=13:27:12 eventtime=1729283232175082831 tz="-0700" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=60722
srcintf="port3" srcintfrole="wan" dstcountry="Netherlands" srccountry="Reserved"
dstip=35.214.218.230 dstport=443 dstintf="port3" dstintfrole="wan" sessionid=2159838
srcuuid="b458a65a-f759-51ea-d7df-ef2e750026d1" service="udp/443" proxyapptype="http" proto=17
action="accept" policyid=9 policytype="policy" poluuid="e45c01da-0344-51ef-b73c-91581a6f68d8"
policyname="ZTNA-Access" appcat="unscanned" duration=80 vip="ZTNA-webserver"
accessproxy="ZTNA-webserver" clientdevicemanageable="manageable" clientcert="yes" wanin=0
rcvdbyte=0 wanout=0 lanin=16382 sentbyte=16382 lanout=15613
2: date=2024-10-18 time=13:27:07 eventtime=1729283227642864634 tz="-0700" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=23756
srcintf="port3" srcintfrole="wan" dstcountry="Netherlands" srccountry="Reserved"
dstip=35.214.218.230 dstport=443 dstintf="port3" dstintfrole="wan" sessionid=2159796
srcuuid="b458a65a-f759-51ea-d7df-ef2e750026d1" service="HTTPS" proxyapptype="http" proto=6
action="accept" policyid=9 policytype="policy" poluuid="e45c01da-0344-51ef-b73c-91581a6f68d8"
policyname="ZTNA-Access" appcat="unscanned" duration=76 gatewayid=2 vip="ZTNA-webserver"
accessproxy="ZTNA-webserver" clientdevicemanageable="manageable" clientcert="yes" wanin=113381
rcvdbyte=113381 wanout=3315 lanin=5197 sentbyte=5197 lanout=116510
```

<!-- page 1772 -->
**To verify iperf3 UDP stream to EMS server:**

**1.** From the client, run:

```
# iperf3 –udp -c 10.88.0.1 –p 5001 -t 3 –length 500
```

**2.** From the server:

```
# iperf3 -s -V -p 5001
```

Many packets arrived out of order and are considered lost.

<!-- page 1773 -->

**3.** From FortiClient logs:

```
[2024-10-18 13:55:44.8971806] [fortitcs] trace reinit -> pid: 2812
[2024-10-18 13:55:44.8999376] [fortitcs] RevertImpersonateUser success!
[2024-10-18 13:55:44.9006103] [fortitcs] trace reinit -> pid: 2812
[2024-10-18 13:55:44.9075925] [fortitcs] handshake success!
[2024-10-18 13:55:44.9076768] [fortitcs] SAML address:
https://10.0.3.10:9043/tcp?address=10.88.0.1&port=5001&tls=0
[2024-10-18 13:55:44.9077060] [fortitcs] Cache address: https://10.0.3.10:9043
[2024-10-18 13:55:44.9079779] [fortitcs] Request: GET /tcp?address=10.88.0.1&port=5001&tls=0
HTTP/1.1
Host: 10.0.3.10:9043
Accept: */*
Authorization: ******
Connection: Upgrade
Cookie:
Upgrade: tcp-forwarding/1.0
User-Agent: Forticlient
[2024-10-18 13:55:44.9083164] [fortitcs] Send tunnel cmd Success
[2024-10-18 13:55:44.9102421] [fortitcs] html Reply:
[2024-10-18 13:55:44.9105980] [fortitcs] Tunnel upgrade success
[2024-10-18 13:55:45.4236064] [fortitcs debug] 16 bytes data length=16
00000000
           C3 A5 C3 A5 54 32 56 32 75 52 68 4E 69 67 46 6A
                                                            ....T2V2uRhNigFj
[2024-10-18 13:55:45.4238964] [fortitcs] Sent: 16 bytes to confirm tunnel created
[2024-10-18 13:55:45.4239691] [fortitcs] Forward :: local: 127.0.0.1:1909 -> remote:
127.0.0.1:2317proxy: 10.0.3.2:2318 -> remote: 10.0.3.10:9043
[2024-10-18 13:55:45.4383558] [fortitcs] proxy-src: 172.16.7.3:51211
[2024-10-18 13:55:45.4384322] [fortitcs] proxy-dst: 10.88.0.1:5001
[2024-10-18 13:55:45.4384682] [fortitcs] handleConnection: gatewayIP=10.0.3.10
gatewayPort=9043 encryption=0redirect=0 fqdn_name= path=tcp
[2024-10-18 13:55:45.4385013] [fortitcs] tunnKey: 10.88.0.1:5001-172.16.7.3:51211-
10.0.3.10:9043
[2024-10-18 13:55:45.4385877] [fortitcs] Establish: &{0 10.0.3.10:9043 tcp 10.88.0.1:5001 udp
}
[2024-10-18 13:55:45.4386639] [fortitcs] strPort: 5001
[2024-10-18 13:55:45.4388261] [fortitcs] Request: GET
/tcp?address=10.88.0.1&port=5001&proto=udp HTTP/1.1
Host: 10.0.3.10:9043
Accept: */*
User-Agent: Forticlient
…
[2024-10-18 13:55:45.4413329] [fortitcs] handleConnection: end
[2024-10-18 13:55:45.4414211] [fortitcs] New stream established, cancel closing gateway
10.0.3.10:9043
[2024-10-18 13:55:45.4703313] [fortitcs] Write to stream id: 3len: 4
[2024-10-18 13:55:45.5103964] [fortitcs] proxy-src: 172.16.7.3:51211
[2024-10-18 13:55:45.5105414] [fortitcs] proxy-dst: 10.88.0.1:5001
[2024-10-18 13:55:45.5106482] [fortitcs] handleConnection: gatewayIP=10.0.3.10
gatewayPort=9043 encryption=0redirect=0 fqdn_name= path=tcp
[2024-10-18 13:55:45.5107198] [fortitcs] tunnKey: 10.88.0.1:5001-172.16.7.3:51211-
10.0.3.10:9043
[2024-10-18 13:55:45.5107829] [fortitcs] Found existing tunnel for [src: 172.16.7.3:51211 dst:
10.88.0.1:5001 gw: 10.0.3.10:9043]
[2024-10-18 13:55:45.5108385] [fortitcs] Stream ID: 3
[2024-10-18 13:55:45.5108738] [fortitcs] handleConnection: end…
```

<!-- page 1774 -->
Using the default datagram length of 8000 causes the stream to fail due to exceeding the datagram length, as seen in the `fortitcs_2.log`:

```
[2024-10-18 13:53:59.8142919] [fortitcs] Stream ID: 0
[2024-10-18 13:53:59.8143302] [fortitcs error] Failed to send message:
DATAGRAM frame too large
[2024-10-18 13:53:59.8143734] [fortitcs] handleConnection: end
```

Therefore, a datagram size of 500 bytes was used.

**4.** From FortiGate logs:

```
FortiGate-VM64-KVM # execute log filter field subtype ztna
FortiGate-VM64-KVM # execute log display
31 logs found.
10 logs returned.
2.0% of logs has been searched.
1: date=2024-10-18 time=13:57:01 eventtime=1729285021171869729 tz="-0700" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=64618
srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.88.0.1
dstport=5001 dstintf="port2" dstintfrole="dmz" sessionid=2185087 srcuuid="b458a65a-f759-51ea-
d7df-ef2e750026d1" service="udp/5001" proxyapptype="http" proto=17 action="accept" policyid=9
policytype="policy" poluuid="e45c01da-0344-51ef-b73c-91581a6f68d8" policyname="ZTNA-Access"
appcat="unscanned" duration=181 vip="ZTNA-webserver" accessproxy="ZTNA-webserver"
clientdevicemanageable="manageable" clientcert="yes" wanin=0 rcvdbyte=0 wanout=0 lanin=1941259
sentbyte=1941259 lanout=90556
2: date=2024-10-18 time=13:56:01 eventtime=1729284961171888217 tz="-0700" logid="0005000024"
type="traffic" subtype="ztna" level="notice" vd="root" srcip=10.0.3.2 srcport=64618
srcintf="port3" srcintfrole="wan" dstcountry="Reserved" srccountry="Reserved" dstip=10.88.0.1
dstport=5001 dstintf="port2" dstintfrole="dmz" srcuuid="b458a65a-f759-51ea-d7df-ef2e750026d1"
service="udp/5001" proxyapptype="http" proto=17 action="accept" policyid=9 policytype="policy"
poluuid="e45c01da-0344-51ef-b73c-91581a6f68d8" policyname="ZTNA-Access" appcat="unscanned"
duration=15 wanin=0 rcvdbyte=0 wanout=0 lanin=0 sentbyte=0 lanout=0
```

<!-- page 1775 -->
