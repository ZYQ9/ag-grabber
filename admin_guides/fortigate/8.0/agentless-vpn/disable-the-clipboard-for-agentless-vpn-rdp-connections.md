---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Agentless VPN"
title: "Disable the clipboard for Agentless VPN RDP connections"
pages: [3912, 3917]
---

# Disable the clipboard for Agentless VPN RDP connections

<!-- page 3912 -->

In Agentless VPN portals, the clipboard can be disabled for RDP/VNC connections, and the user will be unable to copy and paste content to or from the internal server.

## Example

In this example, two groups of users are using Agentless VPN to access internal servers with RDP/VNC. One group is allowed to copy and paste content to and from the internal server using the clipboard, while the other is not.

**To configure Agentless VPN portals in the GUI:**

**1.** Go to *VPN > Agentless VPN Portals* and click *Create New*. **2.** Enter a name for the portal, such as *testportal1*.

<!-- page 3913 -->

**3.** Enable *RDP/VNC clipboard* to allow copying and pasting. **4.** Configure the remaining settings as needed.

**5.** Click *OK*. **6.** Click *Create New* again. **7.** Enter a name for the portal, such as *testportal2*. **8.** Disable *RDP/VNC clipboard* to prevent copying and pasting. **9.** Configure the remaining settings as needed.

<!-- page 3914 -->

**10.** Click *OK*. **11.** Click *Create New* again, and enter *Name* as *portal-access-disabled*. **12.** Disable Agentless VPN on the portal using CLI.

```
config vpn ssl web portal
    edit "portal-access-disabled"
        set web-mode disable
    next
end
```

**To configure the Agentless VPN settings in the GUI:**

**1.** Go to *VPN > Agentless VPN Settings*. **2.** Set Agentless VPN status to *Enable*. **3.** Set *Listen on Interface* to port2. **4.** In the *Authentication/Portal Mapping* table, add the users to each of the portals: **a.** Click *Create New*. **b.** Set *Users/Groups* to *u1* and *Portal* to *testportal1*. **c.** Click *OK*, then click *Create New* again. **d.** Set *Users/Groups* to *u2* and *Portal* to *testportal2*. **e.** Click *OK*. **f.** Set all *Other User/Groups* to *portal-access-disabled*. **5.** Configure the remaining settings as needed. **6.** Click *Apply*.

<!-- page 3915 -->

**To configure a firewall policy for Agentless VPN in the GUI:**

**1.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **2.** Set a name for the policy, such as *policy_to_agentlessvpn*. **3.** Set *Incoming Interface* to the *Agentless VPN tunnel interface (ss.root)* and *Outgoing Interface* to port1. **4.** Set *Source* to *all* and *Users/groups* to *u1* and *u2*. **5.** Set *Destination* to all addresses. **6.** Set *Schedule* to *always*, *Service* to *All*, and *Action* to *Accept*. **7.** Configure the remaining settings as needed. **8.** Click *OK*.

**To test the if the users can use the clipboard:**

**1.** On the PC, open a web browser and log in to the web portal as user *u1*. **2.** Access the internal server using RDP/VNC. **3.** The clipboard is available and you can copy and paste content to and from the remote server.

**4.** Log out of the web portal, then log back in as user *u2* and access the internal server using RDP/VNC. The clipboard is disabled.

<!-- page 3916 -->

**To configure the Agentless VPN portals and settings in the CLI:**

**1.** Configure the Agentless VPN portals:

```
config vpn ssl web portal
    edit "testportal1"
        set web-mode enable
        set clipboard enable
        ...
    next
    edit "testportal2"
        set web-mode enable
        set clipboard disable
        ...
    next
end
```

**2.** Configure the Agentless VPN settings:

```
config vpn ssl settings
    set banned-cipher SHA1 SHA256 SHA384
    set servercert "Server_Certificate "
    set login-attempt-limit 0
    set port 1443
    set source-interface "port2"
    set source-address "all"
    set source-address6 "all"
    set default-portal "portal-access-disabled"
    config authentication-rule
        edit 1
            set users "u1"
            set portal "testportal1"
        next
        edit 2
            set users "u2"
            set portal "testportal2"
        next
    end
end
```

<!-- page 3917 -->
**3.** Configure a firewall policy for Agentless VPN:

```
config firewall policy
    edit 1
        set name "policy_to_Agentless_VPN"
        set srcintf "ssl.root"
        set dstintf "port1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set nat enable
        set users "u1" "u2"
    next
end
```

**4.** On the PC, open a web browser, log in to the web portal as user *u1*, access the internal server using RDP/VNC, and use the clipboard. **5.** Check the Agentless VPN session monitor using FortiOS CLI:

```
# get vpn ssl monitor
Agentless VPN Login Users:
 Index
         User
                 Group
                         Auth Type
                                        Timeout
                                                       Auth-Timeout
                                                                       From
                                                                                HTTP in/out
 HTTPS in/out
                 Two-factor Auth
 0
         u1
                        1(1)
                                         N/A
                                                10.1.100.146
                                                               0/0
                                                                       0/364
                                                                               0
Agentless VPN sessions:
 Index
         User
                 Group
                         Source IP
                                        Duration
                                                       I/O Bytes
                                                                       Tunnel/Dest IP
```

**6.** On the PC, open a web browser, log in to the web portal as user *u2*, access the internal server using RDP/VNC, and note that the clipboard is not available. **7.** Check the Agentless VPN session monitor:

```
# get vpn ssl monitor
Agentless VPN Login Users:
 Index
         User
                 Group
                         Auth Type
                                        Timeout
                                                       Auth-Timeout
                                                                       From
                                                                                HTTP in/out
 HTTPS in/out
                 Two-factor Auth
 0
         u2
                        1(1)
                                         N/A
                                                10.1.100.146
                                                               0/0
                                                                       0/2681
                                                                               0
Agentless VPN sessions:
 Index
         User
                 Group
                         Source IP
                                        Duration
                                                       I/O Bytes
                                                                       Tunnel/Dest IP
```
