---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Network"
title: "FortiGate LAN extension"
pages: [1108, 1133]
---

# FortiGate LAN extension

<!-- page 1108 -->

LAN extension mode allows a remote FortiGate to provide remote connectivity to a local FortiGate over a backhaul connection.

The remote FortiGate, called the FortiGate Connector, discovers the local FortiGate, called the FortiGate Controller, and forms one or more IPsec tunnels back to the FortiGate Controller. A VXLAN is established over the IPsec tunnels creating an L2 network between the FortiGate Controller and the network behind the FortiGate Connector.

The following topics describe further details about the FortiGate LAN extension feature:

- Example CLI configuration on page 1108

- Example GUI configuration on page 1115

- DHCP client mode for inter-VDOM links on page 1120

- FortiGate secure edge to FortiSASE on page 1121

- WiFi access point with internet connectivity on page 1125

## Example CLI configuration

In this example, the Controller provides secure internet access to the remote network behind the Connector. The Controller has two WAN connections: an inbound backhaul connection and an outbound internet connection. The Connector has two wired WAN/uplink ports that are connected to the internet.

After the Connector discovers the Controller and is authorized by the Controller, the Controller pushes a FortiGate LAN extension profile to the Connector. The Connector uses the profile configurations to form two IPsec tunnels back to the Controller. Additional VXLAN aggregate interfaces are automatically configured to create an L2 network between the Connector LAN port and a virtual LAN extension interface on the Controller. Clients behind the Connector can then connect to the internet through the Controller that is securing the internet connection.

<!-- page 1109 -->

**To discover and authorize the FortiGate Controller:**

**1.** On the FortiGate Controller: **a.** For high-end models (1000 series and higher), enable the FortiExtender setting:

```
config system global
    set fortiextender enable
end
```

This command is configured by default on entry-level and mid-range models (900 series and lower).

**b.** Enable IPAM and management of LAN extension interface addresses:

```
config system ipam
    set status enable
    set manage-lan-extension-addresses enable
end
```

**c.** Enable security fabric connections on port3 to allow the Connector to connect over CAPWAP:

```
config system interface
    edit "port3"
        set vdom "root"
        set ip 1.1.1.10 255.255.255.0
        set allowaccess fabric ping
        set ip-managed-by-fortiipam disable
    next
end
```

IPAM is specifically disabled for this interface since a static IP address is desired for this topology.

**2.** On the FortiGate Connector: **a.** Enable VDOMs:

```
config system global
    set vdom-mode multi-vdom
end
```

You will be logged out of the device when VDOM mode is enabled. **b.** For high-end models (1000 series and higher), enable the FortiExtender setting in the global VDOM:

<!-- page 1110 -->

```
config global
    config system global
        set fortiextender enable
    end
end
```

This command is configured by default on entry-level and mid-range models (900 series and lower).

**c.** Create the lan-ext VDOM while setting the VDOM type to LAN extension (making the VDOM act as a FortiExtender in LAN extension mode), and add the Controller IP address:

```
config vdom
    edit lan-ext
        config system settings
            set vdom-type lan-extension
            set lan-extension-controller-addr "1.1.1.10"
            set ike-port 4500
        end
    next
end
```

For FortiSASE-Sovereign only: When a FortiGate LAN extension is used with FortiSASE-Sovereign, you can use `set lan-extension-controller-port <port>` to customize the controller port in the VDOM configuration. The Security PoP FortiGate also needs to be configured with a customized controller port. For details, see FortiSASE-Sovereign on page 140.

**d.** Configure port1 and port2 to access the Controller:

```
config system interface
    edit "port1"
        set vdom "lan-ext"
        set ip 5.5.5.1 255.255.255.0
        set allowaccess ping fabric
        set type physical
        set lldp-reception enable
        set role wan
    next
    edit "port2"
        set vdom "lan-ext"
        set ip 6.6.6.1 255.255.255.0
        set allowaccess ping fabric
        set type physical
        set lldp-reception enable
        set role wan
    next
end
```

**3.** On the FortiGate Controller:

<!-- page 1111 -->

**a.** Extension controller configurations are automatically initialized:

