---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Agentless VPN"
title: "Agentless VPN for remote users"
pages: [3796, 3800]
---

# Agentless VPN for remote users

<!-- page 3796 -->

This is a sample configuration of remote users accessing the corporate network through an Agentless VPN web portal.

## Sample topology

## Sample configuration

WAN interface is the interface connected to ISP using a static IP. You can also use DHCP or PPPoE mode on WAN1 interface. The Agentless VPN’s SSL tunnel is established over the WAN interface. By default, Agentless VPN settings are disabled and hidden from the GUI and CLI.

**To enable Agentless VPN feature and Agentless VPN feature visibility in FortiOS:**

**1.** Enable Agentless VPN using the CLI:

```
config system global
    set sslvpn-web-mode enable
end
```

**2.** Enable Agentless VPN feature visibility. **a.** In the GUI: **i.** Go to *System > Feature Visibility*. **ii.** Enable *Agentless VPN*. **iii.** Click *Apply*. **b.** In the CLI:

<!-- page 3797 -->

```
config system settings
    set gui-sslvpn enable
end
```

**To configure Agentless VPN using the GUI:**

**1.** Configure the interface and firewall address. The port1 interface connects to the internal network. **a.** Go to *Network > Interfaces* and edit the *wan1* interface. **b.** Set *IP/Network Mask* to *172.20.120.123/255.255.255.0*. **c.** Edit *port1* interface and set *IP/Network Mask* to *192.168.1.99/255.255.255.0*. **d.** Click *OK*. **e.** Go to *Policy & Objects > Address* and create an address for internet subnet *192.168.1.0*. **2.** Configure user and user group. **a.** Go to *User & Authentication > User Definition* to create a local user *agentlessvpnuser1*. **b.** Go to *User & Authentication > User Groups* to create a group *agentlessvpngroup* with the member *agentlessvpnuser1*. **3.** Configure Agentless VPN portals. **a.** Go to *VPN > Agentless VPN Portals*, and click *Create New*. **b.** Enter a name, such as *agentless-portal*. **c.** Under *Predefined Bookmarks*, click *Create New*, and enter the following details:

| **Field** | **Value** |
|---|---|
| Name | Windows Server |
| Type | RDP |
| Host | 192.168.1.114 |
| Port | 3389 |
| Single Sign-On | Disable |
| Username | Set the username to log in to Windows Server. |
| Password | Set the password to log in to Windows Server. |
| Port | 3389 |

**d.** Click *OK* to save the predefined bookmark. **e.** Click *OK* to save the portal settings. **f.** Create another Agentless VPN portal and name it *portal-access-disabled*. **g.** Click *OK* to save the portal settings. **h.** Disable Agentless VPN for the newly created portal (that is, *portal-access-disabled*) using CLI:

```
config vpn ssl web portal
    edit "portal-access-disabled"
        set web-mode disable
    next
end
```

**4.** Configure Agentless VPN settings.

<!-- page 3798 -->

**a.** Go to *VPN > Agentless VPN Settings*. **b.** Set *Agentless VPN* status to *Enable*. **c.** Set *Listen on Interface(s)* to *wan1*. **d.** Set *Listen on Port* to *10443*. **e.** Choose a certificate for *Server Certificate*. The default is *Fortinet_Factory*. **f.** In *Authentication/Portal Mapping*, select *All Other Users/Groups*, and click *Edit*. **g.** Use *Portal* dropdown to select *portal-access-disabled*. **h.** Click *OK*. **i.** In *Authentication/Portal Mapping*, click *Create New*. **i.** Set *Users/Groups* to *agentlessvpngroup*. **ii.** Set *Portal* to *agentless-portal*. **iii.** Click *OK*. **j.** Click *Apply* to save the Agentless VPN settings. **5.** Configure Agentless VPN firewall policy. **a.** Go to *Policy & Objects > Firewall Policy*, and click *Create New*. **b.** Set *Name* to *Agentless VPN firewall policy*. **c.** Set *Schedule* to *always* and *Action* to *Accept*. **d.** Set *Incoming interface* to *Agentless VPN interface (ssl.root)*. **e.** Choose an *Outgoing Interface*. This example uses *port1*. **f.** Set the *Source* to *all* and *User/group* to *agentlessvpngroup*. **g.** In this example, the *Destination* is the internal, protected subnet *192.168.1.0*. **h.** Set *Service* to *ALL*. **i.** Click *OK*.

**To configure Agentless VPN using the CLI:**

**1.** Configure the interface and firewall address.

```
config system interface
    edit "wan1"
        set vdom "root"
        set ip 172.20.120.123 255.255.255.0
    next
end
```

**2.** Configure the internal interface and protected subnet, then connect the port1 interface to the internal network.

```
config system interface
    edit "port1"
        set vdom "root"
        set ip 192.168.1.99 255.255.255.0
    next
end
config firewall address
    edit "192.168.1.0"
        set subnet 192.168.1.0 255.255.255.0
    next
end
```

<!-- page 3799 -->
**3.** Configure user and user group.

```
config user local
    edit "agentlessvpnuser1"
        set type password
        set passwd your-password
    next
end
config user group
    edit "agentlessvpngroup"
        set member "vpnuser1"
    next
end
```

**4.** Configure Agentless VPN portal and predefine RDP bookmark for windows server.

```
config vpn ssl web portal
    edit "agentless-portal"
        set web-mode enable
        config bookmark-group
            edit "gui-bookmarks"
                config bookmarks
                    edit "Windows Server"
                        set apptype rdp
                        set host "192.168.1.114"
                        set port 3389
                        set logon-user "your-windows-server-user-name"
                        set logon-password your-windows-server-password
                    next
                end
            next
        end
    next
end
```

**5.** Configure another Agentless VPN portal and disable Agentless VPN on it.

```
config vpn ssl web portal
    edit "portal-access-disabled"
        set web-mode disable
    next
end
```

**6.** Configure one Agentless VPN firewall policy to allow remote users to access the internal network. This policy does not allow traffic initiated from internal network to remote client.

<!-- page 3800 -->

```
config firewall policy
    edit 1
        set name "Agentless VPN firewall policy"
        set srcintf "ssl.root"
        set dstintf "port1"
        set action accept
        set srcaddr "all"
        set dstaddr "192.168.1.0"
        set service "ALL"
        set nat enable
        set groups "agentlessvpngroup"
    next
end
```

Do not set the virtual IP addresses as the destination address in a firewall policy when using Agentless VPN, as it will result in no destination address being accessible. Please note that the FortiOS Agentless VPN does not support mapping the virtual IP to the actual one.

**To see the results:**

**1.** In a web browser, log in to the portal *https://172.20.120.123:10443* using the credentials you've set up. **2.** In the portal with the predefined bookmark, select the bookmark to begin an RDP session. If there are no predefined bookmarks, the Quick Connection tool can be used; see Quick Connection tool on page 3792 for more information. **3.** On FortiGate, go to *Dashboard > Agentless VPN Monitor* to verify the list of Agentless VPN users. If the Agentless VPN Monitor is hidden, click *+* under the *Dashboard*, search for *Agentless VPN Monitor*, and add it to the display. **4.** Go to *Log & Report > System Events*, and use the dropdown to select *VPN Events* to view VPN logs.