```
config extension-controller fortigate-profile
    edit "FGCONN-lanext-default"
        set id 0
        config lan-extension
            set ipsec-tunnel "fg-ipsec-XdSpij"
            set backhaul-interface "port3"
        end
    next
end
config extension-controller fortigate
    edit "FGT60F0000000001"
        set id "FG5H1E0000000001"
        set device-id 0
        set profile "FGCONN-lanext-default"
    next
end
```

**b.** Authorize the Connector:

```
config extension-controller fortigate
    edit "FGT60F0000000001"
        set authorized enable
    next
end
```

**4.** After the FortiGate Connector has been authorized, the Controller pushes the IPsec tunnel configuration to the Connector, forcing it to establish the tunnel and form the VXLAN mechanism.

The VXLANs are built on the IPsec tunnels between the Connector and Controller. The VXLAN interfaces are aggregated for load balancing and redundancy. A softswitch combines the aggregate interface with the local LAN ports, allowing the LAN ports to be part of the VXLAN. This combines the local LAN ports with the virtual LAN extension interface on the FortiGate Controller. **a.** The Connector receives the IPsec configurations from the Controller, and automatically creates tunnels for each uplink:

<!-- page 1112 -->

```
config vpn ipsec phase1-interface
    edit "ul-port1"
        set interface "port1"
        set ike-version 2
        set peertype any
        set net-device disable
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set localid "peerid-T4YLv2rp62SU6JhoCPIv02MzjLtS7P5HlxRER1Qpi6O9ZsAsbPSpvoiE"
        set dpd on-idle
        set comments "[FGCONN] Do NOT edit. Automatically generated by extension
controller."
        set remote-gw 1.1.1.10
        set psksecret ******
    next
    edit "ul-port2"
        set interface "port2"
        set ike-version 2
        set peertype any
        set net-device disable
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set localid "peerid-T4YLv2rp62SU6JhoCPIv02MzjLtS7P5HlxRER1Qpi6O9ZsAsbPSpvoiE"
        set dpd on-idle
        set comments "[FGCONN] Do NOT edit. Automatically generated by extension
controller."
        set remote-gw 1.1.1.10
        set psksecret ******
    next
end
```

**b.** VXLAN interfaces are automatically configured and formed over each tunnel:

```
config system vxlan
    edit "vx-port1"
        set interface "ul-port1"
        set vni 1
        set dstport 9999
        set remote-ip "10.252.0.1"
    next
    edit "vx-port2"
        set interface "ul-port2"
        set vni 1
        set dstport 9999
        set remote-ip "10.252.0.1"
    next
end
```

**c.** An aggregate interface is automatically configured to load balance between the two VXLAN interfaces, using the source MAC and providing link redundancy:

```
config system interface
    edit "le-agg-link"
        set vdom "lan-ext"
        set type aggregate
        set member "vx-port1" "vx-port2"
        set snmp-index 35
        set lacp-mode static
        set algorithm Source-MAC
    next
end
```

<!-- page 1113 -->
**d.** The softswitch is automatically configured and bridges the aggregate interface and the local LAN to connect the LAN to the VXLAN bridged L2 network that goes to the FortiGate LAN extension interface:

```
config system switch-interface
    edit "le-switch"
        set vdom "lan-ext"
        set member "le-agg-link" "lan"
    next
end
```

**To configure the LAN extension interface and firewall policy on the FortiGate Controller:**

**1.** After the IPsec tunnel is setup and the VXLAN is created over the tunnel, the LAN extension interface is automatically created on the Controller:

```
config system interface
    edit "FGT60F0000000001"
        set vdom "root"
        set ip 192.168.0.254 255.255.255.0
        set allowaccess ping ssh
        set type lan-extension
        set role lan
        set snmp-index 27
        set ip-managed-by-fortiipam enable
        set interface "fg-ipsec-XdSpij"
    next
end
```

Devices on the remote LAN network will use this IP address as their gateway. **2.** Observe that with IPAM enabled on the Controller that the DHCP server settings have been automatically configured:

```
config system dhcp server
    edit 3
        set dns-service default
        set default-gateway 9.9.9.99
        set netmask 255.255.255.0
        set interface "FGT60F0000000001"
        config ip-range
            edit 1
                set start-ip 9.9.9.100
                set end-ip 9.9.9.254
            next
        end
        set dhcp-settings-from-fortiipam enable
        config exclude-range
            edit 1
                set start-ip 9.9.9.254
                set end-ip 9.9.9.254
            next
        end
    next
end
```

<!-- page 1114 -->
**3.** Configure the firewall policy to allow traffic from the LAN extension interface to the WAN interface (port1):

```
config firewall policy
    edit "2"
        set name "lan-ext"
        set srcintf "FGT60F0000000001"
        set dstintf "port1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set nat enable
    next
end
```

Optionally, security profiles and other settings can be configured. The policy allows remote LAN clients to access the internet through the backhaul channel. Clients in the remote LAN behind the Connector receive an IP address over DHCP and access the internet securely through the Controller.

**To verify the FortiGate LAN extension configuration:**

**1.** Verify the IPsec tunnels' phase 1 and phase 2 negotiations on the Controller and Connector:

```
# diagnose ike vpn gateway list
# diagnose vpn tunnel list
```

**2.** Verify the VXLAN tunnel forwarding database list on the Controller and Connector:

```
# diagnose sys vxlan fdb list
```

**3.** Verify the DHCP server lease list on the Controller:

```
# execute dhcp lease-list
```

**4.** Verify the LAN extension session information on the Controller:

```
  Controller-FGT # get extender session-info
  Total 1 WS sessions, 0 AS sessions:
  fg connector sessions:
  FGT60F0000000001 : 1.1.1.10:5246 (dport 65535)lan-extension,
                                                               running,
                                                                         install, data-enable,
refcnt 6, miss_echos -1, up-time 1554 secs, change 1
extender sessions:
```

<!-- page 1115 -->
In this example, the Connector is in a working state. **5.** Verify the LAN extension status on the Connector:*

```
Connector-FGT (lan-ext) # get extender lanextension-vdom-status
Control-Channel:
        controller ip: 1.1.1.0
        controller port: 5246
        controller name: FG5H1E0000000001
        missed echo: 0
        up time(seconds): 29483
        status: EXTWS_RUN
Data-Channel:
uplink [0]: port1
        IPsec tunnel ul-port1
        VxLAN interface vx-port1
uplink [1]: port2
        IPsec tunnel ul-port2
        VxLAN interface vx-port2
downlink [0]: lan
```

In this example, the Connector is in a working state.

## Example GUI configuration

In this example, the FortiGate Controller has CAPWAP access allowed on port3. The FortiGate Connector has its WAN port3 connected to the FortiGate Controller, and LAN port5 is connected to the client PCs.

**To configure the FortiGate LAN extension:**

**1.** On the FortiGate Controller, enable the FortiExtender setting. For high-end models (1000 series and higher) and VM models, enter:

```
config system global
    set fortiextender enable
end
```

This command is configured by default on entry-level and mid-range models (900 series and lower).

**2.** On the FortiGate Controller, configure the port3 settings:

<!-- page 1116 -->

**a.** Go to *Network > Interfaces* and edit *port3*. **b.** Set the *Addressing mode* to *IPAM*. **c.** In this example, IPAM is not enabled yet. Click *Enable IPAM*. The *IPAM Settings* pane opens. **d.** Set the *Status* to *Enabled*, enable *FortiExtender LAN extensions*, then click *OK*. **e.** In the *Administrative Access > IPv4* section, select *Security Fabric Connection* to enable CAPWAP on the interface. **f.** Enable *DHCP Server*. **g.** Click *OK*. **3.** On the FortiGate Connector, enable VDOMs: **a.** Go to *System > Settings > General*. **b.** In the *System Operation Settings* sections, enable *Virtual Domains*. **c.** Click *OK*. You will be logged out of the device when VDOM mode is enabled. **4.** On the FortiGate Connector, enable the FortiExtender setting. For high-end models (1000 series and higher) and VM models, enter:

```
config system global
    set fortiextender enable
end
```

This command is configured by default on entry-level and mid-range models (900 series and lower).

**5.** On the FortiGate Connector, configure the LAN extension VDOM: **a.** Go to *System > VDOM* and click *Create New*. **b.** Enter a name (*lan-extvdom*) and set the *Type* to *LAN Extension*.

**c.** Click *OK*. The *LAN Extension VDOM Created* prompt appears.

**d.** Click *Go to interface list page* to assign a role (LAN or WAN) and the LAN extension VDOM. **6.** On the FortiGate Connector, edit port3: **a.** Set the *Role* to *WAN*. **b.** Set the *Virtual domain* to *lan-extvdom*.

<!-- page 1117 -->

**c.** Click *OK*. **7.** On the FortiGate Connector, edit port5: **a.** Set the *Role* to *LAN*. **b.** Set the *Virtual domain* to *lan-extvdom*.

The addressing mode is set to *Manual* and the *IP/Netmask* set to 0.0.0.0/0.0.0.0 because port5 will become part of the *le-switch* software switch, which has its own IP address already assigned. **c.** Click *OK*.

<!-- page 1118 -->

Setting the *Role* to *LAN* will automatically add this interface to the *le-switch* LAN extension software switch, which forms an L2 network with the VXLAN. To add more LAN ports to *le-switch* automatically, set the *Role* to *LAN* for other desired LAN ports.

**8.** On the FortiGate Connector, select the LAN extension VDOM, and enter the IP address of the FortiGate controller: **a.** Go to *Network > LAN Extension*. **b.** Set the *Access Controller (AC) address* to the IP address of port3 on the FortiGate Controller. In this example, use *172.31.0.254*.

**c.** Click *Apply*. **9.** On the FortiGate Controller, enable the FortiExtender feature visibility in the GUI, and authorize the FortiGate connector: **a.** Go to *System > Feature Visibility*. In the *Network* section, enable *FortiExtender* and click *Apply*. **b.** Go to *Network > FortiExtenders* and select the *Managed FortiExtenders* tab. **c.** Select the device, then right-click and select *Authorization > Authorize*.

**d.** Click *OK* to authorize the device.

**10.** On the FortiGate Controller, configure the LAN extension interface: **a.** Go to *Network > Interfaces* and edit the LAN extension interface. **b.** Set the *Addressing mode* to *IPAM* and set *When to use IPAM* to *Inherit IPAM auto-manage settings* (default). **c.** Enable *DHCP Server*, and configure the settings as needed (see DHCP servers and relays on page 607 for more information).

<!-- page 1119 -->

**d.** Click *OK*. **11.** On the FortiGate Controller, configure the default gateway if a static WAN IP configuration is used: **a.** Go to *Network > Static Routes* and edit the default gateway settings to specify the correct internet gateway address and WAN interface. **b.** Click *OK*. **12.** On the FortiGate Controller, configure the firewall policy to allow traffic to pass: **a.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **b.** Set the *Incoming Interface* to the LAN extension interface. **c.** Configure the other settings as needed. **d.** Click *OK*. **13.** On the FortiGate Connector, verify that the LAN extension is connected: **a.** Go to *Network > LAN Extension*. **b.** Verify that the *Status* is *Connected*.

<!-- page 1120 -->

## DHCP client mode for inter-VDOM links

Continuing with the same configuration as Example GUI configuration on page 1115, a new VDOM named lan-extvdom was created on the FortiGate Connector and its type was set to LAN extension. This configuration allows the VDOM to function as a FortiExtender in LAN extension mode. However, it should be noted that this configuration results in the loss of FortiGate security features on that VDOM. For users who wish to utilize the security features of the FortiGate locally on the FortiGate Connector, another VDOM, such as the root VDOM, can be used.

Once the DHCP server is enabled on the FortiGate Controller (as shown in step 2 of Example GUI configuration on page 1115), an inter-VDOM link belonging to another VDOM (in this case, the root VDOM) can receive an IP address by DHCP from the FortiGate Controller.

In this topology, the DHCP clients on the FortiGate Connector interact with the different DHCP servers on the FortiGate Controller.

- The port3 IP address is obtained by DHCP from the FortiGate Controller DHCP server on the port3 connected interface.

- The lan_ext1 IP address is obtained by DHCP from the FortiGate Controller DHCP server on the LAN extension interface.

**To configure DHCP client mode on the inter-VDOM link on the FortiGate Connector:**

**1.** Add the VDOM link with an Ethernet type:

```
config system vdom-link
    edit "lan-extvdom"
        set type ethernet
    next
end
```

**2.** Configure the VDOM link interfaces:

```
  config system interface
     edit "lan_ext0"
         set vdom "lan-extvdom"
         set role lan
     next
     edit "lan_ext1"
         set vdom "root"
         set mode dhcp
    next
end
```

<!-- page 1121 -->
Since lan_ext0 has its role set to `lan`, this interface is added to the le-switch software switch in the lan-extvdom VDOM. This software switch provides network connectivity to the LAN extension clients (in Example GUI configuration on page 1115) and the root VDOM clients (in this example) through the FortiGate Connector LAN extension VXLAN aggregate link. **3.** Verify that the lan_ext1 interface obtained an IP address from the FortiGate Controller (the client IP address for the lan_ext1 VDOM link is from the same 192.168.0.0/24 subnet in step 10c of Example GUI configuration on page 1115):

```
Connector-FGT (lan-ext) # diagnose ip address list | grep lan_ext1
IP=192.168.0.1->192.168.0.1/255.255.255.0 index=30 devname=lan_ext1
```

## FortiGate secure edge to FortiSASE

VDOM configuration for the FortiGate LAN extension has been simplified. When you configure the FortiGate LAN extension VDOM, FortiOS automatically configures a VDOM link between a traffic VDOM, which is by default the root VDOM, and the LAN extension VDOM.

After connecting to the FortiGate Controller, the following settings are automatically configured on the FortiGate Connector:

- VDOM link interface in the LAN extension VDOM is a part of the LAN extension software switch.

- VDOM link interface in the traffic VDOM is dynamically assigned an IP address obtained through the FortiGate Controller.

The traffic VDOM can be used to:

- Apply application steering to the local internet connection or to FortiGate Controller network (FortiSASE) using SD-WAN.

- Apply local security features for traffic egressing the local internet connection, such as antivirus, intrusion prevention security (IPS), application control, and web filtering, by creating a firewall policy with the destination interface configured as either the FortiGate WAN interface or an SD-WAN zone with the FortiGate WAN interface as a member.

### Example

This example demonstrates how to configure the FortiGate Connector to connect to FortiSASE as the FortiGate Controller. In FortiSASE, the FortiGate Connector is more commonly known as the FortiGate secure edge.

**To configure the FortiGate Connector using the CLI:**

**1.** Enable multi-VDOM mode from the CLI:

```
config system global
    set vdom-mode multi-vdom
end
```

<!-- page 1122 -->
**2.** Verify that the FortiExtender setting is enabled in the global VDOM:

```
# config global
# show full system global | grep "fortiextender enable"
    set fortiextender enable
```

**3.** Create a new LAN extension VDOM with the LAN extension controller address as the FortiSASE domain name. See Connecting FortiGate to FortiSASE using GUI and CLI for details on how to find the FortiSASE domain name. In this example, the VDOM name is `ext`, and the FortiSASE domain name is `turbo-a1p0hv3p.edge.prod.fortisase.com`.

```
config vdom
    edit ext
        config system settings
            set vdom-type lan-extension
            set lan-extension-controller-addr turbo-a1p0hv3p.edge.prod.fortisase.com
            set ike-port 4500
        end
    next
end
```

For FortiSASE-Sovereign only: When a FortiGate LAN extension is used with FortiSASE-Sovereign, you can use `set lan-extension-controller-port <port>` to customize the controller port in the VDOM configuration. The Security PoP FortiGate also needs to be configured with a customized controller port. For details, see FortiSASE-Sovereign on page 140.

**4.** Move interfaces from the root VDOM to the new LAN extension VDOM, and set the appropriate WAN and LAN roles.

- Before moving an interface to a new VDOM, delete all references, such as firewall policies or firewall objects. See Finding object dependencies on page 5626.

- If interfaces are already part of a hardware switch, remove them from the hardware switch to make them available for the new VDOM. See Hardware switch on page 326. In this example from the global VDOM, the *wan1* and *internal1* interfaces are moved to the LAN extension VDOM named *ext*, and their roles are set appropriately as *WAN* and *LAN*. **a.** From the GUI, go to the *Global* VDOM. **b.** Go to *Network > Interfaces* and edit the *wan1* interface: **i.** Set the *Role* to *WAN*. **ii.** Set the *Virtual domain* to *ext*. **iii.** Click *OK*. **c.** Go to *Network > Interfaces* and edit the *internal1* interface: **i.** Set the *Role* to *LAN*. **ii.** Set the *Virtual domain* to *ext*. **iii.** Click *OK*. **5.** For the WAN interface within the LAN extension VDOM, edit the interface and ensure that Security Fabric connections are allowed:

<!-- page 1123 -->

**a.** From the GUI, go to the *Global* VDOM. **b.** Go to *Network > Interfaces* and edit the *WAN1* interface. **c.** Under *Administrative Access*, ensure *PING* and *Security Fabric Connection* are selected. **d.** Click *OK*. This configuration assumes that the WAN and LAN interfaces are already configured with static IP addresses or configured to use DHCP accordingly. **6.** (Optional) If your LAN extension VDOM is not configured as the management VDOM, and you require a custom DNS server to resolve the FortiGate Controller hostname, then you must configure the VDOM DNS settings within the VDOM:

```
config vdom
    edit ext
        config system vdom-dns
            set vdom-dns enable
            set primary 1.2.3.4
            set secondary 2.3.4.5
        end
    next
end
```

**7.** In FortiSASE, authorize the FortiGate as a LAN extension in the *Edge Devices > FortiGates* page. See Authorizing a FortiGate. **8.** In the LAN extension VDOM, in *Network > LAN Extension* observe that the *Connection Summary* shows values for the *Access Controller Name*, *Access Controller IP*, and *Connected* status. These all indicate the LAN extension VDOM established a successful connection with FortiSASE. **9.** After the LAN extension VDOM connects to FortiSASE, observe from the *Global* VDOM under *Network >* *Interfaces*:

- A VDOM link *ivl-lan-ext* is created.

- The VDOM link interface in the LAN extension VDOM (*ivl-lan-ext1*) is part of the *le-switch* LAN extension software switch. Network connectivity to the FortiGate Controller (that is, to FortiSASE) is achieved through the software switch.

- The VDOM link interface in the traffic (*root*) VDOM (*ivl-lan-ext0*) has obtained an IP address dynamically from the FortiGate Controller.

**10.** Within the *root* VDOM, create a firewall policy with *ivl-lan-ext0* as the destination and *lan* as the source within the traffic VDOM to allow local traffic in the IP address range for DHCP clients in the LAN subnet (LAN-DHCP-RANGE) from the FortiGate Connector to access the internet through the FortiGate Controller (FortiSASE). **a.** From the GUI, go to the *root* VDOM. **b.** Go to *Policy & Objects > Firewall Policy*.

<!-- page 1124 -->

**c.** Click *Create New*. **d.** Create a new policy with the following settings:

| **Name** | traffic-VDOM-to-FortiSASE |
|---|---|
| **Incoming Interface** | lan |
| **Outgoing Interface** | ivl-lan-ext0 |
| **Source** | LAN-DHCP-RANGE |
| **Destination** | all |
| **Schedule** | always |
| **Service** | ALL |
| **Action** | ACCEPT |
| **NAT** | Enabled |

**e.** Click *OK*. **11.** Within the *root* VDOM, create a firewall policy with *wan2* (second ISP link on FortiGate with proper routing already set up) as the destination and *lan* as the source within the traffic VDOM to allow local traffic in the IP address range for static IP clients in the LAN subnet (LAN-STATIC-RANGE) from the FortiGate Connector to access the internet through the FortiGate Controller (FortiSASE). Security Profiles and SSL certificate inspection are also enabled on this policy. **a.** From the GUI, go to the *root* VDOM. **b.** Go to *Policy & Objects > Firewall Policy*. **c.** Click *Create New*. **d.** Create a new policy with the following settings:

| **Name** | traffic-VDOM-to-wan2 |
|---|---|
| **Incoming Interface** | lan |
| **Outgoing Interface** | wan2 |
| **Source** | LAN-STATIC-RANGE |
| **Destination** | all |
| **Schedule** | always |
| **Service** | ALL |
| **Action** | ACCEPT |
| **NAT** | Enabled |
| **AntiVirus** | g-default |
| **Web filter** | g-default |
| **DNS filter** | default |
| **Application control** | g-default |
| **SSL inspection** | certificate-inspection |

<!-- page 1125 -->

**e.** Click *OK*.

## WiFi access point with internet connectivity

A FortiGate LAN extension can be configured to allow clients that are connected to a WiFi access point on FortiExtender to have access to the internet. This example describes how to configure a WiFi access point with internet access for a managed FortiExtender. An overview of the configuration steps is provided followed by the details:

**1.** Create a LAN extension SSID for FortiExtender. **2.** Configure a FortiExtender profile. **3.** Apply the profile to FortiExtender and authorize the device. **4.** Configure the LAN extension interface as a DHCP server. **5.** Configure a firewall policy to allow internet access. **6.** Verify settings.

### Creating a LAN extension SSID for FortiExtender

Use the *FortiExtender SSIDs* tab to create a LAN extension SSID for a managed FortiExtender device.

In this The SSID name in this example is *2G-lanext*.

**To create a LAN extension SSID for FortiExtender in the GUI:**

**1.** Go to *Network > FortiExtenders > FortiExtender SSIDs*, and click *Create New*. **2.** Set the following options:

| **Type** | Select *LAN extension*. |
|---|---|
| **SSID** | Enter a name, such as *2G-lanext*. |
| **Security Type** | Select a type of security. |
| **Passphrase** | Enter a passphrase. |

<!-- page 1126 -->

**3.** Set the remaining options as desired, and click *OK*.

**To create a LAN extension SSID for FortiExtender in the CLI:**

```
config extension-controller extender-vap
    edit "2G-lan"
        set type lan-ext-vap
        set ssid "2G-lanext"
        set max-clients 0
        set broadcast-ssid enable
        set security WPA2-Personal
        set passphrase 12345678
    next
end
```

### Configuring a FortiExtender profile

Use a FortiExtender profile to define the LAN extension settings, such as the radio band for the LAN extension SSID, to create a WiFi SSID.

The FortiExtender profile in this example is named *FVA22F-lanext-default*, and the LAN extension named *2G-* *lanext* is selected to create a WiFi SSID named *2G-lanext (2G-lan)*.

**To configure a FortiExtender profile in the GUI:**

**1.** Go to *Network > FortiExtenders*, and create a new profile or double-click an existing profile to open it for editing. **2.** Expand *WiFi* and set the following options:

| **2.4 GHz WiFi Radio** | Click to display 2 GHz radio band options. |
|---|---|

<!-- page 1127 -->

| **5 GHz WiFi Radio** | Click to display 5 GHz radio band options. |
|---|---|
| **LAN extension SSID** | Select the LAN extension SSID, for example, *2G-lanext*. |
| **Local SSID** | Select an SSID. |

**3.** Set the remaining options as desired, and click *OK*.

**To configure a FortiExtender profile in the CLI:**

```
config extension-controller extender-profile
    edit "FVA22F-lanext-default"
        set id 5
        set model FVA22F
        set extension lan-extension
        config cellular
            config sms-notification
            end
            config modem1
            end
            config modem2
            end
        end
        config lan-extension
            set ipsec-tunnel "fext-ipsec-g18O"
            set backhaul-interface "lan"
            config backhaul
                edit "1"
                    set port wan
                    set role primary
                next
                edit "2"
                    set port lte1
                    set role secondary
                next
        config wifi
            set country CA
            config radio-1
                set mode AP
                set band 2.4GHz
                set status enable
                set operating-standard auto
                set lan-ext-vap "2G-lan"
                set local-vaps "2G"
            end
            config radio-2
                set mode AP
                set band 5GHz
                set status enable
                set operating-standard auto
                set local-vaps "5G"
            end
        end
    next
end
```

<!-- page 1128 -->
### Apply the profile to FortiExtender and authorize the device

Associate the profile with FortiExtender and authorize the device. The profile settings are applied to the device during the authorization process.

**To apply the profile and authorize FortiExtender in the GUI:**

**1.** Go to *Network > FortiExtenders*, and double-click a FortiExtender device to open its settings. **2.** In the *Profile* list, select the profile. **3.** Click *Authorize*.

<!-- page 1129 -->

**4.** Set the remaining settings as desired, and click *OK*.

**To apply the profile and authorize FortiExtender in the CLI:**

```
config extension-controller extender
    edit "FV017TF23000004"
        set id "FVA22FTF23000004"
        set authorized enable
        set device-id 0
        set extension-type lan-extension
        set profile "FVA22F-lanext-default"
    next
end
```

### Configuring the LAN extension interface as a DHCP server

Configure the LAN extension interface as an DHCP server to assign IP addresses to WiFi clients.

**To configure the LAN extension interface as a DHCP server in the GUI:**

**1.** Go to *Network > Interfaces*, and double-click the LAN extension interface to open it for editing. **2.** Enable *DHCP Server*. **3.** Set *Address range*, *Netmask*, and *Default gateway*.

<!-- page 1130 -->

**4.** Set the remaining options as desired, and click *OK*.

**To configure the LAN extension interface as a DHCP server in the CLI:**

**1.** Assign an IP address to the LAN extension interface:

```
config system interface
    edit "FV017TF23000004"
        set vdom "root"
        set ip 172.31.0.254 255.255.255.0
        set allowaccess ping ssh
        set type lan-extension
        set role lan
        set snmp-index 27
        set ip-managed-by-fortiipam enable
        config ipv6
            set ip6-send-adv enable
            set ip6-other-flag enable
        end
        set interface "fext-ipsec-wiUx"
    next
end
```

**2.** Configure the DHCP server on the LAN extension interface:

```
config system dhcp server
    edit 3
        set dns-service default
        set default-gateway 172.31.0.254
        set netmask 255.255.255.0
        set interface "FV017TF23000004"
        config ip-range
            edit 1
                set start-ip 172.31.0.1
                set end-ip 172.31.0.254
            next
        end
        set dhcp-settings-from-fortiipam enable
        config exclude-range
            edit 1
                set start-ip 172.31.0.254
                set end-ip 172.31.0.254
            next
        end
    next
end
```

<!-- page 1131 -->
**3.** Confirm that the DHCP server can assign IP addresses to clients connecting to the FortiExtender Virtual Access Point (VAP). In this example, an iPhone connects to the FortiExtender 2.4GHz radio VAP named 2G-lan and receives an IP address of 172.31.0.3 from the LAN extension interface.

```
execute dhcp lease-
list
FV017TF23000004
  IP
                MAC-Address
                                        Hostname
                                                           VCI
                                                                               SSID
     AP
                         SERVER-ID
                                             Expiry
  172.31.0.2
                74:78:a6:8b:52:ff
                                        FVA22FTF23000004
                                                           FortiExtenderVehicl
                          3
                                              Fri Apr 19 13:30:48 2024
  172.31.0.3
                0a:ba:c9:5f:47:4d
```

### Configuring a firewall policy

Configure a firewall policy with incoming interface set to the LAN extension interface to allow FortiExtender WiFi clients to reach the internet.

**To configure a firewall policy to use the LAN extension interface in the GUI:**

**1.** Go to *Policy & Objects > Firewall Policy* and double-click the LAN extension policy to open it for editing. **2.** Set *Incoming interface* to the LAN extension interface. **3.** Set *Outgoing Interface*.

<!-- page 1132 -->

**4.** Set the remaining options as desired, and click *OK*.

**To configure a firewall policy to use the LAN extension interface in the GUI:**

```
config firewall policy
...
    edit 4
        set name "lan-ext"
        set uuid 341c7010-270b-51ec-16b6-309891e3e880
        set srcintf "FV017TF23000004"
        set dstintf "dmz"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set nat enable
    next
end
```

### Verifying FortiExtender received the configuration

Verify that FortiExtender received the configuration from FortiGate.

**To verify FortiExtender received the configuration:**

**1.** On FortiExtender GUI, go to *SSIDs*, and verify that the device received a LAN extension type of SSID. In this example, the LAN extension type of SSID is named *2G-lanext*.

<!-- page 1133 -->

**2.** Go to *Switch Interface*, and verify that the device received the WiFi interface for the LAN extension. In this example, the WiFi interface is named *2G-lan*.

**3.** Go to *Wi-Fi Status*, and verify that the WiFi client is connected to the LAN extension SSID. In this example, the client is connected to *2G-lanext*.

**4.** Confirm the FortiExtender WiFi client can reach the internet.
