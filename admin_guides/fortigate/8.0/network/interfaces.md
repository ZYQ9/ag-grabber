---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Network"
title: "Interfaces"
pages: [236, 405]
---

# Interfaces

<!-- page 236 -->

Physical and virtual interfaces allow traffic to flow between internal networks, and between the internet and internal networks. FortiOS has options for configuring interfaces and groups of sub-networks that can scale as your organization grows. The following table lists commonly used interface types.

| **Interface type** | **Description** |
|---|---|
| Physical | A physical interface can be connected to with either Ethernet or optical cables. Depending on the FortiGate model, there is a varying number of Ethernet or optical physical interfaces. Some FortiGates have a grouping of interfaces labeled as *lan* that have a built-in switch functionality. |
| **Interface type** | **Description** |
|  | See Physical interface on page 271 for more information. |
| VLAN | A virtual local area network (VLAN) logically divides a local area network (LAN) into distinct broadcast domains using IEEE 802.1Q VLAN tags. A VLAN interface supports VLAN tagging and is associated with a physical interface that can be connected to a device, such as a switch or a router that supports these tags. VLANs can be used on a FortiGate in NAT or transparent mode, and the FortiGate functions differently depending on the operation mode See VLAN on page 276 for more information. |
| Aggregate | An aggregate interface uses a link aggregation method to combine multiple physical interfaces to increase throughput and to provide redundancy. FortiOS supports a link aggregation (LAG) interface using the Link Aggregation Control Protocol (LACP) based on IEEE 802.3ad/802.1ax. See Aggregation and redundancy on page 293 for more information. |
| Redundant | A redundant interface combines multiple physical interfaces where traffic only uses one of the interfaces at a time. Its primary purpose is to provide redundancy. This interface is typically used with a fully-meshed HA configuration. See Aggregation and redundancy on page 293 for more information. |
| Loopback | A loopback interface is a logical interface that is always up because it has no physical link dependency, and the attached subnet is always present in the routing table. It can be accessed through several physical or VLAN interfaces. See Loopback interface on page 305 for more information. |
| Software switch | A software switch is a virtual switch interface implemented in firmware that allows member interfaces to be added to it. Devices connected to member interfaces communicate on the same subnet, and packets are processed by the FortiGate’s CPU. A software switch supports adding a wireless SSID as a member interface. See Software switch on page 306 for more information. |
| Hardware switch | A hardware switch is a virtual switch interface implemented at the hardware level that allows member interfaces to be added to it. Devices connected to member interfaces communicate on the same subnet. A hardware switch relies on specific hardware to optimize processing and supports the Spanning Tree Protocol (STP). See Hardware switch on page 326 for more information. |
| Zone | A zone is a logical group containing one or more physical or virtual interfaces. Grouping interfaces in zones can simplify firewall policy configurations. See Zone on page 336 for more information. |
| **Interface type** | **Description** |
| Virtual wire pair | A virtual wire pair (VWP) is an interface that acts like a virtual wire consisting of two interfaces, with an interface at each of the wire. No IP addressing is configured on a VWP, and communication is restricted between the two interfaces using firewall policies. See Virtual wire pair on page 338 for more information. |
| FortiExtender WAN extension | A FortiExtender WAN extension is a managed interface that allows a connected FortiExtender to provide WAN connectivity to the FortiGate. See FortiExtender on page 862 for more information. |
| FortiExtender LAN extension | A FortiExtender LAN extension is a managed interface that allows a connected FortiExtender to provide LAN connectivity to the FortiGate. See FortiExtender on page 862 for more information. |
| Enhanced MAC VLAN | An enhanced media access control (MAC) VLAN, or EMAC VLAN, interface allows a physical interface to be virtually subdivided into multiple virtual interfaces with different MAC addresses. In FortiOS, the EMAC VLAN functionality acts like a bridge. See Enhanced MAC VLAN on page 348 for more information. |
| VXLAN | A Virtual Extensible LAN (VXLAN) interface encapsulates layer 2 Ethernet frames within layer 3 IP packets and is used for cloud and data center networks. See VXLAN on page 351 for more information. |
| Tunnel | A tunnel virtual interface is used for IPsec interface-based or GRE tunnels and are created when configuring IPsec VPN and GRE tunnels, respectively. The tunnel interface can be configured with IP addresses on both sides of the tunnel since this is a requirement when using a tunnel interface with a dynamic routing protocol. See OSPF with IPsec VPN for network redundancy on page 3597, GRE over IPsec on page 3318, and Cisco GRE-over-IPsec VPN on page 3362 for more information. In some edge cases, users attempting to encapsulate an IPsec tunnel interface inside another (IPsec-over-IPsec) may be able to do so in the GUI. However, this is not a supported configuration. |
| WiFi SSID | A WiFi SSID interface is used to control wireless network user access to a wireless local radio on a FortiWiFi or to a wireless access point using a FortiAP. The SSID is created using the *WiFi & Switch Controller > SSIDs* *page*, and it appears in the *Network > Interfaces* page once it is created. See Defining a wireless network interface (SSID) in the FortiWiFi and FortiAP Configuration Guide for more information. |
| VDOM link | A VDOM link allows VDOMs to communicate internally without using additional physical interfaces. See Inter-VDOM routing for more information. |

<!-- page 237 -->

<!-- page 238 -->

<!-- page 239 -->

## Interface settings

Administrators can configure both physical and virtual FortiGate interfaces in *Network > Interfaces*. There are different options for configuring interfaces when FortiGate is in NAT mode or transparent mode.

The available options will vary depending on feature visibility, licensing, device model, and other factors. The following list is not comprehensive.

**To configure an interface in the GUI:**

**1.** Go to *Network > Interfaces*. **2.** Click *Create New > Interface*. **3.** Configure the interface fields:

| **Field** | **Description** |
|---|---|
| **Interface Name** | Physical interface names cannot be changed. |
| **Alias** | Enter an alternate name for a physical interface on the FortiGate unit. This field appears when you edit an existing physical interface. The alias does not appear in logs. The maximum length of the alias is 25 characters. |
| **Type** | The configuration type for the interface, such as VLAN, Software Switch, 802.3ad Aggregate, and others. |
| **Interface** | This field is available when *Type* is set to *VLAN*. Select the name of the physical interface that you want to add a VLAN interface to. Once created, the VLAN interface is listed below its physical interface in the *Interface* list. You cannot change the physical interface of a VLAN interface. |
| **VLAN ID** | This field is available when *Type* is set to *VLAN*. Enter the VLAN ID. The VLAN ID can be any number between 1 and 4094 and must match the VLAN ID added by the IEEE 802.1Q-compliant router or switch that is connected to the VLAN subinterface. The VLAN ID can be edited after the interface is added. |
| **VRF ID** | Virtual Routing and Forwarding (VRF) allows multiple routing table instances to coexist on the same router. One or more interface can have a VRF, and packets are only forwarded between interfaces with the same VRF. |
| **Virtual Domain** | Select the virtual domain to add the interface to. Only administrator accounts with the *super_admin* profile can change the *Virtual Domain*. |
| **Interface Members** | This section can have different formats depending on the *Type*. Members can be selected for some interface types: • *Software Switch* or *Hardware Switch*: Specify the physical and wireless interfaces joined into the switch. |
| **Field** | **Description** |
|  | • *802.3ad Aggregate* or *Redundant Interface*: This field includes the available and selected interface lists. |
| **Role** | Set the role setting for the interface. Different settings will be shown or hidden when editing an interface depending on the role: • *LAN*: Used to connected to a local network of endpoints. It is default role for new interfaces. • *WAN*: Used to connected to the internet. When WAN is selected, the *Estimated bandwidth* setting is available, and the following settings are not: *DHCP server*, *Create address object matching subnet*, *Device detection*, *Security mode*, *One-arm sniffer*, *Dedicate to* *extension/fortiap modes*, and *Admission Control*.and will show Estimated Bandwidth settings. • *DMZ*: Used to connected to the DMZ. When selected, *DHCP server* and *Security mode* are not available. • *Undefined*: The interface has no specific role. When selected, *Create address object matching subnet* is not available. |
| **Estimated bandwidth** | The estimated WAN bandwidth. The values can be entered manually, or saved from a speed test executed on the interface. The values can be used in SD-WAN rules that use the Maximize Bandwidth or Best Quality strategy. |
| **Traffic mode** | This option is only available when *Type* is *WiFi SSID*. • *Tunnel*: Tunnel to wireless controller • *Bridge*: Local bridge with FortiAP's interface • *Mesh*: Mesh downlink |

> **Address**

| **Addressing mode** | Select the addressing mode for the interface. • *Manual*: Add an IP address and netmask for the interface. If IPv6 configuration is enabled, you can add both an IPv4 and an IPv6 address. • *DHCP*: Get the interface IP address and other network settings from a DHCP server. • *Auto-managed by IPAM*: Assign subnets to prevent duplicate IP addresses from overlapping within the same Security Fabric. See IPAM on page 580. • *PPPoE*: Get the interface IP address and other network settings from a PPPoE server. This option is only available on entry-level FortiGate models. • *One-Arm Sniffer*: Set the interface as a sniffer port so it can be used to detect attacks. See One-arm sniffer on page 248. |
|---|---|
| **IP/Netmask** | If *Addressing Mode* is set to *Manual*, enter an IPv4 address and subnet mask for the interface. FortiGate interfaces cannot have multiple IP addresses on the same subnet. |
| **Field** | **Description** |
| **IPv6 addressing mode** | Select the addressing mode for the interface: • *Manual*: Add an IP address and netmask for the interface. • *DHCP*: Get the interface IP address and other network settings from a DHCP server. • *Delegated*: Select an *IPv6 upstream interface* that has DHCPv6 prefix delegation enabled, and enter an *IPv6 subnet* if needed. The interface will get the IPv6 prefix from the upstream DHCPv6 server that is connected to the IPv6 upstream interface, and form the IPv6 address with the subnet configured on the interface. |
| **IPv6 Address/Prefix** | If *Addressing Mode* is set to *Manual* and IPv6 support is enabled, enter an IPv6 address and subnet mask for the interface. A single interface can have an IPv4 address, IPv6 address, or both. |
| **Auto configure IPv6** **address** | Automatically configure an IPv6 address using Stateless Address Auto- configuration (SLAAC). This option is available when *IPv6 addressing mode* is set to *Manual*. |
| **DHCPv6 prefix delegation** | Enable/disable DHCPv6 prefix delegation, which can be used to delegate IPv6 prefixes from an upstream DHCPv6 server to another interface or downstream device. When enabled, there is an option to enable a *DHCPv6 prefix hint* that helps the DHCPv6 server provide the desired prefix. |
| **Create address object** **matching subnet** | This option is available and automatically enabled when *Role* is set to *LAN* or *DMZ*. This creates an address object that matches the interface subnet and dynamically updates the object when the IP/Netmask changes. See Interface subnet on page 2331 for more information. |
| **Secondary IP Address** | Add additional IPv4 addresses to this interface. |

> **Administrative Access**

| **IPv4 Administrative Access** | Select the types of administrative access permitted for IPv4 connections to this interface. See Configure administrative access to interfaces on page 243. |
|---|---|
| **IPv6 Administrative Access** | Select the types of administrative access permitted for IPv6 connections to this interface. See Configure administrative access to interfaces on page 243. |
| **DHCP Server** | Enable a DHCP server for the interface. See DHCP servers and relays on page 607. |
| **Stateless Address Auto-** **configuration (SLAAC)** | Enable to provide IPv6 addresses to connected devices using SLAAC. |
| **DHCPv6 Server** | Select to enable a DHCPv6 server for the interface. |
| **Field** | **Description** |
|  | When enabled, you can configure *DNS service* settings: *Delegated* (delegate the DNS received from the upstream server), *Same as System* *DNS*, or *Specify* (up to four servers). You can also enable *Stateful server*to configure the DHCPv6 server to be stateful. Manually enter the IP range, or use Delegated mode to delegate IP prefixes from an upstream DHCPv6 server connected to the upstream interface. |

> **Network**

| **Device Detection** | Enable/disable passively gathering device identity information about the devices on the network that are connected to this interface. |
|---|---|
| **Security Mode** | Enable/disable captive portal authentication for this interface. After enabling captive portal authentication, you can configure the authentication portal, user and group access, custom portal messages, exempt sources and destinations/services, and redirect after captive portal. |

> **DSL Settings**

| **Physical mode** | Set to *ADSL* or *VDSL*. |
|---|---|
| **Transfer mode** | Set to *PTM* or *ATM*. If the *Transfer mode* is set to *ATM*, the *Virtual channel identification*, *Virtual path identification*, *ATM protocol*, and *MUX type* can be configured. |

> **Traffic Shaping**

| **Outbound shaping profile** | Enable/disable traffic shaping on the interface. This allows you to enforce bandwidth limits on individual interfaces. See Interface-based traffic shaping profile on page 2440 for more information. |
|---|---|

> **Miscellaneous**

| **Comments** | Enter a description of the interface of up to 255 characters. |
|---|---|
| **Status** | Enable/disable the interface. • *Enabled*: The interface is active and can accept network traffic. • *Disabled*: The interface is not active and cannot accept traffic. |

<!-- page 240 -->

<!-- page 241 -->

<!-- page 242 -->

**4.** Click *OK*.

**To configure an interface in the CLI:**

```
config system interface
    edit <name>
        set vdom <VDOM_name>
        set mode {static | dhcp | pppoe}
        set ip <IP_address/netmask>
        set security-mode {none | captive-portal | 802.1X}
        set egress-shaping-profile <profile>
        set device-identification {enable | disable}
        set allowaccess {ping https ssh http snmp telnet fgfm radius-acct probe-response fabric
ftm}
        set eap-supplicant {enable | disable}
        set eap-method {peap | tls}
        set eap-identity <identity>
        set eap-password <password>
        set eap-ca-cert <CA_cert>
        set eap-user-cert <user_cert>
        set secondary-IP enable
        config secondaryip
            edit 1
                set ip 9.1.1.2 255.255.255.0
                set allowaccess ping https ssh snmp http
            next
        end
    next
end
```

<!-- page 243 -->
### Configure administrative access to interfaces

You can configure the protocols that administrators can use to access interfaces on the FortiGate. This helps secure access to the FortiGate by restricting access to a limited number of protocols. It helps prevent users from accessing interfaces that you don't want them to access, such as public-facing ports.

As a best practice, you should configure administrative access when you're setting the IP address for a port.

**To configure administrative access to interfaces in the GUI:**

**1.** Go to *Network > Interfaces*. **2.** Create or edit an interface. **3.** In the *Administrative Access* section, select which protocols to enable for *IPv4* and *IPv6 Administrative* *Access*.

| **Field** | **Description** |
|---|---|
| **Industrial Connectivity** | Allow Industrial Connectivity service access to proxy traffic between serial port and TCP/IP. Available with FortiGate Rugged models equipped with a serial RS-232 (DB9/RJ45) interface and when *Role* is set to *Undefined* or *WAN*. See Industrial connectivity on page 1142. |
| **HTTPS** | Allow secure HTTPS connections to the FortiGate GUI through this interface. If configured, this option is enabled automatically. See also HTTPS management and post-quantum TLS algorithms on page 4286. |
| **HTTP** | Allow HTTP connections to the FortiGate GUI through this interface. This option can only be enabled if HTTPS is already enabled. |
| **Field** | **Description** |
| **PING** | The interface responds to pings. Use this setting to verify your installation and for testing. |
| **FMG-Access** | Allow FortiManager authorization automatically during the communication exchanges between FortiManager and FortiGate devices. |
| **SSH** | Allow SSH connections to the CLI through this interface. |
| **SNMP** | Allow a remote SNMP manager to request SNMP information by connecting to this interface. |
| **FTM** | Allow FortiToken Mobile Push (FTM) access. |
| **RADIUS Accounting** | Allow RADIUS accounting information on this interface. |
| **Probe Response** | Allow probe responses. This option can only be enabled in the CLI. |
| **Security Fabric** **Connection** | Allow Security Fabric access. This enables FortiTelemetry and CAPWAP. |
| **Speed Test** | Allow this interface to listen to speed test sender requests. To allow the FortiGate to be configured as speed test server, configure the following: `config system global` `set speedtest-server {enable \| disable}` `end` For more detail, see Running speed tests from the hub to the spokes in dial-up IPsec tunnels on page 1424. |
| **SCIM** | Allow SCIM access. |

<!-- page 244 -->

### Media type for interfaces that support transceiver modules

Some FortiGate models have interfaces that support a wide range of transceiver modules. These modules can generally be categorized as:

- Short-range (SR) - designed to transmit data over a short distance (up to 300 m) over an optical cable.

- Long-Range (LR) - designed to transmit data over long distances (up to 10 km) over an optical cable.

- Copper (CR) - designed to transmit data over various distances over a copper cable.

When a transceiver module is inserted into the FortiGate interface, the proper media type needs to be configured in the interface settings, based on the type of transceiver:

```
config system interface
    edit <interface>
        set mediatype {sr | lr | cr}
    next
end
```

<!-- page 245 -->
The actual media types may differ between models and/or interfaces on the same model. For instance, some FortiGate models support sr4, lr4, and cr4, representing a 4-lane transceiver module.

In any case, select the media type that matches the module. Do not use, for example, the `cr` type for an optical transceiver or `sr`/`lr` for a copper one.

Additionally, the configured speed must be compatible with the chosen media type. Any mismatch between media type and speed will result in link failures or prevent the interface from coming up. FortiGate typically enforces these constraints to avoid misconfiguration, but it is best practice to verify compatibility before applying settings.

### FEC implementations on 10G, 25G, 40G, and 100G interfaces

Only supported FEC (forward error correction) implementations are allowed to be configured on 10G, 25G, 40G, and 100G interfaces based on the speed that is selected.

- For 1000M, 10G, or 40G interfaces, FEC is not supported and the option is disabled.

- For 25G and 100G interfaces, FEC is automatically set to `cl91-rs-fec` by default.

**To configure an interface for FEC:**

```
config system
interface
    edit <name>
        set speed {10000full | 1000full | 100Gauto | 100Gfull | 25000auto | 25000full | 40000full}
        set mediatype {sr4 | lr4 | cr4}
        set forward-error-correction {disable | cl91-rs-fec | cl74-fc-fec}
    next
end
```

| **Option** | **Description** |
|---|---|
| `speed {10000full \| 1000full` `\| 100Gauto \| 100Gfull` `\| 25000auto \|` `25000full \| 40000full}` | Set the interface speed: • 10000full: 10G full-duplex • 1000full: 1000M full-duplex • 100Gauto: 100G auto-negotiation • 100Gfull: 100G full-duplex • 25000auto: 25G auto-negotiation • 25000full: 25G full-duplex • 40000full: 40G full-duplex |
| `mediatype {sr4 \| lr4 \| cr4}` | Set the media type to use: • sr4: short-range transceiver (4-lane) • lr4: long-range transceiver (4-lane) • cr4: copper transceiver (4-lane) |
| `forward-error-` `correction {disable \|` `cl91-rs-fec \| cl74-fc-` `fec}` | Set the forward error correction type: • disable: disable forward error correction • cl91-rs-fec: Reed-Solomon (FEC CL91) • cl74-fc-fec: Firecode (FEC CL74) |

<!-- page 246 -->

**To change the interface speed from 40G to 100G:**

```
config system
interface
    edit port26
        set speed
100Gfull
    next
end
The speed/mediatype/FEC of port26 will be changed from 40000full/sr4/disable to 100Gfull/sr4/cl91-
rs-fec.
Do you want to continue? (y/n) y
```

Since the speed changed to 100G, the `mediatype` setting automatically changes to `sr4`, and the `forward-error-correction` setting automatically changes to `cl91-rs-fec`. When the speed was 40G, the `forward-error-correction` setting was disabled.

### Interface MTU packet size

Changing the maximum transmission unit (MTU) on FortiGate interfaces changes the size of transmitted packets. Most FortiGate device's physical interfaces support jumbo frames that are up to 9216 bytes, but some only support 9000 or 9204 bytes.

To avoid fragmentation, the MTU should be the same as the smallest MTU in all of the networks between the FortiGate and the destination. If the packets sent by the FortiGate are larger than the smallest MTU, then they are fragmented, slowing down the transmission. Packets with the DF flag set in the IPv4 header are dropped and not fragmented .

On many network and endpoint devices, the path MTU is used to determine the smallest MTU and to transmit packets within that size.

- ASIC accelerated FortiGate interfaces, such as NP6, NP7, SOC4 (np6xlite), and SOC5, support MTU sizes up to 9216 bytes.

- FortiGate VMs can have varying maximum MTU sizes, depending on the underlying interface and driver.

- Virtual interfaces, such as VLAN interfaces, inherit their MTU size from their parent interface.

**To verify the supported MTU size:**

```
config system interface
    edit <interface>
        set mtu-override enable
        set mtu <integer>
    next
end
```

**To change the MTU size:**

```
config system interface
    edit <interface>
        set mtu-override enable
        set mtu <max bytes>
    next
end
```

<!-- page 247 -->
### Maximum MTU size on a path

To manually test the maximum MTU size on a path, you can use the ping command on a Windows computer.

For example, you can send ICMP packets of a specific size with a DF flag, and iterate through increasing sizes until the ping fails.

- The `-f` option specifies the Do not Fragment (DF) flag.

- The `-l` option specifies the length, in bytes, of the Data field in the echo Request messages. This does not include the 8 bytes for the ICMP header and 20 bytes for the IP header. Therefore, if the maximum MTU is 1500 bytes, then the maximum supported data size is: 1500 - 8 - 20 = 1472 bytes.

**To determine the maximum MTU size on a path:**

**1.** In Windows command prompt, try a likely MTU size:

```
>ping 4.2.2.1 -l 1472 -f
Pinging 4.2.2.1 with 1472 bytes of data:
Reply from 4.2.2.1: bytes=1472 time=41ms TTL=52
Reply from 4.2.2.1: bytes=1472 time=42ms TTL=52
Reply from 4.2.2.1: bytes=1472 time=103ms TTL=52
Reply from 4.2.2.1: bytes=1472 time=38ms TTL=52
Ping statistics for 4.2.2.1:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 38ms, Maximum = 103ms, Average = 56ms
```

**2.** Increase the size and try the ping again:

```
>ping 4.2.2.1 -l 1473 -f
Pinging 4.2.2.1 with 1473 bytes of data:
Request timed out.
Ping statistics for 4.2.2.1:
    Packets: Sent = 1, Received = 0, Lost = 1 (100% loss),
```

The second test fails, so the maximum MTU size on the path is 1472 bytes + 8-byte ICMP header + 20-byte IP header = 1500 bytes

### Maximum segment size

The TCP maximum segment size (MSS) is the maximum amount of data that can be sent in a TCP segment. The MSS is the MTU size of the interface minus the 20 byte IP header and 20 byte TCP header. By reducing the TCP MSS, you can effectively reduce the MTU size of the packet.

<!-- page 248 -->

The TCP MSS can be configured in a firewall policy (see Configurations in the CLI on page 2120), or directly on an interface.

**To configure the MSS on an interface:**

```
config system interface
    edit "wan2"
        set vdom "root"
        set mode dhcp
        set allowaccess ping fgfm
        set type physical
        set tcp-mss 1448
        set role wan
    next
end
```

### One-arm sniffer

You can use a one-arm sniffer to configure a physical interface as a one-arm intrusion detection system (IDS). Traffic sent to the interface is examined for matches to the configured security profile. The matches are logged, and then all received traffic is dropped. Sniffing only reports on attacks; it does not deny or influence traffic.

You can also use the one-arm sniffer to configure the FortiGate to operate as an IDS appliance to sniff network traffic for attacks without actually processing the packets. To configure a one-arm IDS, enable sniffer mode on a physical interface and connect the interface to the SPAN port of a switch or a dedicated network tab that can replicate the traffic to the FortiGate.

If the one-arm sniffer option is not available, this means the interface is in use. Ensure that the interface is not selected in any firewall policies, routes, virtual IPs, or other features where a physical interface is specified. The option also does not appear if the role is set to WAN. Ensure the role is set to LAN, DMZ, or undefined.

One-arm sniffer supports monitoring mirrored traffic that includes VLAN-tagged, VXLAN, and GRE encapsulated packets.

The following table lists some of the one-arm sniffer settings you can configure:

| **Field** | **Description** |
|---|---|
| **Security Profiles** | The following profiles are configurable in the GUI and CLI: • Antivirus • Web filter • Application control • IPS • File filter The following profiles are only configurable in the CLI: • Email filter • DLP • IPS DoS |

<!-- page 249 -->

Each security profile has a predefined profile for *One-Arm Sniffer* called *sniffer-profile*. The *sniffer-* *profile* can be viewed or edited from the GUI through the *Edit Interface* page only. Please refer to the Example configuration on page 249 for a demonstration.

The sniffer traffic log is generated by the IPS engine. If no UTM profile is enabled in the sniffer policy, then the IPS engine is not running and no sniffer traffic log is generated. If a UTM profile is enabled in the sniffer policy:

- When *Log allowed traffic* is set to *Security events* (`utm` in the CLI), only security events are logged in the sniffer traffic log.

- When *Log allowed traffic* is set to *All sessions* (`all` in the CLI), clean traffic and security events are logged in sniffer traffic log.

### CPU usage and packet loss

Traffic scanned on the one-arm sniffer interface is processed by the CPU, even if there is an SPU, such as NPU or CP, present. The one-arm sniffer may cause higher CPU usage and perform at a lower level than traditional inline scanning, which uses NTurbo or CP to accelerate traffic when present.

The absence of high CPU usage does not indicate the absence of packet loss. Packet loss may occur due to the capacity of the TAP devices hitting maximum traffic volume during mirroring, or on the FortiGate when the kernel buffer size is exceeded and it is unable to handle bursts of traffic.

### Example configuration

The following example shows how to configure a file filter profile that blocks PDF and RAR files used in a one-arm sniffer policy.

**To configure a one-arm sniffer policy in the GUI:**

**1.** Go to *Network > Interfaces* and double-click a physical interface to edit it. **2.** For *Role*, select either *LAN*, *DMZ*, or *Undefined*. **3.** For *Addressing Mode*, select *One-Arm Sniffer*.

<!-- page 250 -->

**4.** In the *Security Profiles* section, enable *File Filter* and click *Edit*. The *Edit File Filter Profile* pane opens. **5.** In the *Rules* table, click *Create New*.

<!-- page 251 -->

**6.** Configure the rule: **a.** For *File types*, click the *+* and select *pdf* and *rar*. **b.** For *Action*, select *Block*. **c.** Click *OK* to save the rule. **7.** Click *OK* to save the file filter profile.

<!-- page 252 -->

**8.** Click *OK* to save the interface settings. **9.** Go to *Log & Report > Security Events* to view the *File Filter* logs.

**To configure a one-arm sniffer policy in the CLI:**

**1.** Configure the interface:

```
config system interface
    edit "s1"
        set vdom "root"
        set ips-sniffer-mode enable
        set type physical
        set role undefined
        set snmp-index 31
    next
end
```

**2.** Configure the file filter profile:

```
config file-filter profile
    edit "sniffer-profile"
        set comment "File type inspection."
        config rules
            edit "1"
                set protocol http ftp smtp imap pop3 cifs
                set action block
                set file-type "pdf" "rar"
            next
        end
    next
end
```

<!-- page 253 -->
**3.** Configure the firewall sniffer policy:

```
config firewall sniffer
    edit 1
        set interface "s1"
        set file-filter-profile-status enable
        set file-filter-profile "sniffer-profile"
    next
end
```

**4.** View the log:

```
# execute log filter category
                               19
# execute log display
1 logs found.
1 logs returned.
1: date=2020-12-29 time=09:14:46 eventtime=1609262086871379250 tz="-0800" logid="1900064000"
type="utm" subtype="file-filter" eventtype="file-filter" level="warning" vd="root" policyid=1
sessionid=792 srcip=172.16.200.55 srcport=20 srcintf="s1" srcintfrole="undefined"
dstip=10.1.100.11 dstport=56745 dstintf="s1" dstintfrole="undefined" proto=6 service="FTP"
profile="sniffer-profile" direction="outgoing" action="blocked" rulename="1"
filename="hello.pdf" filesize=9539 filetype="pdf" msg="File was blocked by file filter."
```

### Interface migration wizard

The *Integrate Interface* option on the *Network > Interfaces* page helps migrate a physical port into another interface or interface type such as aggregate, software switch, redundant, zone, or SD-WAN zone. The FortiGate will migrate object references either by replacing the existing instance with the new interface, or deleting the existing instance based on the user's choice. Users can also change the VLAN ID of existing VLAN sub-interface or FortiSwitch VLANs.

The interface migration wizard does not support turning an aggregate, software switch, redundant, zone, or SD-WAN zone interface back into a physical interface.

### Integrating an interface

In this example, a DHCP server interface is integrated into a newly created redundant interface, which transfers the DHCP server to a redundant interface.

<!-- page 254 -->

**To integrate an interface:**

**1.** Go to *Network > Interfaces* and select an interface in the list. **2.** Click *Integrate Interface*. The wizard opens.

Alternatively, select an interface in the list. Then right-click and select *Integrate Interface*.

**3.** Select *Migrate to Interface* and click *Next*.

**4.** Select *Create an Interface*. Enter a name (*rd1*) and set the *Type* to *Redundant*.

**5.** Click *Next*. The *References* sections lists the associated services with options to *Replace Instance* or *Delete* *Entry*. **6.** For the DHCP server *Action*, select *Replace Instance* and click *Create*.

<!-- page 255 -->

**7.** The migration occurs automatically and the statuses for the object and reference change to *Updated entry*. Click *Close*.

### Changing the VLAN ID

In this example, the VLAN ID of *InternalVLAN* is changed from 11 to 22.

**To change the VLAN ID:**

**1.** Go to *Network > Interfaces* and edit an existing interface. **2.** Beside the *VLAN ID* field, click *Edit*. The *Update VLAN ID* window opens.

**3.** Enter the new ID (*22*) and click *Next*.

<!-- page 256 -->

**4.** Verify the changes, then click *Update* and *OK*.

**5.** The target object status changes to *Updated entry*. Click *Close*.

In the interface settings, the ID displays as *22*.

<!-- page 257 -->

### Captive portals

A captive portal is used to enforce authentication before web resources can be accessed. Until a user authenticates successfully, any HTTP request returns the authentication page. After successfully authenticating, a user can access the requested URL and other web resources, as permitted by policies. The captive portal can also be configured to only allow access to members of specific user groups.

FortiGate also supports the Captive Portal API defined in RFC 8908, giving client devices a standardized, secure way to detect and interact with a captive portal using the URL provided in DHCP option 114. For more information, see Captive Portal API (RFC 8908) on page 259.

Captive portals can be hosted on the FortiGate or an external authentication server. They can be configured on any network interface, including VLAN and WiFi interfaces. On a WiFi interface, the access point appears open, and the client can connect to access point with no security credentials, but then sees the captive portal authentication page. See Captive Portal Security, in the FortiWiFi and FortiAP Configuration Guide for more information.

All users on the interface are required to authenticate. Exemption lists can be created for devices that are unable to authenticate, such as a printer that requires access to the internet for firmware upgrades.

When configuring a bridge mode SSID, you do not need to enable captive portal.

**To configure a captive portal in the GUI:**

**1.** Go to *Network > Interfaces* and edit the interface that the users connect to. The interface *Role* must be *LAN* or *Undefined*. **2.** Enable *Security mode*.

<!-- page 258 -->

**3.** Configure the following settings, then click *OK*.

| **Field** | **Description** |
|---|---|
| **Authentication Portal** | Configure the location of the portal: • *Local*: the portal is hosted on the FortiGate unit. • *External*: enter the FQDN or IP address of external portal. |
| **User access** | Select if the portal applies to all users, or selected user groups: • *Restricted to Groups*: restrict access to the selected user groups. The *Login page* is shown when a user tries to log in to the captive portal. • *Allow all*: all users can log in, but access will be defined by relevant policies. The *Disclaimer page* is shown when a user tried to log in to the captive portal. |
| **Customize portal messages** | Enable to use custom portal pages, then select a replacement message group. See Custom captive portal pages on page 263. |
| **Exempt sources** | Select sources that are exempt from the captive portal. Each exemption is added as a rule in an automatically generated exemption list. |
| **Exempt** **destinations/services** | Select destinations and services that are exempt from the captive portal. Each exemption is added as a rule in an automatically generated exemption list. |
| **Redirect after Captive** **Portal** | Configure website redirection after successful captive portal authentication: • *Original Request*: redirect to the initially browsed to URL . • *Specific URL*: redirect to the specified URL. The *Redirect after Captive Portal* settings are ignored when the `CONTINUE_URL = "<web site>"` parameter is included in the captive portal request. |

**To configure a captive portal in the CLI:**

**1.** If required, create a security exemption list:

```
config user security-exempt-list
    edit <list>
        config rule
            edit 1
                set srcaddr <source(s)>
                set dstaddr <source(s)>
                set service <service(s)>
            next
            edit 2
                set srcaddr <source(s)>
                set dstaddr <source(s)>
                set service <service(s)>
            next
        end
    next
end
```

<!-- page 259 -->
**2.** Configure captive portal authentication on the interface:

```
config system interface
    edit <interface>
        set security-mode {none | captive-portal}
        set captive-portal-api-server {enable | disable}
        set security-external-web <string>
        set replacemsg-override-group <group>
        set security-redirect-url <string>
        set security-exempt-list <list>
        set security-groups <group(s)>
    next
end
```

The `captive-portal-api-server` option is available only when `security-mode` is `captive-portal` (default: `disable`). When enabled, the interface hosts the RFC 8908 Captive Portal API. See Captive Portal API (RFC 8908) on page 259.

### Captive Portal API (RFC 8908)

Instead of relying on Captive Network Assistant (CNA) behavior, client devices can use an API advertised via DHCP option 114 to determine the presence of a captive portal and to receive login and venue information securely. This is defined in RFC 8908, with endpoint discovery defined in its companion specification, RFC 8910. The API is HTTPS-only with full certificate validation, and it is stateless. Clients poll the API to track session changes.

**How it works**

**1.** A client connects and sends a DHCP request. The FortiGate DHCP server responds with DHCP option 114 carrying the Captive Portal API URL (for example, `https://10.1.100.1/captivity`). **2.** The client sends an HTTP GET to the URL provided in DHCP option 114. FortiGate checks whether the client's source IP is present in the authentication list. If it is **captive**, the client is behind the captive portal and must authenticate; if it is **not captive**, the client has already authenticated and its current logon status is returned. **3.** The `user-portal-url` returned depends on the captive state and the `captive-portal-api-session-extension` setting:

<!-- page 260 -->

- Captive `true`, session-extension enabled →`https://example.org/portal?login=1`

- Captive `true`, session-extension disabled →`https://example.org/portal?login=1`

- Captive `false`, session-extension enabled →`https://example.org/portal?extend=1`

- Captive `false`, session-extension disabled →no `user-portal-url`

The API response includes the following key fields:

- `captive` (required boolean): whether the client is currently behind the captive portal and must authenticate.

- `user-portal-url`: the URL the client should open in a browser to reach the captive portal login page.

- `venue-info-url`: an informational URL about the venue or location, returned to clients that have already authenticated.

- `seconds-remaining` / `bytes-remaining`: how much time or data remains in the current authenticated session.

- `can-extend-session`: whether the client is allowed to extend its session.

**Session extension** allows an already-authenticated client to renew its session before it expires. When `captive-portal-api-session-extension` is enabled, an authenticated client receives a `user-portal-url` with `?extend=1` and `can-extend-session: true` in the API response. The client can visit this URL to extend its session. When session extension is disabled, an authenticated client receives no `user-portal-url` and `can-extend-session: false`.

RFC 8910 is the companion discovery specification, adding DHCPv4 option 114, DHCPv6 option 103, and IPv6 Router Advertisement option type 37, each carrying the URI that points directly to the RFC 8908 JSON API endpoint.

**Global API settings**

Three global captive-portal API settings are configured under `config user setting`:

```
config user setting
    set captive-portal-api-port 443
    set captive-portal-api-venue-info-url "https://www.fortinet.com"
    set captive-portal-api-session-extension enable
               end
```

| **Parameter** | **Description** | **Values / default** |
|---|---|---|
| `captive-portal-api-` `port` | TCP port the captive portal API listens on. Set to `0` to use the same port as the captive portal. | `0`-`65535` (default: `0`) |
| `captive-portal-api-` `venue-info-url` | Venue information URL returned to authenticated clients. | string (default: empty) |
| `captive-portal-api-` `session-extension` | Enable or disable logon session extension on demand. When enabled, an authenticated client receives a `user-portal-url` with `?extend=1` and `can-extend-session: true`. | `enable`, `disable` (default: `disable`) |

**Example: Wired captive portal with session extension enabled**

This example demonstrates a wired access network where a client connects to a FortiGate captive-portal interface (`port2`) and authenticates as a local user. The FortiGate acts as the DHCP server and advertises the

<!-- page 261 -->

Captive Portal API URL through DHCP option 114. The `captive-portal-api-session-extension` setting is enabled, so an already-authenticated client receives an extend-session URL rather than no URL.

### Topology

### Pre-requisites

- FortiGate running a FortiOS build that includes the RFC 8908 Captive Portal API enhancement (FortiOS v8.0.x).

- A local user and a user group assigned as the interface `security-groups`.

- The FortiGate DHCP server on the captive-portal interface (port2) configured to advertise option 114 with the Captive Portal API URL.

### Configuration (CLI)

Create the local user and group:

```
config user local
    edit "tommy"
        set type password
        set passwd *
    next
end
config user group
    edit "SalesGroup"
        set member "tommy"
    next
end
```

Configure the captive-portal interface with the API server enabled and the user group attached:

```
config system interface
    edit "port2"
        set vdom "vdom1"
        set ip 10.1.100.1 255.255.255.0
        set allowaccess ping https ssh snmp http telnet fgfm radius-acct probe-response fabric ftm
speed-test scim
        set type physical
        set security-mode captive-portal
        set captive-portal-api-server enable
        set security-groups "SalesGroup"
        set snmp-index 4
    next
end
```

<!-- page 262 -->
Configure the global captive-portal API settings, including the listening port, venue info URL, and session extension:

```
config user setting
    set auth-type http https ftp telnet
    set auth-cert "Fortinet_Factory"
    set captive-portal-api-port 443
    set captive-portal-api-venue-info-url "https://www.fortinet.com"
    set captive-portal-api-session-extension enable
end
```

Configure the DHCP server to advertise option 114 with the Captive Portal API URL:

```
config system dhcp server
    edit 1
        set lease-time 300
        set dns-service default
        set default-gateway 10.1.100.1
        set netmask 255.255.255.0
        set interface "port2"
        config ip-range
            edit 1
                set start-ip 10.1.100.2
                set end-ip 10.1.100.20
            next
        end
        config options
            edit 1
                set code 114
                set type string
                set value "https://10.1.100.1/captivity"
            next
        end
    next
end
```

### Results

When the client first connects, its source IP is not yet in the authentication list, so the API reports `captive: true` and returns the login portal URL:

```
fosqa@pc01:~/source$ curl --insecure -H "Accept: application/captive+json"
https://10.1.100.1/captivity
{
  "captive":true,
  "user-portal-url":"https:\/\/10.1.100.1:1003\/portal?login=1"
}
```

<!-- page 263 -->
After the client authenticates, its source IP appears in the authentication list. The API now reports `captive:` `false` and, because session extension is enabled, returns the extend-session URL, the venue info URL, the remaining session time, and `can-extend-session: true`:

```
fosqa@pc01:~/source$ curl --insecure -H "Accept: application/captive+json"
https://10.1.100.1/captivity
{
  "captive":false,
  "user-portal-url":"https:\/\/10.1.100.1:1003\/portal?extend=1",
  "venue-info-url":"https:\/\/www.fortinet.com",
  "seconds-remaining":297,
  "can-extend-session":true
}
```

### Custom captive portal pages

Portal pages are HTML files that can be customized to meet user requirements.

Most of the text and some of the HTML in the message can be changed. Tags are enclosed by double percent signs (%%); most of them should not be changed because they might carry information that the FortiGate unit needs. For information about customizing replacement messages, see Modifying replacement messages on page 4376.

The images on the pages can be replaced. For example, your organization's logo can replace the Fortinet logo. For information about uploading and using new images in replacement messages, see Replacement message images on page 4378.

The following pages are used by captive portals:

| **Page** | **Description** |
|---|---|
| **Login Page** | Requests user credentials. The *%%QUESTION%%* tag provides the *Please enter the required* *information to continue.* text. This page is shown to users that are trying to log in when *User access* is set to *Restricted to Groups*. |
| **Login Failed Page** | Reports that incorrect credentials were entered, and requests correct credentials. The *%%FAILED_MESSAGE%%* tag provides the *Firewall authentication* *failed. Please try again.* text. |
| **Disclaimer Page** | A statement of the legal responsibilities of the user and the host organization that the user must agree to before proceeding. This page is shown users that are trying to log in when *User access* is set to *Allow all*. |
| **Declined Disclaimer Page** | Shown if the user does not agree to the statement on the Disclaimer page. Access is denied until the user agrees to the disclaimer. |

<!-- page 264 -->

### Configuring a FortiGate interface to act as an 802.1X supplicant

A FortiGate interface can be configured to act as a 802.1X supplicant. The settings can be enabled on the network interface in the CLI. The EAP authentication method can be either PEAP or TLS using a user certificate.

```
config system interface
    edit <interface>
        set eap-supplicant {enable | disable}
        set eap-method {peap | tls}
        set eap-identity <identity>
        set eap-password <password>
        set eap-ca-cert <CA_cert>
        set eap-user-cert <user_cert>
    next
end
```

### Example

In this example, the FortiGate connects to an L3 switch that is not physically secured. All devices that connect to the internet through the L3 switch must be authenticated with 802.1X on the switch port by either a username and password (PEAP), or a user certificate (TLS). Configuration examples for both EAP authentication methods on port33 are shown.

**To configure EAP authentication with PEAP:**

**1.** Configure the interface:

```
config system interface
    edit "port33"
        set vdom "vdom1"
        set ip 7.7.7.2 255.255.255.0
        set allowaccess ping https ssh snmp http telnet fgfm radius-acct probe-response fabric
        set stpforward enable
        set type physical
        set snmp-index 42
        set eap-supplicant enable
        set eap-method peap
        set eap-identity "test1"
        set eap-password **********
    next
end
```

**2.** Verify the interface's PEAP authentication details:

<!-- page 265 -->

```
# diagnose test app eap_supp 2
Interface: port33
status:Authorized
method: PEAP
identity: test1
ca_cert:
client_cert:
private_key:
last_eapol_src =70:4c:a5:3b:0b:c6
```

Traffic is able to pass because the status is authorized.

**To configure EAP authentication with TLS:**

**1.** Configure the interface:

```
config system interface
    edit "port33"
        set vdom "vdom1"
        set ip 7.7.7.2 255.255.255.0
        set allowaccess ping https ssh snmp http telnet fgfm radius-acct probe-response fabric
        set stpforward enable
        set type physical
        set snmp-index 42
        set eap-supplicant enable
        set eap-method tls
        set eap-identity "test2@fortiqa.net"
        set eap-ca-cert "root_G_CA_Cert_1.cer"
        set eap-user-cert "root_eap_client_global.cer"
    next
end
```

**2.** Verify the interface's TLS authentication details:

```
# diagnose test application eap_supp 2
Interface: port33
status:Authorized
method: TLS
identity: test2@fortiqa.net
ca_cert: /etc/cert/ca/root_G_CA_Cert_1.cer
client_cert: /etc/cert/local/root_eap_client_global.cer
private_key: /etc/cert/local/root_eap_client_global.key
last_eapol_src =70:4c:a5:3b:0b:c6
```

Traffic is able to pass because the status is authorized.

### Auto speed negotiation for 10G Base-T on FortiGate 100xF devices

Auto speed negotiation on the 10G Base-T interface allows the 1G/10G copper ports on the FortiGate 100xF devices to automatically handle both 1G and 10G speeds and duplex settings, eliminating the need for manual adjustments.

<!-- page 266 -->

```
config system interface
    edit "port1"
        set speed auto
    next
end
```

### Example

- When the peer uses 1G and the speed is the default value:

```
config system interface
    edit "port1"
        set vdom "root"
        set type physical
        set speed 10000auto
    next
end
```

The port is down because of the different speeds:

```
# get sys int physical port1
== [onboard]
        ==[port1]
                mode: static
                ip: 0.0.0.0 0.0.0.0
                ipv6: ::/0
                status: down
                speed: n/a
                FEC: none
                FEC_cap: {none}
```

- After the speed is set to auto:

```
config system interface
    edit "port1"
        set speed auto
    next
end
```

The port is up and auto negotiates to the correct speed and duplex setting:

```
# get sys int physical port1
== [onboard]
        ==[port1]
                mode: static
                ip: 0.0.0.0 0.0.0.0
                ipv6: ::/0
                status: up
                speed: 1000Mbps (Duplex: full)
                FEC: none
                FEC_cap: {none}
```

<!-- page 267 -->
### Customizable CoS marking for locally generated ARP packets

FortiGate supports 802.1p class of service (CoS) markings (cos0-cos7) for locally generated ARP packets, allowing customers to align ARP traffic with network QoS policies and constraints.

**To set the CoS in VLAN tag for outgoing ARP packets:**

```
config system interface
     edit <interface>
        set arp-egress-cos {cos0 | cos1 | cos2 | cos3 | cos4 | cos5 | cos6 | cos7}
    next
end
```

### Example

A FortiGate and PC are both configured to be in VLAN66. The FortiGate VLAN interface is configured to send ARP packets with a CoS marking of 7, denoting the Network Control priority level.

**To test the CoS markings in locally generated ARP packets:**

**1.** Configure the interface on the FortiGate:

```
config system interface
     edit "v6"
        set vdom "root"
        set ip 16.1.1.1 255.255.255.0
        set allowaccess ping
        set arp-egress-cos cos7
        set snmp-index 40
        set ip-managed-by-fortiipam disable
        set interface "port6"
        set vlanid 66
    next
end
```

**2.** Configure the PC network:

```
~$ sudo cat /etc/netplan/01-network-manager-all.yaml
...
  vlans:
    vlan66:
      id: 66
      link: ens160
      addresses:
        - 16.1.1.66/24
```

**3.** Ping the FortiGate from the PC:

<!-- page 268 -->

```
fosqa@fosqa-Cos:~$ ping 16.1.1.1 -c 2
PING 16.1.1.1 (16.1.1.1) 56(84) bytes of data.
64 bytes from 16.1.1.1: icmp_seq=1 ttl=255 time=0.193 ms
64 bytes from 16.1.1.1: icmp_seq=2 ttl=255 time=0.117 ms
--- 16.1.1.1 ping statistics ---
2 packets transmitted, 2 received, 0% packet loss, time 1038ms
rtt min/avg/max/mdev = 0.117/0.155/0.193/0.038 ms
```

**4.** Do a packet capture on the PC: An ARP request sent from the FortiGate sets its priority to `Network Control (7)` inside the VLAN header:

```
fosqa@fosqa-Cos:~$ sudo tshark -i ens160 -Y "vlan" -V
Running as user "root" and group "root". This could be dangerous.
Capturing on 'ens160'
...
Frame 2: 64 bytes on wire (512 bits), 64 bytes captured (512 bits) on interface ens160, id 0
    Section number: 1
    Interface id: 0 (ens160)
        Interface name: ens160
    Encapsulation type: Ethernet (1)
    Arrival Time: Sep 15, 2025 16:53:41.041847718 PDT
    UTC Arrival Time: Sep 15, 2025 23:53:41.041847718 UTC
    Epoch Arrival Time: 1757980421.041847718
    [Time shift for this packet: 0.000000000 seconds]
    [Time delta from previous captured frame: 0.000111729 seconds]
    [Time delta from previous displayed frame: 0.000111729 seconds]
    [Time since reference or first frame: 0.000111729 seconds]
    Frame Number: 2
    Frame Length: 64 bytes (512 bits)
    Capture Length: 64 bytes (512 bits)
    [Frame is marked: False]
    [Frame is ignored: False]
    [Protocols in frame: eth:ethertype:vlan:ethertype:arp]
Ethernet II, Src: Fortinet_15:08:99 (94:f3:92:15:08:99), Dst: Broadcast (ff:ff:ff:ff:ff:ff)
    Destination: Broadcast (ff:ff:ff:ff:ff:ff)
        Address: Broadcast (ff:ff:ff:ff:ff:ff)
        .... ..1. .... .... .... .... = LG bit: Locally administered address (this is NOT the
factory default)
        .... ...1 .... .... .... .... = IG bit: Group address (multicast/broadcast)
    Source: Fortinet_15:08:99 (94:f3:92:15:08:99)
        Address: Fortinet_15:08:99 (94:f3:92:15:08:99)
        .... ..0. .... .... .... .... = LG bit: Globally unique address (factory default)
        .... ...0 .... .... .... .... = IG bit: Individual address (unicast)
    Type: 802.1Q Virtual LAN (0x8100)
802.1Q Virtual LAN, PRI: 7, DEI: 0, ID: 66
    111. .... .... .... = Priority: Network Control (7)
    ...0 .... .... .... = DEI: Ineligible
    .... 0000 0100 0010 = ID: 66
    Type: ARP (0x0806)
    Padding: 0000000000000000000000000000
    Trailer: 00000000
Address Resolution Protocol (request)
    Hardware type: Ethernet (1)
    Protocol type: IPv4 (0x0800)
    Hardware size: 6
    Protocol size: 4
    Opcode: request (1)
    Sender MAC address: Fortinet_15:08:99 (94:f3:92:15:08:99)
    Sender IP address: 16.1.1.1
    Target MAC address: 00:00:00_00:00:00 (00:00:00:00:00:00)
    Target IP address: 16.1.1.66
```

<!-- page 269 -->
An ARP reply sent by the FortiGate in response to the PC's ARP also sets its priority to `Network Control` `(7)`:

```
Frame 8: 64 bytes on wire (512 bits), 64 bytes captured (512 bits) on interface ens160, id 0
    Section number: 1
    Interface id: 0 (ens160)
        Interface name: ens160
    Encapsulation type: Ethernet (1)
    Arrival Time: Sep 15, 2025 16:53:46.239793531 PDT
    UTC Arrival Time: Sep 15, 2025 23:53:46.239793531 UTC
    Epoch Arrival Time: 1757980426.239793531
    [Time shift for this packet: 0.000000000 seconds]
    [Time delta from previous captured frame: 0.000082934 seconds]
    [Time delta from previous displayed frame: 0.000082934 seconds]
    [Time since reference or first frame: 5.198057542 seconds]
    Frame Number: 8
    Frame Length: 64 bytes (512 bits)
    Capture Length: 64 bytes (512 bits)
    [Frame is marked: False]
    [Frame is ignored: False]
    [Protocols in frame: eth:ethertype:vlan:ethertype:arp]
Ethernet II, Src: Fortinet_15:08:99 (94:f3:92:15:08:99), Dst: VMware_7c:6c:08
(00:0c:29:7c:6c:08)
    Destination: VMware_7c:6c:08 (00:0c:29:7c:6c:08)
        Address: VMware_7c:6c:08 (00:0c:29:7c:6c:08)
        .... ..0. .... .... .... .... = LG bit: Globally unique address (factory default)
        .... ...0 .... .... .... .... = IG bit: Individual address (unicast)
    Source: Fortinet_15:08:99 (94:f3:92:15:08:99)
        Address: Fortinet_15:08:99 (94:f3:92:15:08:99)
        .... ..0. .... .... .... .... = LG bit: Globally unique address (factory default)
        .... ...0 .... .... .... .... = IG bit: Individual address (unicast)
    Type: 802.1Q Virtual LAN (0x8100)
802.1Q Virtual LAN, PRI: 7, DEI: 0, ID: 66
    111. .... .... .... = Priority: Network Control (7)
    ...0 .... .... .... = DEI: Ineligible
    .... 0000 0100 0010 = ID: 66
    Type: ARP (0x0806)
    Padding: 0000000000000000000000000000
    Trailer: 00000000
Address Resolution Protocol (reply)
    Hardware type: Ethernet (1)
    Protocol type: IPv4 (0x0800)
    Hardware size: 6
    Protocol size: 4
    Opcode: reply (2)
    Sender MAC address: Fortinet_15:08:99 (94:f3:92:15:08:99)
    Sender IP address: 16.1.1.1
    Target MAC address: VMware_7c:6c:08 (00:0c:29:7c:6c:08)
    Target IP address: 16.1.1.66
```

<!-- page 270 -->
### Proxy ARP on VLAN interface

Proxy ARP address ranges for VLAN type interfaces can be added with the GUI.

In a micro-segmentation scenario, you can enable blocking intra-VLAN traffic on a FortiSwitch and utilize proxy ARP and firewall policy to define which hosts are allowed to respond to each other. See Blocking intra-VLAN traffic.

Administrators can use the proxy ARP configuration option in a VLAN interface to create, edit, and delete these address ranges.

**To configure:**

**1.** Go to *Network > Interfaces* and edit a VLAN interface to enable Proxy ARP.

**2.** Click *Create New* in the *Proxy ARP* table to add or edit an IP address range.

<!-- page 271 -->

## Physical interface

A FortiGate has several physical interfaces that can connect to Ethernet or optical cables. Depending on the FortiGate model, it can have a varying combination of Ethernet, small form-factor pluggable (SFP), and enhanced small form-factor pluggable (SFP+) interfaces.

The port names, as labeled on the FortiGate, appear in the interfaces list on the *Network > Interfaces* page. Hover the cursor over a port to view information, such as the name and the IP address.

Refer to Configuring an interface for basic GUI and CLI configuration steps.

For information about SFP/SFP+ interfaces, see:

- Transceiver status information for SFP and SFP+ interfaces on page 271

- GPON support for FortiGates with SFP/SFP+ ports on page 272

### Transceiver status information for SFP and SFP+ interfaces

Transceiver status information for SFP and SFP+ interfaces installed on the FortiGate can be displayed in the GUI and CLI. For example, the type, vendor name, part number, serial number, and port name. The CLI output includes additional information that can be useful for diagnosing transmission problems, such as the temperature, voltage, and optical transmission power.

**To view transceiver status information in the GUI:**

**1.** Go to *Network > Interfaces*. The *Transceiver* column is visible in the table, which displays the transceiver vendor name and part number. **2.** Hover the cursor over a transceiver to view more information.

<!-- page 272 -->

**To view transceiver status information in the CLI:**

```
# get system interface transceiver
Interface port9 - SFP/SFP+
  Vendor Name
               :
                            FINISAR CORP.
  Part No.
               :
                            FCLF-8521-3
  Serial No.
               :
                            PMS***
Interface port10 - Transceiver is not detected.
Interface port11 - SFP/SFP+
  Vendor Name
               :
                            QNC
  Part No.
               :
                            LCP-1250RJ3SRQN
  Serial No.
               :
                            QNDT****
Interface port12 - SFP/SFP+
  Vendor Name
               :
                            QNC
  Part No.
               :
                            LCP-1250RJ3SRQN
  Serial No.
               :
                            QNDT****
Interface s1 - SFP/SFP+
  Vendor Name
               :
                            JDSU
  Part No.
               :
                            PLRXPLSCS4322N
  Serial No.
               :
                            CB26U****
Interface s2 - SFP/SFP+
  Vendor Name
               :
                            JDSU
  Part No.
               :
                            PLRXPLSCS4321N
  Serial No.
               :
                            C825U****
Interface vw1 - Transceiver is not detected.
Interface vw2 - Transceiver is not detected.
Interface x1 - SFP/SFP+
  Vendor Name
               :
                            Fortinet
  Part No.
               :
                            LCP-10GRJ3SRFN
  Serial No.
               :
                            19090910****
Interface x2 - Transceiver is not detected.
                                       Optical
                                                   Optical
                                                                Optical
SFP/SFP+
             Temperature
                          Voltage
                                       Tx Bias
                                                   Tx Power
                                                                Rx Power
Interface
             (Celsius)
                          (Volts)
                                       (mA)
                                                   (dBm)
                                                                (dBm)
------------ ------------ ------------ ------------ ------------ ------------
port9
              N/A
                           N/A
                                        N/A
                                                    N/A
                                                                 N/A
port11
              N/A
                           N/A
                                        N/A
                                                    N/A
                                                                 N/A
port12
              N/A
                           N/A
                                        N/A
                                                    N/A
                                                                 N/A
s1
              38.3
                           3.35
                                        6.80
                                                    -2.3
                                                                 -3.2
s2
              42.1
                           3.34
                                        7.21
                                                    -2.3
                                                                 -3.0
x1
              N/A
                           N/A
                                        N/A
                                                    N/A
                                                                 N/A
  ++ : high alarm, + : high warning, - : low warning, -- : low alarm, ? : suspect.
```

### GPON support for FortiGates with SFP/SFP+ ports

FortiGates with SFP/SFP+ ports support Gigabit Passive Optical Network (GPON) transceivers, enabling the firewall to operate directly as an ONU (Optical Network Unit) and allowing deployment in fiber-based access networks. This allows customers transitioning from legacy DSL infrastructure to adopt widely used GPON technology, improving interoperability and easing migration.

Use the following diagnose commands:

<!-- page 273 -->

| **Command** | **Description** |
|---|---|
| `diagnose gpon config loid [interface] [loid]` `[password]` | Configure Logical Identifier (LOID) username and password. |
| `diagnose gpon sysinfo [interface]` | Show transceiver system information. |
| `diagnose gpon state [interface]` | Show SFP GPON connection state. |
| `diagnose gpon traffic-stats [interface]` | Show SFP GPON traffic statistics. |
| `diagnose gpon reboot [interface]` | Reboot transceiver. |

**To detect a GPON transceiver:**

```
# get system interface transceiver sfp1
Interface sfp1 - SFP/SFP+/SFP28, 1000BASE-LX
  Diagnostics
               :
                            temperature, voltage, Tx bias, Rx power (avg), Tx power
  Vendor Name
               :
                            FORTINET
  Part No.
               :
                            WST-SFP-GPAU2MIF
  Serial No.
               :
                            TK5ANK0006
  Measurement
               Unit
                            Value
                                         High Alarm
                                                     High Warning Low Warning
                                                                               Low Alarm
  ------------ ------------ ------------ ------------ ------------ ------------ ------------
  Temperature
               (Celsius)
                             45.8
                                          88.0
                                                      85.0
                                                                  -40.0
                                                                               -45.0
  Voltage
               (Volts)
                             3.34
                                          3.60
                                                      3.47
                                                                   3.00
                                                                                2.90
  Tx Bias
               (mA)
                            14.49
                                         60.00
                                                     55.00
                                                                   0.00
                                                                                0.00
  Rx Power Avg (dBm)
                             -9.2
                                          -7.0
                                                      -8.0
                                                                  -28.5
                                                                               -29.6
  Tx Power
               (dBm)
                              1.3
                                           6.5
                                                       5.5
                                                                   -0.5
                                                                                -1.0
  ++ : high alarm, + : high warning, - : low warning, -- : low alarm, ? : suspect.
```

**To check the GPON system information:**

```
# diagnose gpon sysinfo sfp1
Mac Address: 80:A5:79:50:11:1D
Model Name: WST-SFP-GPAU2MIF
Vendor: FORTINET
Hardware Version: V1.0
Software Version: V1.2.4
Gpon SN: TK5ANK0006
```

**To check the GPON state:**

```
# diagnose gpon state sfp1
State codes: O1 - Initial, O2 - Standby, O3 - Serial-Number, O4 - Ranging
             O5 - Operation, O6 - POPUP, O7 - Emergency-Stop
los = 0
state = O5
fec = 1
```

<!-- page 274 -->
**To check GPON traffic statistics:**

```
# diagnose gpon traffic-stats sfp1
dsDropEvents = 0
usDropEvents = 0
dsOcts = 14395972
usOcts = 34376
dsPkts = 224922
usPkts = 669
dsBcastPkts = 0
usBcastPkts = 0
dsMcastPkts = 0
usMcastPkts = 0
dsCrcErrPkts = 0
usCrcErrPkts = 0
dsUnderSzPkts = 0
usUnderSzPkts = 0
dsOverSzPkts = 0
usOverSzPkts = 0
dsFragments = 0
usFragments = 0
dsJabbers = 0
usJabbers = 0
dsPkts_l64 = 0
dsPkts_64_127 = 224920
dsPkts_128_255 = 0
dsPkts_256_511 = 2
dsPkts_512_1023 = 0
dsPkts_1024_1518 = 0
usPkts_l64 = 0
usPkts_64_127 = 0
usPkts_128_255 = 0
usPkts_256_511 = 2
usPkts_512_1023 = 0
usPkts_1024_1518 = 0
dsDiscards = 0
usDiscards = 0
dsErr = 0
usErr = 0
```

### OBM USB serial console support for FGR-70F/70G series

The FGR-70F/70G series platforms support out-of-band serial management (OBM) through USB-to-serial cable and an OBM console. A maximum of four devices are supported for remote control.

Using the `execute obm-console` command, administrators can redirect the FortiGate's OBM USB port to a serial connection with a controlled device, such as a FortiSwitch or another FortiGate, eliminating the need for an external console server. The FortiGate acts as a serial redirector, presenting the connected USB-serial ports as selectable ttyUSB devices and allowing the administrator to choose a baud rate before establishing the console session.

<!-- page 275 -->

### CLI syntax

```
# execute obm-console
```

| **Parameter** | **Description** |
|---|---|
| Port selection | Interactive prompt to select a connected USB-serial port. |
| Baudrate selection | Interactive prompt to select the serial baud rate, 9600, 19200, 38400, 57600, 115200, or Other (9600–115200). |
| CTRL+X | Exit the OBM console session and return to the FortiGate CLI |

The `execute obm-console` command launches an interactive serial redirector. Upon execution, it enumerates connected USB-serial devices, displays them as a numbered list, and prompts the administrator to select a port and baud rate. After the session is established, pressing `CTRL+X` returns control to the FortiGate CLI. The session also auto-exits after three minutes of inactivity.

### Scope and limitations

- This feature is initially available on FGR-70F and FGR-70G series models.

- Up to four USB-serial ports are supported simultaneously.

### Example

In this example, the FGR-70F is connected by four console cables to four downstream, controlled devices. Using the OBM console, administrators can select a port and baud rate to establish a serial session with connected devices and log in.

**To use the OBM console:**

**1.** On the FortiGate Rugged 70F, run the `execute obm-console` command and choose the device/port. This example uses `4` to choose device `ttyUSB6`.

```
# execute obm-console
Welcome to OBM console - Serial Redirector.
There are 4 devices/ports connected.
Please choose one from the list below:
1. ttyUSB3
2. ttyUSB4
3. ttyUSB5
4. ttyUSB6
4
```

**2.** Choose a baud rate. This example uses `1` to select a baud rate of `9600`.

```
Please choose the baudrate from list below:
1. 9600
2. 19200
3. 38400
4. 57600
5. 115200
6. Other baudrate (9600-115200)
1
Enter to continue or CTRL+X to go back to FortiGate Console.
```

<!-- page 276 -->
You can also use `Other` to manually enter the correct baud rate:

```
# execute obm-console
Welcome to OBM console - Serial Redirector.
...
Please choose the baudrate from list below:
1. 9600
2. 19200
3. 38400
4. 57600
5. 115200
6. Other baudrate (9600-115200)
6
Please enter the baudrate:
9600
Enter to continue or CTRL+X to go back to FortiGate Console
```

**3.** Press `Enter` to establish the serial session to the controlled device (`ttyUSB6`), and then log in. If you choose the wrong baud rate, there is no response after pressing `Enter`.

```
FGR-60F-3G4G-F6T5WU login: admin
Password:
Verifying password...
Welcome!
Input 'CTRL+X' could quit login.
```

**4.** After completing work on the controlled device, press `CTRL+X` to exit the session and return control to the FortiGate CLI. After three minutes of inactivity, the console automatically exists. **5.** Run the `execute obm-console` command again to choose a different device/port.

## VLAN

Virtual local area networks (VLANs) multiply the capabilities of your FortiGate and can also provide added network security. VLANs use ID tags to logically separate devices on a network into smaller broadcast domains. These smaller domains forward packets only to devices that are part of that VLAN domain. This reduces traffic and increases network security.

<!-- page 277 -->

### VLANs in NAT mode

In NAT mode, the FortiGate unit functions as a layer-3 device. In this mode, the FortiGate unit controls the flow of packets between VLANs and can also remove VLAN tags from incoming VLAN packets. The FortiGate unit can also forward untagged packets to other networks such as the Internet.

In NAT mode, the FortiGate unit supports VLAN trunk links with IEEE 802.1Q-compliant switches or routers. The trunk link transports VLAN-tagged packets between physical subnets or networks. When you add VLAN subinterfaces to the FortiGate's physical interfaces, the VLANs have IDs that match the VLAN IDs of packets on the trunk link. The FortiGate unit directs packets with VLAN IDs to subinterfaces with matching IDs.

You can define VLAN subinterfaces on all FortiGate physical interfaces. However, if multiple virtual domains are configured on the FortiGate unit, you only have access to the physical interfaces on your virtual domain. The FortiGate unit can tag packets leaving on a VLAN subinterface. It can also remove VLAN tags from incoming packets and add a different VLAN tag to outgoing packets.

Normally in VLAN configurations, the FortiGate unit's internal interface is connected to a VLAN trunk, and the external interface connects to an Internet router that is not configured for VLANs. In this configuration, the FortiGate unit can apply different policies for traffic on each VLAN interface connected to the internal interface, which results in less network traffic and better security.

### Sample topology

In this example, two different internal VLAN networks share one interface on the FortiGate unit and share the connection to the Internet. This example shows that two networks can have separate traffic streams while sharing a single interface. This configuration can apply to two departments in a single company or to different companies.

There are two different internal network VLANs in this example. VLAN_100 is on the 10.1.1.0/255.255.255.0 subnet, and VLAN_200 is on the 10.1.2.0/255.255.255.0 subnet. These VLANs are connected to the VLAN switch.

The FortiGate internal interface connects to the VLAN switch through an 802.1Q trunk. The internal interface has an IP address of 192.168.110.126 and is configured with two VLAN subinterfaces (VLAN_100 and VLAN_ 200). The external interface has an IP address of 172.16.21.2 and connects to the Internet. The external interface has no VLAN subinterfaces.

When the VLAN switch receives packets from VLAN_100 and VLAN_200, it applies VLAN ID tags and forwards the packets of each VLAN both to local ports and to the FortiGate unit across the trunk link. The FortiGate unit has policies that allow traffic to flow between the VLANs, and from the VLANs to the external network.

<!-- page 278 -->

### Sample configuration

In this example, both the FortiGate unit and the Cisco 2950 switch are installed and connected and basic configuration has been completed. On the switch, you need access to the CLI to enter commands. No VDOMs are enabled in this example.

General configuration steps include:

**1.** Configure the external interface. **2.** Add two VLAN subinterfaces to the internal network interface. **3.** Add firewall addresses and address ranges for the internal and external networks. **4.** Add security policies to allow:

- the VLAN networks to access each other.

- the VLAN networks to access the external network.

**To configure the external interface:**

```
config system interface
    edit external
        set mode static
        set ip 172.16.21.2 255.255.255.0
    next
end
```

**To add VLAN subinterfaces:**

```
config system interface
    edit VLAN_100
        set vdom root
        set interface internal
        set type vlan
        set vlanid 100
        set mode static
        set ip 10.1.1.1 255.255.255.0
        set allowaccess https ping
    next
    edit VLAN_200
        set vdom root
        set interface internal
        set type vlan
        set vlanid 200
        set mode static
        set ip 10.1.2.1 255.255.255.0
        set allowaccess https ping
    next
end
```

<!-- page 279 -->
**To add the firewall addresses:**

```
config firewall address
    edit VLAN_100_Net
        set type ipmask
        set subnet 10.1.1.0 255.255.255.0
    next
    edit VLAN_200_Net
        set type ipmask
        set subnet 10.1.2.0 255.255.255.0
    next
end
```

**To add security policies:**

Policies 1 and 2 do not need NAT enabled, but policies 3 and 4 do need NAT enabled.

```
config firewall policy
    edit 1
        set srcintf VLAN_100
        set srcaddr VLAN_100_Net
        set dstintf VLAN_200
        set dstaddr VLAN_200_Net
        set schedule always
        set service ALL
        set action accept
        set nat disable
        set status enable
    next
    edit 2
        set srcintf VLAN_200
        set srcaddr VLAN_200_Net
        set dstintf VLAN_100
        set dstaddr VLAN_100_Net
        set schedule always
        set service ALL
        set action accept
        set nat disable
        set status enable
    next
    edit 3
        set srcintf VLAN_100
        set srcaddr VLAN_100_Net
        set dstintf external
        set dstaddr all
        set schedule always
        set service ALL
        set action accept
        set nat enable
        set status enable
    next
    edit 4
        set srcintf VLAN_200
        set srcaddr VLAN_200_Net
        set dstintf external
        set dstaddr all
        set schedule always
        set service ALL
        set action accept
        set nat enable
        set status enable
    next
end
```

<!-- page 280 -->
### VLANs in transparent mode

In transparent mode, the FortiGate unit behaves like a layer-2 bridge but can still provide services such as antivirus scanning, web filtering, spam filtering, and intrusion protection to traffic. Some limitations of transparent mode is that you cannot use Agentless VPN, PPTP/L2TP VPN, DHCP server, or easily perform NAT on traffic. The limits in transparent mode apply to IEEE 802.1Q VLAN trunks passing through the unit.

You can insert the FortiGate unit operating in transparent mode into the VLAN trunk without making changes to your network. In a typical configuration, the FortiGate unit internal interface accepts VLAN packets on a VLAN trunk from a VLAN switch or router connected to internal network VLANs. The FortiGate external interface forwards VLAN-tagged packets through another VLAN trunk to an external VLAN switch or router and on to external networks such as the Internet. You can configure the unit to apply different policies for traffic on each VLAN in the trunk.

To pass VLAN traffic through the FortiGate unit, you add two VLAN subinterfaces with the same VLAN ID, one to the internal interface and the other to the external interface. You then create a security policy to permit packets to flow from the internal VLAN interface to the external VLAN interface. If required, create another security policy to permit packets to flow from the external VLAN interface to the internal VLAN interface. Typically in transparent mode, you do not permit packets to move between different VLANs. Network protection features such as spam filtering, web filtering, and anti-virus scanning, are applied through the UTM profiles specified in each security policy, enabling very detailed control over traffic.

When the FortiGate unit receives a VLAN-tagged packet on a physical interface, it directs the packet to the VLAN subinterface with the matching VLAN ID. The VLAN tag is removed from the packet and the FortiGate unit then applies security policies using the same method it uses for non-VLAN packets. If the packet exits the FortiGate unit through a VLAN subinterface, the VLAN ID for that subinterface is added to the packet and the packet is sent to the corresponding physical interface.

### Sample topology

In this example, the FortiGate unit is operating in transparent mode and is configured with two VLANs: one with an ID of 100 and the other with ID 200. The internal and external physical interfaces each have two VLAN subinterfaces, one for VLAN_100 and one for VLAN_200.

The IP range for the internal VLAN_100 network is 10.100.0.0/255.255.0.0, and for the internal VLAN_200 network is 10.200.0.0/255.255.0.0.

The internal networks are connected to a Cisco 2950 VLAN switch which combines traffic from the two VLANs onto one in the FortiGate unit's internal interface. The VLAN traffic leaves the FortiGate unit on the external

<!-- page 281 -->

network interface, goes on to the VLAN switch, and on to the Internet. When the FortiGate units receives a tagged packet, it directs it from the incoming VLAN subinterface to the outgoing VLAN subinterface for that VLAN.

In this example, we create a VLAN subinterface on the internal interface and another one on the external interface, both with the same VLAN ID. Then we create security policies that allow packets to travel between the VLAN_100_int interface and the VLAN_100_ext interface. Two policies are required: one for each direction of traffic. The same is required between the VLAN_200_int interface and the VLAN_200_ext interface, for a total of four security policies.

### Sample configuration

There are two main steps to configure your FortiGate unit to work with VLANs in transparent mode:

**1.** Add VLAN subinterfaces. **2.** Add security policies.

You can also configure the protection profiles that manage antivirus scanning, web filtering, and spam filtering.

**To add VLAN subinterfaces:**

```
  config system interface
     edit VLAN_100_int
         set type vlan
         set interface internal
         set vlanid 100
     next
     edit VLAN_100_ext
         set type vlan
         set interface external
         set vlanid 100
     next
     edit VLAN_200_int
         set type vlan
         set interface internal
         set vlanid 200
     next
     edit VLAN_200_ext
         set type vlan
         set interface external
         set vlanid 200
    next
end
```

<!-- page 282 -->
**To add security policies:**

```
config firewall policy
    edit 1
        set srcintf VLAN_100_int
        set srcaddr all
        set dstintf VLAN_100_ext
        set dstaddr all
        set action accept
        set schedule always
        set service ALL
    next
    edit 2
        set srcintf VLAN_100_ext
        set srcaddr all
        set dstintf VLAN_100_int
        set dstaddr all
        set action accept
        set schedule always
        set service ALL
    next
    edit 3
        set srcintf VLAN_200_int
        set srcaddr all
        set dstintf VLAN_200_ext
        set dstaddr all
        set action accept
        set schedule always
        set service ALL
    next
    edit 4
        set srcintf VLAN_200_ext
        set srcaddr all
        set dstintf VLAN_200_int
        set dstaddr all
        set action accept
        set schedule always
        set service ALL
    next
end
```

### MAC address configuration

Administrators can manually configure MAC addresses for VLAN and software switch interfaces independently of their parent interfaces.

<!-- page 283 -->

```
config system interface
    edit <name>
        set type {switch | vlan}
        set virtual-mac <xx:xx:xx:xx:xx:xx>
        set macaddr <xx:xx:xx:xx:xx:xx>
    next
end
```

| **Parameter** | **Description** |
|---|---|
| `virtual-mac` `<xx:xx:xx:xx:xx:xx>` | Change the interface's virtual MAC address. |
| `macaddr <xx:xx:xx:xx:xx:xx>` | Change the interface's MAC address. |

### Example

For FortiGate HA clusters (active-active and active-passive), a virtual MAC address can be configured for switch interfaces, for example:

```
config system interface
    edit "name1"
        set vdom "root"
        set type switch
        set virtual-mac 12:23:56:78:90:12
    next
end
```

For FortiGate in stand-alone mode, a MAC address can be configured for both switch and VLAN interfaces, for example:

- MAC address for a switch interface:

```
config system interface
    edit "name1"
        set vdom "root"
        set type switch
        set macaddr 12:34:56:78:90:12
    next
end
```

- MAC address for a VLAN interface:

```
config system interface
    edit "name3"
        set vdom "root"
        set type vlan
        set macaddr 12:34:56:78:90:13
        set interface "port23"
        set vlanid 1000
    next
end
```

<!-- page 284 -->
### Virtual VLAN switch

The hardware switch ports on FortiGate models that support virtual VLAN switches can be used as a layer 2 switch. Virtual VLAN switch mode allows 802.1Q VLANs to be assigned to ports, and the configuration of one interface as a trunk port.

The following FortiGate series are supported in FortiOS 8.0: 40F, 50G, 60F, 70F, 70G, 80F, 90G, 100F, 120G, 200F, 200G, 300E, 400E, 400F, 600F, 700G, 900G, 1100E, 1800F, 2600F, 3000F, 3200F, 3500F, 3700F, 4200F, 4400F, and 4800F. FortiWiFi 60F models are not supported.

The `virtual-switch-vlan` option must be enabled in the CLI to configure VLAN switch mode from the GUI or CLI.

**To enable VLAN switches:**

```
config system global
    set virtual-switch-vlan enable
end
```

After this setting is enabled, any previously configured hardware switches will appear in the *Network >* *Interfaces* page under *VLAN Switch*.

**To enable VLAN switch mode in the GUI:**

**1.** Go to *System > Settings > General*. **2.** In the *System operation settings* section, enable *VLAN switch mode*. **3.** Click *Apply*.

### Basic configurations

Hardware switch ports can be configured as either a VLAN switch port or a trunk port. The available interfaces and allowable VLAN IDs that can be used depend on the FortiGate model. It is recommended to remove ports from the default VLAN switch before you begin configurations.

**To create a new VLAN and assign ports in the GUI:**

**1.** Go to *Network > Interfaces* and click *Create New > Interface*. **2.** Enter a name and configure the following: **a.** Set the *Type* to *VLAN Switch*. **b.** Enter a *VLAN ID*. **c.** Click the *+* and add the *Interface Members*. **d.** Configure the *Address* and *Administrative Access* settings as needed. **3.** Click *OK*.

<!-- page 285 -->

**To create a new VLAN and assign ports in the CLI:**

**1.** Configure the VLAN:

```
config system virtual-switch
    edit "VLAN10"
        set physical-switch "sw0"
        set vlan 10
        config port
            edit "internal1"
            next
            edit "internal2"
            next
        end
    next
end
```

**2.** Configure the VLAN switch interface addressing:

```
config system interface
    edit "VLAN10"
        set vdom "root"
        set ip 192.168.10.99 255.255.255.0
        set allowaccess ping https ssh snmp http fgfm
        set type hard-switch
    next
end
```

**To designate an interface as a trunk port:**

```
config system interface
    edit internal5
        set trunk enable
    next
end
```

### Example 1: HA using a VLAN switch

In this example, two FortiGates in an HA cluster are connected to two ISP routers. Instead of connecting to external L2 switches, each FortiGate connects to each ISP router on the same hardware switch port on the same VLAN. A trunk port connects the two FortiGates to deliver the 802.1Q tagged traffic to the other. A full mesh between the FortiGate cluster and the ISP routers is achieved where no single point of failure will cause traffic disruptions.

<!-- page 286 -->

This example assumes that the HA settings are already configured. The interface and VLAN switch settings are identical between cluster members and synchronized. See HA using a hardware switch to replace a physical switch on page 4695 for a similar example that does not use a VLAN switch.

**To configure the VLAN switches:**

**1.** Configure the ISP interfaces with the corresponding VLAN IDs:

```
config system virtual-switch
    edit "ISP1"
        set physical-switch "sw0"
        set vlan 2951
        config port
            edit "port1"
            next
        end
    next
    edit "ISP2"
        set physical-switch "sw0"
        set vlan 2952
        config port
            edit "port2"
            next
        end
    next
end
```

**2.** Configure the VLAN switch interface addressing:

```
config system interface
    edit "ISP1"
        set vdom "root"
        set ip 192.168.10.99 255.255.255.0
        set allowaccess ping
        set type hard-switch
    next
    edit "ISP2"
        set vdom "root"
        set ip 192.168.20.99 255.255.255.0
        set allowaccess ping
        set type hard-switch
    next
end
```

<!-- page 287 -->
**3.** Designate port15 as the trunk port:

```
config system interface
    edit port15
        set trunk enable
    next
end
```

**4.** Configure firewall policies to allow outgoing traffic on the ISP1 and ISP2 interfaces:

```
config firewall policy
    edit 1
        set srcintf "port11"
        set dstintf "ISP1"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set nat enable
    next
    edit 2
        set srcintf "port11"
        set dstintf "ISP2"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set nat enable
    next
end
```

### Example 2: LAN extension

In this example, two hardware switch ports are assigned VLAN10, and two ports are assigned VLAN20 on FortiGate B. The wan2 interface is designated as the trunk port, and is connected to the upstream FortiGate A. The corresponding VLAN subinterfaces VLAN10 and VLAN20 on the upstream FortiGate allow further access to other networks.

<!-- page 288 -->

The available interfaces and VLAN IDs varies between FortiGate models. The FortiGate B in this example is a 60F model.

**To configure FortiGate B:**

**1.** Configure the VLAN interfaces:

```
config system virtual-switch
    edit "VLAN10"
        set physical-switch "sw0"
        set vlan 10
        config port
            edit "internal1"
            next
            edit "internal2"
            next
        end
    next
    edit "VLAN20"
        set physical-switch "sw0"
        set vlan 20
        config port
            edit "internal3"
            next
            edit "internal4"
            next
        end
    next
end
```

**2.** Configure the VLAN switch interface addressing:

```
config system interface
    edit "VLAN10"
        set vdom "root"
        set ip 192.168.10.99 255.255.255.0
        set allowaccess ping https ssh snmp http fgfm
        set type hard-switch
    next
    edit "VLAN20"
        set vdom "root"
        set ip 192.168.20.99 255.255.255.0
        set allowaccess ping https ssh snmp http fgfm
        set type hard-switch
    next
end
```

**3.** Designate wan2 as the trunk port:

```
config system interface
    edit wan2
        set trunk enable
    next
end
```

<!-- page 289 -->
**To configure FortiGate A:**

**1.** Configure the VLAN subinterfaces:

```
config system interface
    edit "VLAN10"
        set ip 192.168.10.98 255.255.255.0
        set allowaccess ping https ssh
        set role lan
        set interface "dmz"
        set vlanid 10
    next
    edit "VLAN20"
        set ip 192.168.20.98 255.255.255.0
        set allowaccess ping https ssh
        set role lan
        set interface "dmz"
        set vlanid 20
    next
end
```

**2.** Configure the DHCP server on VLAN10:

```
config system dhcp server
    edit 0
        set dns-service default
        set default-gateway 192.168.10.98
        set netmask 255.255.255.0
        set interface "VLAN10 "
        config ip-range
            edit 1
                set start-ip 192.168.10.100
                set end-ip 192.168.10.254
            next
        end
        set timezone-option default
    next
end
```

**3.** Configure firewall policies that allow traffic from the VLAN10 and VLAN20 interfaces to the internet:

```
config firewall policy
    edit 0
        set name "VLAN10-out"
        set srcintf "VLAN10"
        set dstintf "wan1"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set nat enable
    next
    edit 0
        set name "VLAN20-out"
        set srcintf "VLAN20"
        set dstintf "wan1"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set nat enable
    next
end
```

<!-- page 290 -->
**To test the connection:**

**1.** Connect a PC to internal1 on FortiGate B. **2.** Verify that it receives an IP address from FortiGate A’s DHCP server. **3.** From the PC, ping FortiGate B on 192.168.10.99. **4.** Ping FortiGate A on 192.168.10.98. **5.** Connect to the internet. Traffic is allowed by the VLAN10-out policy.

### QinQ 802.1Q in 802.1ad

QinQ (802.1ad) allows multiple VLAN tags to be inserted into a single frame, and can be configured on supported FortiGate devices.

In this example, the customer connects to a provider that uses 802.1ad double-tagging to separate their customer VLANs. The FortiGate connecting to the provider double-tags its frames with an outer provider-tag (S-Tag) and an inner customer-tag (C-Tag).

The customer identifies itself with the provider-tag (S-Tag) 232 and uses the customer-tag (C-Tag) 444 for traffic to its VLAN.

QinQ is not supported on top of hardware switch interfaces.

<!-- page 291 -->

**To configure the interfaces:**

**1.** Configure the interface to the provider that uses the outer tag (S-Tag):

```
config system interface
    edit "vlan-8021ad"
        set vdom "root"
        set vlan-protocol 8021ad
        set device-identification enable
        set role lan
        set snmp-index 47
        set interface "PORT"
        set vlanid 232
    next
end
```

**2.** Configure a dynamic VLAN interface that uses the inner tag (C-Tag):

```
config system interface
    edit "DVLAN"
        set vdom "vdom1"
        set device-identification enable
        set role lan
        set snmp-index 48
        set interface "vlan-8021ad"
        set vlanid 444
    next
end
```

### QinQ 802.1Q in 802.1Q

QinQ (802.1Q in 802.1Q) is supported for FortiGate VM models, where multiple VLAN tags can be inserted into a single frame.

In this example, the FortiGate VM is connected to a provider vSwitch and then a customer switch. The FortiGate encapsulates the frame with an outer 802.1Q tag of VLAN 100 and an inner 802.1Q tag of VLAN 200; port5 is used as the physical port. The provider vSwitch strips the outer tag and forwards traffic to the appropriate customer. Then the customer switch strips the inner tag and forwards the packet to the appropriate customer VLAN.

QinQ is not supported on top of hardware switch interfaces.

<!-- page 292 -->

**To configure the interfaces:**

**1.** Configure the interface to the provider that uses the outer tag:

```
config system interface
    edit "vlan-8021q"
        set vdom "root"
        set device-identification enable
        set role lan
        set interface "port5"
        set vlan-protocol 8021q
        set vlanid 100
    next
end
```

**2.** Configure the interface to the provider that uses the inner tag:

```
config system interface
    edit "vlan-qinq8021q"
        set vdom "root"
        set ip 1.1.1.71 255.255.255.0
        set allowaccess ping https ssh snmp http
        set device-identification enable
        set role lan
        set interface "vlan-8021q"
        set vlanid 200
    next
end
```

**To verify the traffic:**

**1.** From the FortiGate, ping 1.1.1.72:

```
# execute ping 1.1.1.72
PING 1.1.1.72 (1.1.1.72): 56 data bytes
64 bytes from 1.1.1.72: icmp_seq=0 ttl=255 time=0.2 ms
64 bytes from 1.1.1.72: icmp_seq=1 ttl=255 time=0.1 ms
64 bytes from 1.1.1.72: icmp_seq=2 ttl=255 time=0.1 ms
64 bytes from 1.1.1.72: icmp_seq=3 ttl=255 time=0.1 ms
^C
--- 1.1.1.72 ping statistics ---
4 packets transmitted, 4 packets received, 0% packet loss
round-trip min/avg/max = 0.1/0.1/0.2 ms
```

**2.** Verify the packet capture frame header output captured from the FortiGate's port5:

```
Frame 2: 106 bytes on wire (848 bits), 106 bytes captured (848 bits)
Ethernet II, Src: VMware_93:ae:8f (00:50:56:93:ae:8f), Dst: VMware_93:e3:72
(00:50:56:93:e3:72)
    Destination: VMware_93:e3:72 (00:50:56:93:e3:72)
    Source: VMware_93:ae:8f (00:50:56:93:ae:8f)
    Type: 802.1Q Virtual LAN (0x8100)
802.1Q Virtual LAN, PRI: 0, DEI: 0, ID: 100
    000. .... .... .... = Priority: Best Effort (default) (0)
    ...0 .... .... .... = DEI: Ineligible
    .... 0000 0110 0100 = ID: 100
    Type: 802.1Q Virtual LAN (0x8100)
802.1Q Virtual LAN, PRI: 0, DEI: 0, ID: 200
    000. .... .... .... = Priority: Best Effort (default) (0)
    ...0 .... .... .... = DEI: Ineligible
    .... 0000 1100 1000 = ID: 200
    Type: IPv4 (0x0800)
Internet Protocol Version 4, Src: 1.1.1.71, Dst: 1.1.1.72
Internet Control Message Protocol
```

<!-- page 293 -->
The outer tag (first tag) is an 802.1Q tag with VLAN ID 100. The inner tag (second tag) is also an 802.1Q tag with VLAN ID 200.

## Aggregation and redundancy

Link aggregation (IEEE 802.3ad/802.1ax) enables you to bind two or more physical interfaces together to form an aggregated (combined) link. This new link has the bandwidth of all the links combined. If a link in the group fails, traffic is transferred automatically to the remaining interfaces. The only noticeable effect is reduced bandwidth.

This feature is similar to redundant interfaces. The major difference is a redundant interface group only uses one link at a time, where an aggregate link group uses the total bandwidth of the functioning links in the group, up to eight (or more).

An interface is available to be an aggregate interface if:

- It is a physical interface and not a VLAN interface or subinterface.

- It is not already part of an aggregate or redundant interface.

- It is in the same VDOM as the aggregated interface. Aggregate ports cannot span multiple VDOMs.

- It does not have an IP address and is not configured for DHCP or PPPoE.

- It is not referenced in any security policy, VIP, IP Pool, or multicast policy.

- It is not an HA heartbeat interface.

- It is not one of the FortiGate-5000 series backplane interfaces.

When an interface is included in an aggregate interface, it is not listed on the *Network > Interfaces* page. Interfaces still appear in the CLI although configuration for those interfaces do not take affect. You cannot configure the interface individually and it is not available for inclusion in security policies, VIPs, IP pools, or routing.

### Example configuration

This example creates an aggregate interface on a FortiGate-140D POE using ports 3-5 with an internal IP address of 10.1.1.123, as well as the administrative access to HTTPS and SSH.

<!-- page 294 -->

**To create an aggregate interface in the GUI:**

**1.** Go to *Network > Interfaces* and select *Create New > Interface*. **2.** Set *Name* to *aggregate*. **3.** Set *Type* to *802.3ad Aggregate*. **4.** Set *Interface members* to *port4*, *port5*, and *port6*. **5.** Set *Addressing mode* to *Manual*. **6.** Set *IP/Netmask* to *10.1.1.123/24*. **7.** For *Administrative Access*, select *HTTPS* and *SSH*. **8.** Click *OK*.

**To create an aggregate interface in the CLI:**

```
config system interface
    edit "aggregate"
        set vdom "root"
        set ip 10.1.1.123 255.255.255.0
        set allowaccess https ssh
        set type aggregate
        set member "port4" "port5" "port6"
        set snmp-index 45
    next
end
```

### Redundancy

In a redundant interface, traffic only goes over one interface at any time. This differs from an aggregated interface where traffic goes over all interfaces for increased bandwidth. This difference means redundant interfaces can have more robust configurations with fewer possible points of failure. This is important in a fully-meshed HA configuration.

An interface is available to be in a redundant interface if:

- It is a physical interface and not a VLAN interface.

- It is not already part of an aggregated or redundant interface.

- It is in the same VDOM as the redundant interface.

- It does not have an IP address and is not configured for DHCP or PPPoE.

- It has no DHCP server or relay configured on it.

- It does not have any VLAN subinterfaces.

- It is not referenced in any security policy, VIP, or multicast policy.

- It is not monitored by HA.

- It is not one of the FortiGate-5000 series backplane interfaces.

When an interface is included in a redundant interface, it is not listed on the *Network > Interfaces* page. You cannot configure the interface individually and it is not available for inclusion in security policies, VIPs, or routing.

<!-- page 295 -->

### Example configuration

**To create a redundant interface in the GUI:**

**1.** Go to *Network > Interfaces* and select *Create New > Interface*. **2.** Set *Name* to *redundant*. **3.** Set *Type* to *Redundant Interface*. **4.** Set *Interface members* to *port4*, *port5*, and *port6*. **5.** Set *Addressing mode* to *Manual*. **6.** Set *IP/Netmask* to *10.13.101.100/24*. **7.** For *Administrative Access*, select *HTTPS* and *SSH*. **8.** Click *OK*.

**To create a redundant interface in the CLI:**

```
config system interface
    edit "redundant"
        set vdom "root"
        set ip 10.13.101.100 255.255.255.0
        set allowaccess https http
        set type redundant
        set member "port4" "port5" "port6"
        set snmp-index 9
    next
end
```

### Enhanced hashing for LAG member selection

FortiGate models that have an internal switch that supports modifying the distribution algorithm can use enhanced hashing to help distribute traffic evenly, or load balance, across links on the Link Aggregation (LAG) interface.

The enhanced hashing algorithm is based on a 5-tuple of the IP protocol, source IP address, destination IP address, source port, and destination port.

Different computation methods allow for more variation in the load balancing distribution, in case one algorithm does not distribute traffic evenly between links across different XAUIs. The available methods are:

| **xor16** | Use the XOR operator to make a 16 bit hash. |
|---|---|
| **xor8** | Use the XOR operator to make an 8 bit hash. |
| **xor4** | Use the XOR operator to make a 4 bit hash. |
| **crc16** | Use the CRC-16-CCITT polynomial to make a 16 bit hash. |

The following NP6 non-service FortiGate models support this feature: 1500D, 1500DT, 3000D, 3100D, 3200D, 3700D, and 5001D.

<!-- page 296 -->

**To configure the enhanced hashing:**

```
config system npu
    set lag-out-port-select {enable | disable}
    config sw-eh-hash
        set computation {xor4 | xor8 | xor16 | crc16}
        set ip-protocol {include | exclude}
        set source-ip-upper-16 {include | exclude}
        set source-ip-lower-16 {include | exclude}
        set destination-ip-upper-16 {include | exclude}
        set destination-ip-lower-16 {include | exclude}
        set source-port {include | exclude}
        set destination-port {include | exclude}
        set netmask-length {0 - 32}
    end
end
```

For example, to use XOR16 and include all of the fields in the 5-tuple to compute the link in the LAG interface that the packet is distributed to:

```
config system npu
    set lag-out-port-select enable
    config sw-eh-hash
        set computation xor16
        set ip-protocol include
        set source-ip-upper-16 include
        set source-ip-lower-16 include
        set destination-ip-upper-16 include
        set destination-ip-lower-16 include
        set source-port include
        set destination-port include
        set netmask-length 32
    end
end
```

### LAG interface status signals to peer device

FortiGate can signal LAG (link aggregate group) interface status to the peer device. If the number of available links in the LAG on the FortiGate falls below the configured minimum number of links (`min-links`), the LAG interface goes down on both the FortiGate and the peer device.

When the minimum number of links is satisfied again, the LAG interface automatically resumes operation on both the FortiGate and the peer device. While the LAG interface is down, interface members are in the Link Aggregation Control Protocol (LACP) MUX state of *Waiting*.

### Example

In this example, the LAG interface is configured on FGT_A and peered with FGT_B.

<!-- page 297 -->

**To verify the configuration:**

**1.** On FGT_A, check the minimum number of links for the LAG interface named test_agg1. In the following example, `set min-links 1` indicates that a minimum of one alive interface member is required to keep the LAG interface up.

```
# show
config system interface
    edit "test_agg1"
        set vdom "vdom1"
        set ip 11.1.1.1 255.255.255.0
        set allowaccess ping https
        set type aggregate
        set member "port7" "port8" "port9"
        set device-identification enable
        set lldp-transmission enable
        set role lan
        set snmp-index 41
        set min-links 1
    next
end
```

**2.** Change the status of port9 to down.

```
config system interface
    edit port9
        set status down
    next
end
```

**3.** On FGT_A, test the LAG interface named test_agg1. The status is up for test_agg1 interface because two interface members (port7 and port8) are up, and only one interface member (port9) is down.

```
# diagnose netlink aggregate name test_agg1
LACP flags: (A|P)(S|F)(A|I)(I|O)(E|D)(E|D)
(A|P) - LACP mode is Active or Passive
(S|F) - LACP speed is Slow or Fast
(A|I) - Aggregatable or Individual
(I|O) - Port In sync or Out of sync
(E|D) - Frame collection is Enabled or Disabled
(E|D) - Frame distribution is Enabled or Disabled
status: up
npu: y
flush: n
asic helper: y
oid: 72
ports: 3
link-up-delay: 50ms
min-links: 1
ha: master
distribution algorithm: L4
LACP mode: active
LACP speed: slow
LACP HA: enable
aggregator ID: 1
actor key: 17
actor MAC address: d4:76:a0:01:e0:44
partner key: 17
partner MAC address: d4:76:a0:01:e8:1e
member: port7
  index: 0
  link status: up
  link failure count: 1
  permanent MAC addr: d4:76:a0:01:e0:44
  LACP state: established
  LACPDUs RX/TX: 4/17
  actor state: ASAIEE
  actor port number/key/priority: 1 17 255
  partner state: ASAIEE
  partner port number/key/priority: 1 17 255
  partner system: 1 d4:76:a0:01:e8:1e
  aggregator ID: 1
  speed/duplex: 1000 1
  RX state: CURRENT 6
  MUX state: COLLECTING_DISTRIBUTING 4
member: port8
  index: 1
  link status: up
  link failure count: 2
  permanent MAC addr: d4:76:a0:01:e0:45
  LACP state: established
  LACPDUs RX/TX: 216/222
  actor state: ASAIEE
  actor port number/key/priority: 2 17 255
  partner state: ASAIEE
  partner port number/key/priority: 2 17 255
  partner system: 1 d4:76:a0:01:e8:1e
  aggregator ID: 1
  speed/duplex: 1000 1
  RX state: CURRENT 6
  MUX state: COLLECTING_DISTRIBUTING 4
member: port9
  index: 2
  link status: down
  link failure count: 0
  permanent MAC addr: d4:76:a0:01:e0:46
```

<!-- page 298 -->
**4.** On FGT_A, change the minimum number of links to 3.

<!-- page 299 -->

```
config system interface
    edit "test_agg1"
        set vdom "vdom1"
        set ip 11.1.1.1 255.255.255.0
        set allowaccess ping https
        set type aggregate
        set member "port7" "port8" "port9"
        set device-identification enable
        set lldp-transmission enable
        set role lan
        set snmp-index 41
        set min-links 3
    next
end
```

**5.** On FGT_A, check the LAG interface named test_agg1: The status is down for test_agg1 interface because only two of the three required interface members are up. Interface members port7 and port8 are up, but interface member port9 is down.

```
# diagnose netlink aggregate name test_agg1
LACP flags: (A|P)(S|F)(A|I)(I|O)(E|D)(E|D)
(A|P) - LACP mode is Active or Passive
(S|F) - LACP speed is Slow or Fast
(A|I) - Aggregatable or Individual
(I|O) - Port In sync or Out of sync
(E|D) - Frame collection is Enabled or Disabled
(E|D) - Frame distribution is Enabled or Disabled
status: down
npu: y
flush: n
asic helper: y
oid: 230
ports: 3
link-up-delay: 50ms
min-links: 3
ha: master
distribution algorithm: L4
LACP mode: active
LACP speed: slow
LACP HA: enable
aggregator ID: 1
actor key: 17
actor MAC address: e8:1c:ba:b3:d0:df
partner key: 17
partner MAC address: e8:1c:ba:df:a0:ba
member: port7
  index: 0
  link status: up
  link failure count: 1
  permanent MAC addr: e8:1c:ba:b3:d0:df
  LACP state: negotiating
  LACPDUs RX/TX: 10/23
  actor state: ASAODD
  actor port number/key/priority: 1 17 255
  partner state: ASAIDD
  partner port number/key/priority: 1 17 255
  partner system: 61440 e8:1c:ba:df:a0:ba
  aggregator ID: 1
  speed/duplex: 1000 1
  RX state: CURRENT 6
  MUX state: WAITING 2
member: port8
  index: 1
  link status: up
  link failure count: 1
  permanent MAC addr: e8:1c:ba:b3:d0:e0
  LACP state: negotiating
  LACPDUs RX/TX: 222/228
  actor state: ASAODD
  actor port number/key/priority: 2 17 255
  partner state: ASAIDD
  partner port number/key/priority: 65 17 255
  partner system: 61440 e8:1c:ba:df:a0:ba
  aggregator ID: 1
  speed/duplex: 1000 1
  RX state: CURRENT 6
  MUX state: WAITING 2
member: port9
  index: 2
  link status: down
  link failure count: 0
  permanent MAC addr: e8:1c:ba:b3:d0:ed
```

<!-- page 300 -->
**6.** On the peer FortiGate (FGT_B), check the LAG interface status. The status is down for test_agg2 interface due to FortiGate's ability to signal LAG interface status to the peer device. While interface members port7 and port8 are up, interface member port9 is down.

```
# diagnose netlink aggregate name test_agg2
LACP flags: (A|P)(S|F)(A|I)(I|O)(E|D)(E|D)
(A|P) - LACP mode is Active or Passive
(S|F) - LACP speed is Slow or Fast
(A|I) - Aggregatable or Individual
(I|O) - Port In sync or Out of sync
(E|D) - Frame collection is Enabled or Disabled
(E|D) - Frame distribution is Enabled or Disabled
status: down
npu: y
flush: n
asic helper: y
oid: 72
ports: 3
link-up-delay: 50ms
min-links: 1
ha: master
distribution algorithm: L4
LACP mode: active
LACP speed: slow
LACP HA: enable
aggregator ID: 1
actor key: 17
actor MAC address: d4:76:a0:01:e8:1e
partner key: 17
partner MAC address: d4:76:a0:01:e0:44
member: port7
  index: 0
  link status: up
  link failure count: 1
  permanent MAC addr: d4:76:a0:01:e8:1e
  LACP state: negotiating
  LACPDUs RX/TX: 13/14
  actor state: ASAIDD
  actor port number/key/priority: 1 17 255
  partner state: ASAODD
  partner port number/key/priority: 1 17 255
  partner system: 44237 d4:76:a0:01:e0:44
  aggregator ID: 1
  speed/duplex: 1000 1
  RX state: CURRENT 6
  MUX state: ATTACHED 3
member: port8
  index: 1
  link status: up
  link failure count: 1
  permanent MAC addr: d4:76:a0:01:e8:1f
  LACP state: negotiating
  LACPDUs RX/TX: 15/14
  actor state: ASAIDD
  actor port number/key/priority: 2 17 255
  partner state: ASAODD
  partner port number/key/priority: 2 17 255
  partner system: 44237 d4:76:a0:01:e0:44
  aggregator ID: 1
  speed/duplex: 1000 1
  RX state: CURRENT 6
  MUX state: ATTACHED 3
member: port9
  index: 2
  link status: down
  link failure count: 0
  permanent MAC addr: d4:76:a0:01:e8:20
```

<!-- page 302 -->
### Failure detection for aggregate and redundant interfaces

When an aggregate or redundant interface goes down, the corresponding fail-alert interface changes to down. When an aggregate or redundant interface comes up, the corresponding fail-alert interface changes to up.

Fail-detect for aggregate and redundant interfaces can be configured using the CLI.

**To configure an aggregate interface so that port3 goes down with it:**

```
config system interface
    edit "agg1"
        set vdom "root"
        set fail-detect enable
        set fail-alert-method link-down
        set fail-alert-interfaces "port3"
        set type aggregate
        set member "port1" "port2"
    next
end
```

**To configure a redundant interface so that port4 goes down with it:**

```
config system interface
    edit "red1"
        set vdom "root"
        set fail-detect enable
        set fail-alert-method link-down
        set fail-alert-interfaces "port4"
        set type redundant
        set member "port1" "port2"
    next
end
```

### Link sync group (bidirectional fail detection)

The link-sync-group feature enables bidirectional interface state synchronization, ensuring all member interfaces transition collectively based on link status. This addresses limitations of unidirectional fail-detect by preventing interface flapping loops and improving resiliency in LACP and telco deployments.

A command is available to configure a link synchronization group:

<!-- page 303 -->

```
config system link-sync-group
    edit <name>
        set *members <name> <name> ...
    next
end
```

| **Option** | **Description** |
|---|---|
| `edit <name>` | Name of the link synchronization group. |
| `*members <name>` | Names of interface members in the group. Physical and aggregate interfaces are supported. |

A diagnose command is available:

```
# diagnose sys link-sync-group <name>
```

### Example

This example demonstrates how to add interfaces to a link-sync-group. It also demonstrates how the status of the group and group members change as interfaces in the group go down and up.

When an interface in the link-sync-group goes down, the remaining interfaces in the group are set to `bring-down` state, and the link-sync-group is set to `bring-down`.

If you set multiple group members to `down`, the first group member set to `down` has a status of `down`, and the other group members have a status of `bring-down`. When you bring up the first group member, the status changes from `down` to `bring-down`, and the second down member changes from `bring-down` to `down`.

When all interface members in the link-sync-group are up, the group is set to `up`.

**To demonstrate link-sync-group:**

**1.** Create a link-sync-group and add interface members: In this example, physical interfaces are added as group members.

```
config system link-sync-
group
    edit test-link-sync-
group
        set members port4 port5 port7
end
```

**2.** View the group and members:

```
show
config system link-sync-group
    edit "test-link-sync-group"
        set members "port4" "port5" "port7"
    next
end
```

**3.** Check the status of the link-sync-group:

<!-- page 304 -->

Because all group members are up, the group is `up`.

```
# diagnose sys link-sync-
group
test-link-sync-group:up
    port4:up
    port5:up
    port7:up
```

**4.** Change the status of port4 and port5 to `down`:

```
config system
interface
    edit port4
        set status down
    next
    edit port5
        set status down
end
```

**5.** Check the status of the link-sync-group: The first member (port4) set to down shows `down`, and the remaining group members are set to `bring-down`. The group is also set to `bring-down`.

```
# diagnose sys link-sync-group
test-link-sync-group:bring-down
    port4:down
    port5:bring-down
    port7:bring-down
```

**6.** Change the status of the first member (port4) to `up`: The group member port4 was set to `down` first.

```
config system
interface
    edit port4
        set status up
end
```

**7.** After 15 seconds, check the status of the link-sync-group: Group member port4 changes from `down` to `bring-down`, and group member port5 changes from `bring-down` to `down`.

```
# diagnose sys link-sync-group
test-link-sync-group:bring-down
    port4:bring-down
    port5:down
    port7:bring-down
```

**8.** Change the status of the second member (port5) set to `up`:

```
config system
interface
    edit port5
        set status up
end
```

<!-- page 305 -->
**9.** Check the status of the link-sync-group: All members in group are `up`, and the group is `up`.

```
# diagnose sys link-sync-group
test-link-sync-group:up
    port4:up
    port5:up
    port7:up
```

## Loopback interface

A loopback interface is a logical interface that is always up. Its IP address does not depend on one specific physical port, and the attached subnet is always present in the routing table. Therefore, it can be accessed through several physical or VLAN interfaces.

Typically, a loopback interface can be used with management access, BGP peering, PIM rendezvous points, and SD-WAN.

A loopback interface requires appropriate firewall policies to allow traffic to the interface. For example, see IPsec tunnel terminated on a loopback interface on page 305.

GRE tunnels and other IP/IPv6 tunnels, where tunnel traffic is handled before the route lookup, do not require firewall policies to allow traffic to the interface. The ingress interface is changed to the tunnel interface by the time the policy is checked.

Multiple loopback interfaces can be configured in either non-VDOM mode or in each VDOM.

Dynamic routing protocols can be enabled on loopback interfaces. For example, loopback interfaces are a good practice for OSPF. To make it easier to troubleshoot OSPF, set the OSPF router ID to the same value as the loopback IP address to access a specific FortiGate using that IP address and SSH.

A loopback interface is configured using similar steps as a physical interface (see Configuring an interface).

### IPsec tunnel terminated on a loopback interface

As mentioned above, a loopback interface requires appropriate firewall policies to allow traffic to the interface. In other words, traffic ingressing on an interface that is destined for the IP address associated with a loopback interface requires an appropriate firewall policy from that interface to the loopback interface otherwise the traffic will be dropped.

For example, consider the following topology where an IPsec tunnel is terminated on a loopback interface, VPN_ LO, on the FortiGate FGT-1 and on a WAN interface on the FortiGate FGT-2.

<!-- page 306 -->

We will focus on the configuration required for FortiGate FGT-1.

IPsec tunnel terminates on a loopback interface, VPN_LO, which has an associated IP address that the remote peer will use as its IPsec remote gateway address.

The IPsec tunnel uses wan1 as its underlay interface.

In this scenario, the administrator of the FortiGate FGT-1 device must configure a firewall policy from the wan1 interface to the VPN_LO interface that allows incoming traffic from the remote peer to reach the VPN_LO interface for proper IPsec tunnel connectivity.

For example:

```
config firewall policy
    edit 4
        set name "Loopback-In"
        set srcintf "wan1"
        set dstintf "VPN_LO"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set logtraffic disable
    next
end
```

## Software switch

A software switch is a virtual switch that is implemented at the software or firmware level and not at the hardware level. A software switch can be used to simplify communication between devices connected to different FortiGate interfaces. For example, a software switch lets you place the FortiGate interface connected to an internal network on the same subnet as your wireless interfaces. Then devices on the internal network can communicate with devices on the wireless network without any additional configuration on the FortiGate unit, such as additional security policies.

A software switch can also be useful if you require more hardware ports for the switch on a FortiGate unit. For example, if your FortiGate unit has a 4-port switch, WAN1, WAN2, and DMZ interfaces, and you need one more port, you can create a soft switch that can include the four-port switch and the DMZ interface, all on the same subnet. These types of applications also apply to wireless interfaces, virtual wireless interfaces, and physical interfaces such as those in FortiWiFi and FortiAP units.

Similar to a hardware switch, a software switch functions like a single interface. It has one IP address, and all the interfaces in the software switch are on the same subnet. Traffic between devices connected to each interface is not regulated by security policies, and traffic passing in and out of the switch is controlled by the same policy.

<!-- page 307 -->

When setting up a software switch, consider the following:

- Ensure that you have a back up of the configuration.

- Ensure that you have at least one port or connection, such as the console port, to connect to the FortiGate unit. If you accidentally combine too many ports, you need a way to undo errors.

- The ports that you include must not have any link or relation to any other aspect of the FortiGate unit, such as DHCP servers, security policies, and so on.

- Ensure the *Create address object matching subnet* option is disabled, if any port *Role* is set to either *LAN* or *DMZ*.

- For increased security, you can create a captive portal for the switch to allow only specific user groups access to the resources connected to the switch.

Some of the difference between software and hardware switches are:

| **Feature** | **Software switch** | **Hardware switch** |
|---|---|---|
| Processing | Packets are processed in software by the CPU. | Packets are processed in hardware by the hardware switch controller, or SPU where applicable. |
| STP | Not Supported | Supported |
| Wireless SSIDs | Supported | Not Supported |
| Intra-switch traffic | Allowed by default. Can be explicitly set to require a policy. | Allowed by default. |
| Active-active HA load balancing | Not supported | Supported |

**To create a software switch in the GUI:**

**1.** Go to *Network > Interfaces*. **2.** Click *Create New > Interface*. **3.** Set *Type* to *Software Switch*. **4.** Configure the *Name*, *Interface members*, and other fields as required. To add an interface to a software switch, it cannot be referenced by an existing, configuration and its IP address must be set to 0.0.0.0/0.0.0.0. **5.** Click *OK*.

**To create a software switch in the CLI:**

```
config system switch-interface
    edit <interface>
        set vdom <vdom>
        set member <interface_list>
        set type switch
    next
end
config system interface
    edit <interface>
        set vdom <vdom>
        set type switch
        set ip <ip_address>
        set allowaccess https ssh ping
    next
end
```

<!-- page 308 -->
To add an interface to a software switch, it cannot be referenced by an existing configuration and its IP address must be set to 0.0.0.0/0.0.0.0.

### Example

For this example, the wireless interface (WiFi) needs to be on the same subnet as the DMZ1 interface to facilitate wireless synchronization between an iPhone and a local computer. Because synchronization between two subnets is problematic, putting both interfaces on the same subnet allows synchronization to work. The software switch will accomplish this.

**1.** Clear the interfaces and back up the configuration: **a.** Ensure the interfaces are not used for other security policy or for other use on the FortiGate unit. **b.** Check the WiFi and DMZ1 ports to ensure that DHCP is disabled and that there are no other dependencies on these interfaces. **c.** Save the current configuration so that it can be recovered if something goes wrong. **2.** Merge the WiFi port and DMZ1 port to create a software switch named `synchro` with an IP address of 10.10.21.12 and administrative access for HTTPS, SSH and PING:

```
config system switch-interface
    edit synchro
        set vdom "root"
        set type switch
        set member dmz1 wifi
    next
end
config system interface
    edit synchro
        set ip 10.10.21.12 255.255.255.0
        set allowaccess https ssh ping
    next
end
```

After the switch is set up, add security policies, DHCP servers, and any other settings that are required.

### SPAN (port mirroring) on a software switch

Switch Port Analyzer (SPAN) mirrors traffic from one or more source ports on a software switch to a destination port. SPAN is disabled by default. Unlike a hardware switch (see Hardware switch on page 326) which supports only one source port, a software switch supports multiple source ports. All FortiGate platforms support SPAN on a software switch, including NP7 and NP7Lite platforms, which do not support SPAN on a hardware switch.

The following limitations apply:

<!-- page 309 -->

- The source and destination ports must be members of the software switch.

- The software switch must use the default `intra-switch-policy implicit` setting. This setting cannot be changed after the software switch is created.

- SPAN on a software switch can only be configured in the CLI.

**To configure SPAN on a software switch in the CLI:**

```
config system switch-interface
    edit <name>
        set vdom <vdom>
        set member <port1> <port2> <port3>
        set span enable
        set span-source-port <port1> <port2>
        set span-dest-port <port3>
        set span-direction {both | tx | rx}
    next
end
```

| **Parameter** | **Description** |
|---|---|
| `span-source-port <port>` `[<port> ...]` | The ports whose traffic is mirrored. Separate multiple ports with a space. |
| `span-dest-port <port>` | The port that receives the mirrored traffic. |
| `span-direction {both \| tx` `\| rx}` | The direction of traffic to mirror: received (`rx`), sent (`tx`), or both (`both`). |

### 802.1X, MAB, dynamic VLAN, and address object support

Software switches support IEEE 802.1X authentication, MAC Authentication Bypass (MAB), dynamic VLAN assignment, and 802.1X-based firewall address objects. These features allow administrators to control access to a software switch using a RADIUS server and apply granular security policies to authenticated devices.

When 802.1X is enabled on a software switch, connected devices must successfully authenticate before network access is granted. MAB provides an alternative authentication mechanism for devices that do not support 802.1X, while dynamic VLAN assignment enables devices to be automatically placed into VLANs based on attributes returned by the RADIUS server.

Software switches also support dynamic firewall address objects with a sub-type of 8021x. The address object name must match the Fortinet-Group-Name attribute returned by the RADIUS server. These address objects can be used as source addresses in firewall policies, allowing administrators to implement micro-segmentation and apply different security policies to authenticated users or devices within the same VLAN.

In addition to the standard software switch requirements, consider the following when using 802.1X features:

- 802.1X security mode is available only on software switches (type switch).

- All software switch members must be physical interfaces when 802.1X security mode is enabled.

- A RADIUS server and associated user group must be configured before enabling 802.1X authentication.

- Client devices must support and be configured for 802.1X authentication, unless MAB is being used.

<!-- page 310 -->

- To regulate traffic between devices connected to the same software switch, configure `intra-switch-policy` as `explicit` and create the required firewall policies.

**To enable 802.1x for a software switch in the GUI:**

**1.** Go to *Network > Interfaces*. **2.** Create or edit a software switch. **3.** Set *Security mode* to *802.1x*. **4.** Select the appropriate RADIUS user group.

**5.** Click *OK*.

**To configure a software switch with 802.1X in the CLI:**

**1.** Create a software switch interface:

```
config system switch-interface
    edit "sw"
        set vdom "vdom1"
        set member "port5"
        set intra-switch-policy explicit
    next
end
```

**2.** Enable 802.1x on the software switch:

```
config system interface
    edit "sw"
        set vdom "vdom1"
        set ip 6.6.6.1 255.255.255.0
        set allowaccess ping https ssh snmp fgfm ftm
        set type switch
        set security-mode 802.1X
        set security-groups "group_radius"
        set snmp-index 39
    next
end
```

<!-- page 311 -->
**To create an address object with 802.1x authentication in the GUI:**

**1.** Go to *Policy & Objects > Addresses*. **2.** Click *Create New*. **3.** Set *Name*. The name must match the `Fortinet-Group-Name` AVP returned by the RADIUS server. This example uses the name DB-GRP300. **4.** Set *Interface* to the software switch. **5.** Set *Type* to *Dynamic*. **6.** Set *Sub Type* to *802.1X Authenticated Address*.

**7.** Click *OK*.

### Example

This section includes the following examples:

- Configuring a software switch with 802.1x on page 312

- Configuring a software switch with 802.1x MAB on page 315

- Configuring a software switch with 802.1x dynamic VLAN on page 316

- Configuring address objects with 802.1x on page 318

All the examples use 802.1x authentication with a RADIUS server.

<!-- page 312 -->

Prerequisites:

**1.** Configure a RADIUS server (see RADIUS servers on page 3967). **2.** Define user groups to use the remote RADIUS server and for 802.1X authentication (see User definition, groups, and settings on page 3925). **3.** Enable 802.1X authentication on the client devices.

**Configuring a software switch with 802.1x**

This section describes how to configure a software switch to use 802.1x authentication with a RADIUS user group. Clients use 802.1x authentication to reach the software switch.

**To configure a software switch with 802.1X in the GUI:**

**1.** Go to *Network > Interfaces*, and create a software switch.

**2.** Ensure *Security mode* is set to *802.1x* on the software switch and a RADIUS user group is selected.

<!-- page 313 -->

**To configure a software switch with 802.1X in the CLI:**

**1.** Create a software switch interface:

```
config system switch-interface
    edit "sw"
        set vdom "vdom1"
        set member "port5"
        set intra-switch-policy explicit
    next
end
```

**2.** Enable 802.1x on the software switch:

```
config system interface
    edit "sw"
        set vdom "vdom1"
        set ip 6.6.6.1 255.255.255.0
        set allowaccess ping https ssh snmp fgfm ftm
        set type switch
        set security-mode 802.1X
        set security-groups "group_radius"
        set snmp-index 39
    next
end
```

<!-- page 314 -->
**To test the software switch with 802.1X:**

**1.** Check 802.1x status on the FortiGate. 802.1x is enabled but not authorized. This command verifies the operational state of the bridge at the kernel level for the software switch. It confirms that the 802.1X handshake has transitioned the member ports from an `unauthorized` state to an `authorized` state, physically allowing Ethernet frames to pass through the switch fabric.

```
# diagnose netlink brctl name port sw
show bridge sw data port.
port5 8021x_enable
                    peer_dev=0
```

**2.** On the client device, verify that traffic cannot reach software switch:

```
fosqa@switch_pc01:~$ ping 6.6.6.1
PING 6.6.6.1 (6.6.6.1): 56 data bytes
^C--- 6.6.6.1 ping statistics ---
2 packets transmitted, 0 packets received, 100% packet loss
```

**3.** Perform 802.1x authentication. Authentication is successful.

```
eth2: CTRL-EVENT-CONNECTED - Connection to 01:80:c2:00:00:03 completed [id=0 id_str=]
EAPOL: SUPP_PAE entering state AUTHENTICATED
EAPOL: Supplicant port status: Authorized
EAPOL: SUPP_BE entering state RECEIVE
EAPOL: SUPP_BE entering state SUCCESS
EAPOL: SUPP_BE entering state IDLE
EAPOL authentication completed - result=SUCCESS
```

**4.** On the client device, verify that traffic can reach the software switch:

```
fosqa@switch_pc01:~$ ping 6.6.6.1 -c 3
PING 6.6.6.1 (6.6.6.1): 56 data bytes
64 bytes from 6.6.6.1: icmp_seq=0 ttl=255 time=0.271 ms
64 bytes from 6.6.6.1: icmp_seq=1 ttl=255 time=0.214 ms
64 bytes from 6.6.6.1: icmp_seq=2 ttl=255 time=0.209 ms
--- 6.6.6.1 ping statistics ---
3 packets transmitted, 3 packets received, 0% packet loss
round-trip min/avg/max/stddev = 0.209/0.231/0.271/0.028 ms
```

**5.** On the FortiGate, check the 802.1x status. The port is authorized. This command verifies the operational state of the bridge at the kernel level for the software switch. It confirms that the 802.1X handshake has transitioned the member ports from an `unauthorized` state to an `authorized` state, physically allowing Ethernet frames to pass through the switch fabric.

```
# diagnose netlink brctl name port sw
show bridge sw data port.
port5 8021x_enable 8021x_authorized
                                     peer_dev=0
```

<!-- page 315 -->
**Configuring a software switch with 802.1x MAB**

This section describes how to configure the following items:

- Software switch with one port member and `intra-switch-policy` set to `explicit`

- Software switch with 802.1x and MAB enabled and a RADIUS user group selected

Clients use 802.1x and MAB authentication to reach the software switch.

**To configure and test a software switch with 802.1X MAB:**

**1.** Create a software switch:

```
config system switch-interface
    edit "sw"
        set vdom "vdom1"
        set member "port5"
        set intra-switch-policy explicit
    next
end
```

**2.** Enable 802.1x MAB on the software switch:

```
config system interface
    edit "sw"
        set vdom "vdom1"
        set ip 6.6.6.1 255.255.255.0
        set allowaccess ping https ssh snmp fgfm ftm
        set type switch
        set security-mode 802.1X
        set security-mac-auth-bypass enable
        set security-groups "group_radius"
        set snmp-index 39
    next
end
```

**3.** On client device, verify traffic can reach software switch, which indicates MAB is successful:

```
  fosqa@switch_pc01:~$ ping 6.6.6.1 -c 3
  PING 6.6.6.1 (6.6.6.1): 56 data bytes
  64 bytes from 6.6.6.1: icmp_seq=0 ttl=255 time=0.268 ms
  64 bytes from 6.6.6.1: icmp_seq=1 ttl=255 time=0.216 ms
  64 bytes from 6.6.6.1: icmp_seq=2 ttl=255 time=0.221 ms
  --- 6.6.6.1 ping statistics ---
3 packets transmitted, 3 packets received, 0% packet loss
round-trip min/avg/max/stddev = 0.216/0.235/0.268/0.023 ms
```

<!-- page 316 -->
**4.** On FortiGate, check 802.1x status. Port is authorized. This command verifies the operational state of the bridge at the kernel level for the software switch. It confirms that the 802.1X handshake has transitioned the member ports from an `unauthorized` state to an `authorized` state, physically allowing Ethernet frames to pass through the switch fabric.

```
# diagnose netlink brctl name port sw
show bridge sw data port.
port5 8021x_enable 8021x_mab
                              peer_dev=0
```

**Configuring a software switch with 802.1x dynamic VLAN**

This section describes how to configure two software switches in a dynamic VLAN. 802.1x is enabled on both software switches, and a RADIUS user group is selected.

Clients use 802.1x authentication to reach the software switch.

**To configure and test a software switch with 802.1X dynamic VLAN:**

**1.** Create a software switch:

```
config system switch-interface
    edit "untrust"
        set vdom "vdom1"
        set member "port3" "port5"
    next
    edit "vlan0200"
        set vdom "vdom1"
        set intra-switch-policy explicit
    next
end
```

**2.** Enable 802.1x dynamic VLAN mode on the software switch:

```
config system interface
    edit "untrust"
        set vdom "vdom1"
        set ip 6.6.6.101 255.255.255.0
        set allowaccess ping https ssh
        set type switch
        set security-mode 802.1X
        set security-8021x-mode dynamic-vlan
        set security-groups "group_radius"
        set snmp-index 39
    next
        edit "vlan0200"
        set vdom "vdom1"
        set ip 6.6.6.1 255.255.255.0
        set allowaccess ping https ssh
        set type switch
        set security-mode 802.1X
        set security-8021x-mode slave
        set security-8021x-master "untrust"
        set security-8021x-dynamic-vlan-id 200
        set snmp-index 40
    next
end
```

<!-- page 317 -->
**3.** On the FortiGate, check the 802.1x status. It is enabled but not authorized. This command verifies the operational state of the bridge at the kernel level for the software switch. It confirms that the 802.1X handshake has transitioned the member ports from an `unauthorized` state to an `authorized` state, physically allowing Ethernet frames to pass through the switch fabric.

```
# diagnose netlink brctl name port untrust
show bridge untrust data port.
port5 8021x_enable
                    peer_dev=0
port3 8021x_enable
                    peer_dev=0
# diagnose netlink brctl name port vlan0200
show bridge vlan0200 data port.
```

**4.** On the client device, verify that traffic cannot reach the software switch:

```
fosqa@switch_pc01:~$ ping 6.6.6.1 -c 3
PING 6.6.6.1 (6.6.6.1): 56 data bytes
--- 6.6.6.1 ping statistics ---
3 packets transmitted, 0 packets received, 100% packet loss
fosqa@switch_pc01:~$ ping 6.6.6.101 -c 3
PING 6.6.6.101 (6.6.6.101): 56 data bytes
--- 6.6.6.101 ping statistics ---
3 packets transmitted, 0 packets received, 100% packet loss
```

**5.** Perform 802.1x authentication. Authentication is successful.

```
eth2: CTRL-EVENT-CONNECTED - Connection to 01:80:c2:00:00:03 completed [id=0 id_str=]
EAPOL: SUPP_PAE entering state AUTHENTICATED
EAPOL: Supplicant port status: Authorized
EAPOL: SUPP_BE entering state RECEIVE
EAPOL: SUPP_BE entering state SUCCESS
EAPOL: SUPP_BE entering state IDLE
EAPOL authentication completed - result=SUCCESS
```

<!-- page 318 -->
**6.** On the client device, verify that traffic can reach the software switch:

```
fosqa@switch_pc01:~$ ping 6.6.6.1 -c 3
PING 6.6.6.1 (6.6.6.1): 56 data bytes
64 bytes from 6.6.6.1: icmp_seq=0 ttl=255 time=0.468 ms
64 bytes from 6.6.6.1: icmp_seq=1 ttl=255 time=0.211 ms
64 bytes from 6.6.6.1: icmp_seq=2 ttl=255 time=0.184 ms
--- 6.6.6.1 ping statistics ---
3 packets transmitted, 3 packets received, 0% packet loss
```

**7.** On the FortiGate, check the 802.1x status. The port is authorized. This command verifies the operational state of the bridge at the kernel level for the software switch. It confirms that the 802.1X handshake has transitioned the member ports from an `unauthorized` state to an `authorized` state, physically allowing Ethernet frames to pass through the switch fabric.

```
# diagnose netlink brctl name port untrust
show bridge untrust data port.
port3 8021x_enable
                    peer_dev=0
# diagnose netlink brctl name port vlan0200
show bridge vlan0200 data port.
port5 8021x_enable 8021x_authorized
                                     peer_dev=0
```

**Configuring address objects with 802.1x**

This section describes how to configure a dynamic VLAN to use 802.1x authentication and a firewall address object assigned to a firewall policy to authorize users by MAC address.

It also describes how to configure a default VLAN to achieve the same results.

This section covers how to:

- Create a software switch interface.

- Configure a RADIUS server and user group.

- On the software switch, enable 802.1x, MAB, dynamic VLAN, and select the RADIUS user group.

- Create a firewall address for the software switch with `type` set to `dynamic` and `sub-type` set to `802.1x` `Authenticated Address`.

The name of the address object must match the `Fortinet-Group-Name` AVP returned by the RADIUS server.

- Use the firewall address as the `srcaddr` in a firewall policy.

With this configuration, users are authorized by 802.1x and MAC address.

<!-- page 319 -->

A second example is provided to describe how to configure a default VLAN for the same results.

**To configure dynamic VLAN mode in the CLI:**

**1.** Create software switch switches. In this example, the following software switches are created: 8021, slave300, slave200.

```
config system switch-interface
    edit "8021"
        set vdom "root"
        set member "port1" "port5"
    next
    edit "slave300"
        set vdom "root"
    next
edit "slave200"
        set vdom "root"
    next
end
```

**2.** Configure a RADIUS server and user group: Server is set to the IP address for the RADIUS server.

```
config user radius
    edit "170lab"
        set server "172.16.116.185"
        set secret 123456
    next
end
config user group
    edit "group-rad"
        set member "170lab"
    next
end
```

**3.** Configure the software switches. The key settings for the master software switch are to enable 802.1X security mode, MAB mode, and dynamic-VLAN. On the slave software switches, enable 802.1X security mode.

```
 config system interface
    edit "8021"
        set vdom "root"
        set type switch
        set security-mode 802.1X
        set security-mac-auth-bypass enable
        set security-8021x-mode dynamic-vlan
        set security-groups "rad"
        set snmp-index 15
    next
edit "slave300"
        set vdom "root"
        set type switch
        set security-mode 802.1X
        set security-8021x-mode slave
        set security-8021x-master "8021"
        set security-8021x-dynamic-vlan-id 300
        set snmp-index 19
    next
edit "slave200"
        set vdom "root"
        set ip 10.100.100.1 255.255.255.0
        set allowaccess ping https ssh snmp http telnet
        set type switch
        set security-mode 802.1X
        set security-8021x-mode slave
        set security-8021x-master "8021"
        set security-8021x-dynamic-vlan-id 200
        set snmp-index 19
    next
end
```

<!-- page 320 -->
**4.** Create a firewall address object for the software switch. The address object name must match the `Fortinet-Group-Name` AVP returned by the RADIUS server. This example uses `DB-GRP300`.

```
config firewall address
    edit "DB-
GRP300"
        set type dynamic
        set sub-type 8021x
    next
edit "ubuntu-desk"
        set uuid f36bf56e-046d-51f1-8fb8-1cb1e9d30081
        set type dynamic
        set sub-type 8021x
    next
end
```

**5.** Use the firewall address in a firewall policy. The firewall address `DB-GRP300` is used as the `srcaddr`.

```
  config firewall policy
     edit 2
         set name "802.1x-policy"
         set uuid b81c4a8a-04f5-51f1-f68b-4ea3ecc40fb6
         set srcintf "slave200"
         set dstintf "any"
         set action accept
         set srcaddr "DB-GRP300"
         set dstaddr "all"
         set schedule "always"
         set service "ALL"
    next
end
```

<!-- page 321 -->
**To test dynamic VLAN mode:**

**1.** Connect a client and wait for authorization to complete. This command verifies the authenticated session state of a client. It confirms the FortiGate has successfully validated the client's MAC address through RADIUS and has mapped that device to a specific FortiGate User Group, granting it entry into the firewall's session table.

```
# diagnose firewall auth mac list
0c:37:96:c3:66:ca, 0C-37-96-C3-66-CA
        type: fw, id: 0, duration: 109, idled: 109
        flag(10): radius
        server: 170
        packets: in 0 out 0, bytes: in 0 out 0
        group_id: 2
        group_name: rad
48:3a:02:cd:f0:0e, 48-3A-02-CD-F0-0E
        type: fw, id: 0, duration: 127, idled: 127
        flag(10): radius
        server: 170
        packets: in 0 out 0, bytes: in 0 out 0
        group_id: 2
        group_name: rad
----- 2 listed, 0 filtered ------
```

This command verifies the operational state of the bridge at the kernel level for the software switch. It confirms that the 802.1X handshake has transitioned the member ports from an `unauthorized` state to an `authorized` state, physically allowing Ethernet frames to pass through the switch fabric

```
# diagnose netlink brctl name port slave200
show bridge slave200 data port.
port5 8021x_enable 8021x_mab 8021x_authorized
                                               peer_dev=0
# diagnose netlink brctl name port slave300
show bridge slave300 data port.
port1 8021x_enable 8021x_mab 8021x_authorized
                                               peer_dev=0
```

**2.** Dump firewall address. This command verifies the population of the dynamic firewall address objects created by the administrator. It confirms that the FortiGate has successfully matched the RADIUS attributes to your manually defined objects and has dynamically bound the client's MAC address and assigned VLAN to those objects for policy enforcement.

```
# diagnose sys 802-1x-addr dump
name: DB-GRP300
addr-8021x (1):
        interface: port1
                MAC: 48:3a:02:cd:f0:0e
                Acct-User: 48-3A-02-CD-F0-0E
                IP: 0.0.0.0
                VLAN ID: 300
name: ubuntu-desk
addr-8021x (1):
        interface: port5
                MAC: 0c:37:96:c3:66:ca
                Acct-User: 0C-37-96-C3-66-CA
                IP: 0.0.0.0
                VLAN ID: 200
total 2
```

<!-- page 322 -->
**3.** From the client, send traffic to the software switch. On the client side, view the authorized MAC address:

```
PC3:/$ ifconfig
usbeth0: flags=4163<UP,BROADCAST,RUNNING,MULTICAST>
                                                    mtu 1500
        inet 10.100.100.7
                           netmask 255.255.255.0
                                                 broadcast 10.100.100.255
        ether 0c:37:96:c3:66:ca
                                 txqueuelen 1000
                                                 (Ethernet)
        RX packets 11662798
                             bytes 1495115443 (1.4 GB)
        RX errors 0
                     dropped 4
                                overruns 0
                                            frame 0
        TX packets 911354
                           bytes 118307806 (118.3 MB)
        TX errors 0
                     dropped 1117 overruns 0
                                              carrier 0
                                                        collisions 0
```

Before authorization:

```
-PC3:/$ ping 10.100.100.1
From 10.100.100.7 icmp_seq=41734 Destination Host Unreachable
From 10.100.100.7 icmp_seq=41735 Destination Host Unreachable
From 10.100.100.7 icmp_seq=41736 Destination Host Unreachable
```

After authorization:

```
-PC3:/$ ping 10.100.100.1
PING 10.100.100.1 (10.100.100.1) 56(84) bytes of data.
64 bytes from 10.100.100.1: icmp_seq=1 ttl=255 time=0.367 ms
64 bytes from 10.100.100.1: icmp_seq=2 ttl=255 time=0.352 ms
64 bytes from 10.100.100.1: icmp_seq=3 ttl=255 time=0.334 ms
64 bytes from 10.100.100.1: icmp_seq=4 ttl=255 time=0.276 ms
^C
--- 10.100.100.1 ping statistics ---
4 packets transmitted, 4 received, 0% packet loss, time 3054ms
rtt min/avg/max/mdev = 0.276/0.332/0.367/0.034 ms
```

**4.** After successful authentication, confirm the firewall policy allows traffic through FortiGate.

```
# diagnose firewall iprope list 100004
policy index=2 uuid_idx=667 action=accept
flag (8010008): redir master pol_stats
flag2 (4000): resolve_sso
flag3 (100000a0): link-local best-route no-vwp
schedule(always)
cos_fwd=255
             cos_rev=255
group=00100004 av=00004e20 au=00000000 split=00000000
host=0 chk_client_info=0x0 app_list=0 ips_view=0
misc=0
zone(1): 27 -> zone(1): 0
dest(1): 0.0.0.0-255.255.255.255, uuid_idx=551,
source MAC address(2):
        48:3a:02:cd:f0:0e-48:3a:02:cd:f0:0e, uuid_idx=666
        0c:37:96:c3:66:ca-0c:37:96:c3:66:ca, uuid_idx=666
service(1):
        [0:0x0:0/(0,65535)->(0,65535)] flags:0 helper:auto
3.on Client, ping any address pass through FGT could seccess
PC3:/$ ping 192.168.1.254
PING 192.168.1.254 (192.168.1.254) 56(84) bytes of data.
64 bytes from 192.168.1.254: icmp_seq=1 ttl=255 time=0.401 ms
64 bytes from 192.168.1.254: icmp_seq=2 ttl=255 time=0.351 ms
64 bytes from 192.168.1.254: icmp_seq=3 ttl=255 time=0.291 ms
^C
--- 192.168.1.254 ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 2086ms
rtt min/avg/max/mdev = 0.291/0.347/0.401/0.044 ms
```

<!-- page 323 -->
**To configure the default mode in the CLI:**

**1.** Create a software switch. **2.** Edit the software switch, add members, and set `intra-switch-policy` to `explicit`.

```
config system switch-interface
    edit "8021"
        set vdom "root"
        set member "port1" "port5"
        set intra-switch-policy explicit
    next
end
```

**3.** On the software switch, enable 802.1X security mode and MAB mode.

```
config system interface
      edit "8021"
        set vdom "root"
        set ip 10.100.100.1 255.255.255.0
        set allowaccess ping https ssh snmp http
        set type switch
        set security-mode 802.1X
        set security-mac-auth-bypass enable
        set security-groups "rad"
        set snmp-index 15
    next
end
```

<!-- page 324 -->
**4.** Create a firewall address. The address object name must match the `Fortinet-Group-Name` AVP returned by the RADIUS server. This example uses `DB-GRP300`.

```
config firewall address
    edit "DB-
GRP300"
        set type dynamic
        set sub-type 8021x
    next
edit "ubuntu-desk"
        set uuid f36bf56e-046d-51f1-8fb8-1cb1e9d30081
        set type dynamic
        set sub-type 8021x
    next
end
```

**5.** Use the firewall address in a firewall policy. The firewall address `DB-GRP300` is used as the `srcaddr`.

```
config firewall policy
    edit 2
        set name "802.1x-policy"
        set uuid b81c4a8a-04f5-51f1-f68b-4ea3ecc40fb6
        set srcintf "slave200"
        set dstintf "any"
        set action accept
        set srcaddr "DB-GRP300"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
    next
end
```

**To test the default mode:**

**1.** Connect the client and wait for authorization to complete. This command verifies the authenticated session state of a client. It confirms the FortiGate has successfully validated the client's MAC address through RADIUS and has mapped that device to a specific FortiGate User Group, granting it entry into the firewall's session table.

```
# diagnose firewall auth mac list
0c:37:96:c3:66:ca, 0C-37-96-C3-66-CA
        type: fw, id: 0, duration: 115, idled: 115
        flag(10): radius
        server: 170
        packets: in 0 out 0, bytes: in 0 out 0
        group_id: 2
        group_name: rad
48:3a:02:cd:f0:0e, 48-3A-02-CD-F0-0E
        type: fw, id: 0, duration: 141, idled: 141
        flag(10): radius
        server: 170
        packets: in 0 out 0, bytes: in 0 out 0
        group_id: 2
        group_name: rad
----- 2 listed, 0 filtered ------
```

<!-- page 325 -->
This command verifies the operational state of the bridge at the kernel level for the software switch. It confirms that the 802.1X handshake has transitioned the member ports from an `unauthorized` state to an `authorized` state, physically allowing Ethernet frames to pass through the switch fabric.

```
# diagnose netlink brctl name port 8021
show bridge 8021 data port.
port5 8021x_enable 8021x_mab 8021x_authorized
                                               peer_dev=0
port1 8021x_enable 8021x_mab 8021x_authorized
                                               peer_dev=0
```

**2.** Dump firewall address. This command verifies the population of the dynamic firewall address objects created by the administrator. It confirms that the FortiGate has successfully matched the RADIUS attributes to your manually defined objects and has dynamically bound the client's MAC address and assigned VLAN to those objects for policy enforcement.

```
# diagnose sys 802-1x-addr dump
name: DB-GRP300
addr-8021x (1):
        interface: port1
                MAC: 48:3a:02:cd:f0:0e
                Acct-User: 48-3A-02-CD-F0-0E
                IP: 0.0.0.0
                VLAN ID: 300
name: ubuntu-desk
addr-8021x (1):
        interface: port5
                MAC: 0c:37:96:c3:66:ca
                Acct-User: 0C-37-96-C3-66-CA
                IP: 0.0.0.0
                VLAN ID: 200
total 2
```

**3.** From the client, send traffic to the software switch. The client before authorization:

```
-PC3:/$ ping 10.100.100.1
From 10.100.100.7 icmp_seq=41734 Destination Host Unreachable
From 10.100.100.7 icmp_seq=41735 Destination Host Unreachable
From 10.100.100.7 icmp_seq=41736 Destination Host Unreachable
```

<!-- page 326 -->
The client after authorization:

```
-PC3:/$ ping 10.100.100.1
PING 10.100.100.1 (10.100.100.1) 56(84) bytes of data.
64 bytes from 10.100.100.1: icmp_seq=1 ttl=255 time=0.367 ms
64 bytes from 10.100.100.1: icmp_seq=2 ttl=255 time=0.352 ms
64 bytes from 10.100.100.1: icmp_seq=3 ttl=255 time=0.334 ms
64 bytes from 10.100.100.1: icmp_seq=4 ttl=255 time=0.276 ms
^C
--- 10.100.100.1 ping statistics ---
4 packets transmitted, 4 received, 0% packet loss, time 3054ms
rtt min/avg/max/mdev = 0.276/0.332/0.367/0.034 ms
```

**4.** After successful authentication, confirm the firewall policy allows traffic through FortiGate.

```
# diagnose firewall iprope list 100004
policy index=2 uuid_idx=667 action=accept
flag (8010008): redir master pol_stats
flag2 (4000): resolve_sso
flag3 (100000a0): link-local best-route no-vwp
schedule(always)
cos_fwd=255
             cos_rev=255
group=00100004 av=00004e20 au=00000000 split=00000000
host=0 chk_client_info=0x0 app_list=0 ips_view=0
misc=0
zone(1): 27 -> zone(1): 0
dest(1): 0.0.0.0-255.255.255.255, uuid_idx=551,
source MAC address(2):
        48:3a:02:cd:f0:0e-48:3a:02:cd:f0:0e, uuid_idx=666
        0c:37:96:c3:66:ca-0c:37:96:c3:66:ca, uuid_idx=666
service(1):
        [0:0x0:0/(0,65535)->(0,65535)] flags:0 helper:auto
3.on Client, ping any address pass through FGT could seccess
PC3:/$ ping 192.168.1.254
PING 192.168.1.254 (192.168.1.254) 56(84) bytes of data.
64 bytes from 192.168.1.254: icmp_seq=1 ttl=255 time=0.401 ms
64 bytes from 192.168.1.254: icmp_seq=2 ttl=255 time=0.351 ms
64 bytes from 192.168.1.254: icmp_seq=3 ttl=255 time=0.291 ms
^C
--- 192.168.1.254 ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 2086ms
rtt min/avg/max/mdev = 0.291/0.347/0.401/0.044 ms
```

## Hardware switch

A hardware switch is a virtual switch interface that groups different ports together so that the FortiGate can use the group as a single interface. Supported FortiGate models have a default hardware switch called either *internal* or *lan*. The hardware switch is supported by the chipset at the hardware level.

<!-- page 327 -->

Ports that are connected to the same hardware switch behave like they are on the same physical switch in the same broadcast domain. Ports can be removed from a hardware switch and assigned to another switch or used as standalone interfaces.

Some of the difference between hardware and software switches are:

| **Feature** | **Hardware switch** | **Software switch** |
|---|---|---|
| Processing | Packets are processed in hardware by the hardware switch controller, or SPU where applicable. | Packets are processed in software by the CPU. |
| STP | Supported | Not Supported |
| 802.1x | Supported on the following NP6 platforms: FG-30xE, FG-40xE, and FG- 110xE | Supported on a virtual switch when added to a software switch |
| SPAN (port mirroring) | Supported with one source port. Not supported on NP7 and NP7Lite platforms. | Supported with multiple source ports. |
| Wireless SSIDs | Not Supported | Supported |
| Intra-switch traffic | Allowed by default. | Allowed by default. Can be explicitly set to require a policy. |

After ports are added to a virtual switch with STP or 802.1x enabled, you can enable or disable STP or 802.1x for each member port.

**To change the ports in a hardware switch in the GUI:**

**1.** Go to *Network > Interfaces* and edit the hardware switch. **2.** Click inside the *Interface members* field.

**3.** Select interfaces to add or remove them from the hardware switch, then click *Close*. To add an interface to a hardware switch, it cannot be referenced by an existing configuration and its IP address must be set to 0.0.0.0/0.0.0.0. **4.** Click *OK*. Removed interfaces will now be listed as standalone interfaces in the *Physical Interface* section.

<!-- page 328 -->

**To remove ports from a hardware switch in the CLI:**

```
config system virtual-switch
    edit "internal"
        config port
            delete internal2
            delete internal7
            ...
        end
    next
end
```

**To add ports to a hardware switch in the CLI:**

```
config system virtual-switch
    edit "internal"
        set physical-switch "sw0"
        config port
            edit "internal3"
            next
            edit "internal5"
            next
            edit "internal4"
            next
            edit "internal6"
            next
        end
    next
end
```

To add an interface to a hardware switch, it cannot be referenced by an existing configuration and its IP address must be set to 0.0.0.0/0.0.0.0.

### SPAN (port mirroring) on a hardware switch

Switch Port Analyzer (SPAN) mirrors traffic from a source port on a hardware switch to a destination port, where it can be captured by a traffic analyzer or IDS. SPAN is available on FortiGate models that have a built-in hardware switch.

The following limitations apply:

- A hardware switch supports only one source port. To mirror traffic from multiple source ports, use a software switch. See Software switch on page 306.

- NP7 and NP7Lite platforms do not support SPAN on hardware switch ports. On these platforms, use a software switch instead. See Software switch on page 306.

- SPAN cannot be enabled on a FortiLink interface. To mirror traffic on FortiLink-managed ports, configure port mirroring on the FortiSwitch.

- FortiGate supports SPAN only. RSPAN and ERSPAN are not supported on FortiGate but they are available on FortiSwitch.

<!-- page 329 -->

**To configure SPAN on a hardware switch in the GUI:**

**1.** Go to *Network > Interfaces* and edit the hardware switch. **2.** Enable *SPAN*. **a.** Select the *Source Port* from which traffic will be mirrored. **b.** Select the *Destination Port* to which the mirrored traffic is sent. **c.** Select whether to mirror traffic received, traffic sent, or both. **3.** Click *OK*.

**To configure SPAN on a hardware switch in the CLI:**

```
config system virtual-switch
    edit <name>
        set span enable
        set span-source-port <port>
        set span-dest-port <port>
        set span-direction {both | tx | rx}
    next
end
```

| **Parameter** | **Description** |
|---|---|
| `span-source-port <port>` | The port whose traffic is mirrored. Only one source port is supported. |
| `span-dest-port <port>` | The port that receives the mirrored traffic. |
| `span-direction {both \| tx` `\| rx}` | The direction of traffic to mirror: received (`rx`), sent (`tx`), or both (`both`). |

### Example of using 802.1X on virtual switches

In this example, port3 and port4 are part of a hardware switch interface. The hardware switch acts as a virtual switch so that devices can connect directly to these ports and perform 802.1X authentication on the port.

**Prerequisites:**

**1.** Configure a RADIUS server (see RADIUS servers on page 3967). **2.** Define a user group named test to use the remote RADIUS server and for 802.1X authentication (see User definition, groups, and settings on page 3925). **3.** Configure a hardware switch (named 18188) with port3 and port4 as the members. **4.** Configure a firewall policy that allows traffic from the 18188 hardware switch to go to the internet.

<!-- page 330 -->

**5.** Enable 802.1X authentication on the client devices.

**To configure 802.1X authentication on a hardware switch in the GUI:**

**1.** Go to *Network > Interfaces* and edit the hardware switch. **2.** In the *Network* section, enable *Security mode* and select *802.1X*. **3.** Click the *+* to add the *User group*.

**4.** Click *OK*.

<!-- page 331 -->

**To configure 802.1X authentication on a hardware switch in the CLI:**

**1.** Configure the virtual hardware switch interfaces:

```
config system virtual-switch
    edit "18188"
        set physical-switch "sw0"
        config port
            edit "port3"
            next
            edit "port4"
            next
        end
    next
end
```

**2.** Configure 802.1X authentication:

```
config system interface
    edit "18188"
        set vdom "vdom1"
        set ip 1.1.1.1 255.255.255.0
        set allowaccess ping https ssh snmp fgfm ftm
        set type hard-switch
        set security-mode 802.1X
        set security-groups "test"
        set device-identification enable
        set lldp-transmission enable
        set role lan
        set snmp-index 52
    next
end
```

**To verify the that the 802.1X authentication was successful:**

**1.** Get a client connected to port3 to authenticate to access the internet. **2.** In FortiOS, verify the 802.1X authentication port status:

```
# diagnose sys 802-1x status
Virtual switch '18188' (default mode) 802.1x member status:
  port3: Link up, 802.1X state: authorized
  port4: Link up, 802.1X state: unauthorized
```

### Example of using 802.1X on a virtual switch when added to a software switch

802.1X authentication can be enabled under a virtual switch when it's added to a software switch. Customers can use firewall policies to regulate traffic within an 802.1X dynamic VLAN when setting software switch's `intra-switch-policy` to `explicit`.

<!-- page 332 -->

**To enable 802.1X authentication on a virtual switch:**

**1.** From the FortiGate, create a hardware switch.

```
config system virtual-switch
    edit "trust"
        set physical-switch "sw0"
        config port
            edit "port5"
            next
        end
    next
    edit "vlan0200"
        set physical-switch "sw0"
    next
end
```

**2.** Create a software switch with `intra-switch-policy` set to `explicit`.

```
config system switch-interface
    edit "SW-switch"
        set vdom "vdom1"
        set member "port3" "trust" "vlan0200"
        set intra-switch-policy explicit
    next
end
```

**3.** Add the hardware switch you created as a member of the FortiGate.

```
config system interface
    edit "SW-switch"
        set vdom "vdom1"
        set ip 6.6.6.1 255.255.255.0
        set allowaccess ping https ssh snmp fgfm ftm
        set type switch
        set snmp-index 22
    next
end
```

**4.** Enable 802.1x authentication for the hardware switch.

```
config system interface
    edit "trust"
        set vdom "vdom1"
        set type hard-switch
        set security-mode 802.1X
        set security-8021x-mode dynamic-vlan
        set security-groups "group_radius"
        set snmp-index 20
    next
end
config system interface
    edit "vlan0200"
        set vdom "vdom1"
        set type hard-switch
        set security-mode 802.1X
        set security-8021x-mode slave
        set security-8021x-master "trust"
        set security-8021x-dynamic-vlan-id 200
        set snmp-index 21
    next
end
```

<!-- page 333 -->
**5.** Verify that 802.1x is enabled and the port state is `unauthorized`.

```
# diagnose sys 802-1x status
Virtual switch 'vlan0200' (slave mode) 802.1x member status:
Virtual switch 'trust' (dynamic vlan mode) 802.1x member status:
  port5: Link up, 802.1X state: unauthorized
```

**6.** Configure a firewall policy to allow traffic between the software switch members.

```
config firewall policy
    edit 1
        set srcintf "vlan0200"
        set dstintf "port3"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
    next
end
```

**7.** Verify that a client device connected to the hardware switch cannot reach other software switch members without authentication.

```
fos@switch_pc01:~$ ping 6.6.6.3 -c 3
PING 6.6.6.3 (6.6.6.3): 56 data bytes
92 bytes from switch_pc01 (6.6.6.16): Destination Host Unreachable
92 bytes from switch_pc01 (6.6.6.16): Destination Host Unreachable
92 bytes from switch_pc01 (6.6.6.16): Destination Host Unreachable
--- 6.6.6.3 ping statistics ---
3 packets transmitted, 0 packets received, 100% packet loss
```

**8.** Perform 802.1x authentication on a client device.

```
EAPOL: Supplicant port status: Authorized
EAPOL: SUPP_BE entering state RECEIVE
EAPOL: SUPP_BE entering state SUCCESS
EAPOL: SUPP_BE entering state IDLE
EAPOL authentication completed - result=SUCCESS
```

<!-- page 334 -->
**9.** After successful authentication, verify the port is authorized and moved to secondary switch (`slave mode`) on the FortiGate.

```
A (vdom1) (Interim)# diagnose sys 802-1x status
Virtual switch 'vlan0200' (slave mode) 802.1x member status:
  port5: Link up, 802.1X state: authorized
Virtual switch 'trust' (dynamic vlan mode) 802.1x member status:
```

**10.** The client device can now reach other software switch members.

```
fos@switch_pc01:~$ ping 6.6.6.3 -c 3
PING 6.6.6.3 (6.6.6.3): 56 data bytes
64 bytes from 6.6.6.3: icmp_seq=0 ttl=255 time=0.310 ms
64 bytes from 6.6.6.3: icmp_seq=1 ttl=255 time=0.297 ms
64 bytes from 6.6.6.3: icmp_seq=2 ttl=255 time=0.192 ms
--- 6.6.6.3 ping statistics ---
3 packets transmitted, 3 packets received, 0% packet loss
round-trip min/avg/max/stddev = 0.192/0.266/0.310/0.053 ms
```

### Example of disabling 802.1x on one port

In this example, FortiGate is connected to two switches, and a virtual switch named hw1 is configured with two port members: port3 and port5. 802.1x authentication is enabled for port3 and disabled for port5.

**To configure 802.1x authentication for individual ports:**

**1.** Configure a virtual switch to use port3 and port5:

```
config system virtual-switch
    edit "hw1"
        set physical-switch "sw0"
        config port
            edit "port3"
            next
            edit "port5"
            next
        end
    next
end
```

**2.** Enable 802.1x authentication for the virtual switch:

```
config system interface
   edit "hw1"
        set vdom "vdom1"
        set ip 6.6.6.1 255.255.255.0
        set allowaccess ping https ssh
        set type hard-switch
        set security-mode 802.1X
        set security-groups "group_radius"
        set device-identification enable
        set lldp-transmission enable
        set role lan
        set snmp-index 55
        set ip-managed-by-fortiipam disable
    next
end
```

<!-- page 335 -->
**3.** Disable 802.1x authentication on port5:

```
config system interface
    edit "port5"
        set vdom "vdom1"
        set type physical
        set security-8021x-member-mode disable
        set snmp-index 9
    next
end
```

802.1x authentication is disabled on port5 and remains enabled on port3.

### Example of disabling STP on one port

In this example, FortiGate is connected to two switches, and a virtual switch named hw1 is configured with two port members: port3 and port5. STP is enabled for port3 and disabled for port5. Any STP sent to port5 is silently ignored. Port3 remains enabled for STP.

**To configure STP for individual ports:**

**1.** Configure a virtual switch to use port3 and port5:

```
config system virtual-switch
    edit "hw1"
        set physical-switch "sw0"
        config port
            edit "port3"
            next
            edit "port5"
            next
        end
    next
end
```

**2.** Enable STP for the virtual switch:

<!-- page 336 -->

```
config system interface
    edit "hw1"
        set vdom "vdom1"
        set ip 6.6.6.1 255.255.255.0
        set allowaccess ping https ssh
        set type hard-switch
        set stp enable
        set device-identification enable
        set lldp-transmission enable
        set role lan
        set snmp-index 55
        set ip-managed-by-fortiipam disable
    next
end
```

**3.** Disable STP on port5 by enabling it as an STP edge port:

```
config system interface
    edit "port5"
        set vdom "vdom1"
        set type physical
        set stp-edge enable
        set snmp-index 9
    next
end
```

Port5 is enabled as an edge port with STP disabled. Port3 remains enabled for STP.

## Zone

Zones are a group of one or more physical or virtual FortiGate interfaces that you can apply firewall policies to for controlling inbound and outbound traffic. Grouping interfaces and VLAN subinterfaces into zones simplifies creating firewall policies where a number of network segments can use the same policy settings and protection profiles.

When you add a zone, you select the names of the interfaces and VLAN subinterfaces to add to the zone. Each interface still has its own address. Routing is still done between interfaces, that is, routing is not affected by zones. You can use firewall policies to control the flow of intra-zone traffic.

For example, in the sample configuration below, the network includes three separate groups of users representing different entities on the company network. While each group has its own set of ports and VLANs in each area, they can all use the same firewall policy and protection profiles to access the Internet. Rather than the administrator making nine separate firewall policies, he can make administration simpler by adding the required interfaces to a zone and creating three policies.

### Example configuration

You can configure policies for connections to and from a zone but not between interfaces in a zone. For this example, you can create a firewall policy to go between zone 1 and zone 3, but not between WAN2 and WAN1, or WAN1 and DMZ1.

<!-- page 337 -->

**To create a zone in the GUI:**

**1.** Go to *Network > Interfaces*.

If VDOMs are enabled, go to the VDOM to create a zone.

**2.** Click *Create New > Zone*. **3.** Configure the *Name* and add the *Interface Members*. **4.** Enable or disable *Block intra-zone traffic* as required. **5.** Click *OK*.

**To configure a zone to include the interfaces WAN1, DMZ1, VLAN1, VLAN2 and VLAN4 using the CLI:**

```
config system zone
    edit zone_1
        set interface WAN1 DMZ1 VLAN1 VLAN2 VLAN4
        set intrazone {deny | allow}
    next
end
```

### Using zone in a firewall policy

**To configure a firewall policy to allow any interface to access the Internet using the CLI:**

```
config firewall policy
    edit 2
        set name "2"
        set srcintf "zone_1"
        set dstintf "port15"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set nat enable
    next
end
```

<!-- page 338 -->
### Intra-zone traffic

In the zone configuration you can `set intrazone deny` to prohibit the different interfaces in the same zone to talk to each other.

For example, if you have ten interfaces in your zone and the `intrazone` setting is `deny`. You now want to allow traffic between a very small number of networks on different interfaces that are part of the zone but you do not want to disable the intra-zone blocking.

In this example, the zone VLANs are defined as: `192.168.1.0/24`, `192.168.2.0/24`, ... `192.168.10.0/24`.

This policy allows traffic from 192.168.1.x to 192.168.2.x even though they are in the same zone and intra-zone blocking is enabled. The intra-zone blocking acts as a default deny rule and you have to specifically override it by creating a policy within the zone.

**To enable intra-zone traffic, create the following policy:**

| **Source Interface** | Zone-name, e.g., `Vlans` |
|---|---|
| **Source Address** | 192.168.1.0/24 |
| **Destination** | Zone-name (same as Source Interface, i.e., `Vlans`) |
| **Destination Address** | 192.168.2.0/24 |

## Virtual wire pair

A virtual wire pair consists of two interfaces that do not have IP addressing and are treated like a transparent mode VDOM. All traffic received by one interface in the virtual wire pair can only be forwarded to the other interface, provided a virtual wire pair firewall policy allows this traffic. Traffic from other interfaces cannot be routed to the interfaces in a virtual wire pair. Redundant and 802.3ad aggregate (LACP) interfaces can be included in a virtual wire pair.

Virtual wire pairs are useful for a typical topology where MAC addresses do not behave normally. For example, port pairing can be used in a Direct Server Return (DSR) topology where the response MAC address pair may not match the request’s MAC address pair.

When creating a new virtual wire pair, the *Interface members* field displays interfaces without assigned addresses. Interfaces with assigned addresses are not displayed. Therefore, you cannot add to a virtual wire pair an interface with *Addressing mode* set to *DHCP*. If you change the interface settings to *Manual* with *IP/Netmask* set to *0.0.0.0/0.0.0.0*, you can add the interface to a virtual wire pair.

### Example

In this example, a virtual wire pair (port3 and port4) makes it easier to protect a web server that is behind a FortiGate operating as an Internal Segmentation Firewall (ISFW). Users on the internal network access the web server through the ISFW over the virtual wire pair.

<!-- page 339 -->

Interfaces used in a virtual wire pair cannot be used to access the ISFW FortiGate. Before creating a virtual wire pair, make sure you have a different port configured to allow admin access using your preferred protocol.

**To add a virtual wire pair using the GUI:**

**1.** Go to *Network > Interfaces*. **2.** Click *Create New > Virtual Wire Pair*. **3.** Enter a name for the virtual wire pair. **4.** Select the *Interface Members* to add to the virtual wire pair (*port3* and *port 4*). These interfaces cannot be part of a switch, such as the default LAN/internal interface. **5.** If required, enable *Wildcard VLAN* and set the *VLAN Filter*. **6.** Click *OK*.

**To add a virtual wire pair using the CLI:**

```
config system virtual-wire-pair
    edit "VWP-name"
        set member "port3" "port4"
        set wildcard-vlan disable
    next
end
```

**To create a virtual wire pair policy using the GUI:**

**1.** Go to *Policy & Objects > Firewall Virtual Wire Pair Policy*. **2.** Click *Create New*. **3.** In the *Virtual Wire Pair* field, click the *+* to add the virtual wire pair. **4.** Select the direction (arrows) that traffic is allowed to flow. **5.** Configure the other settings as needed. **6.** Click *OK*.

**To create a virtual wire pair policy using the CLI:**

```
config firewall policy
    edit 1
        set name "VWP-Policy"
        set srcintf "port3" "port4"
        set dstintf "port3" "port4"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set fsso disable
    next
end
```

<!-- page 340 -->
### Configuring multiple virtual wire pairs in a virtual wire pair policy

You can create a virtual wire pair policy that includes different virtual wire pairs in NGFW profile and policy mode. This reduces overhead to create multiple similar policies for each VWP. In NGFW policy mode, multiple virtual wire pairs can be configured in a *Security Virtual Wire Pair Policy* and *Virtual Wire Pair SSL Inspection &* *Authentication* policy.

The virtual wire pair settings must have wildcard VLAN enabled. When configuring a policy in the CLI, the virtual wire pair members must be entered in `srcintf` and `dstintf` as pairs.

**To configure multiple virtual wire pairs in a policy in the GUI:**

**1.** Configure the virtual wire pairs: **a.** Go to *Network > Interfaces* and click *Create New > Virtual Wire Pair*. **b.** Create a pair with the following settings:

| **Name** | test-vwp-1 |
|---|---|
| **Interface members** | wan1, wan2 |
| **Wildcard VLAN** | Enable |

**c.** Click *OK*. **d.** Click *Create New > Virtual Wire Pair* and create another pair with the following settings:

| **Name** | test-vwp-2 |
|---|---|
| **Interface members** | port19, port20 |
| **Wildcard VLAN** | Enable |

**e.** Click *OK*. **2.** Configure the policy: **a.** Go to *Policy & Objects > Firewall Virtual Wire Pair Policy* and click *Create New*. **b.** In the *Virtual Wire Pair* field, click the *+* to add *test-vwp-1* and *test-vwp-2*. Select the direction for each of the selected virtual wire pairs.

<!-- page 341 -->

**c.** Configure the other settings as needed. **d.** Click *OK*.

**To configure multiple virtual wire pairs in a policy in the CLI:**

**1.** Configure the virtual wire pairs:

```
config system virtual-wire-pair
    edit "test-vwp-1"
        set member "wan1" "wan2"
        set wildcard-vlan enable
    next
    edit "test-vwp-2"
        set member "port19" "port20"
        set wildcard-vlan enable
    next
end
```

**2.** Configure the policy:

```
config firewall policy
    edit 1
        set name "vwp1&2-policy"
        set srcintf "port19" "wan1"
        set dstintf "port20" "wan2"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set logtraffic all
    next
end
```

<!-- page 342 -->
### PRP handling in NAT mode with virtual wire pair

PRP (Parallel Redundancy Protocol) is supported in NAT mode for a virtual wire pair. This preserves the PRP RCT (redundancy control trailer) while the packet is processed by the FortiGate.

**To configure PRP handling on a device in NAT mode:**

**1.** Enable PRP in the VDOM settings:

```
(root) # config system settings
    set prp-trailer-action enable
end
```

**2.** Enable PRP in the NPU attributes:

```
(global) # config system npu
    set prp-port-in "port15"
    set prp-port-out "port16"
end
```

**3.** Configure the virtual wire pair:

```
(root) # config system virtual-wire-pair
    edit "test-vwp-1"
        set member "port15" "port16"
    next
end
```

### Using VLAN sub-interfaces in virtual wire pairs

VLAN sub-interfaces, such as regular 802.1Q and 802.1ad (QinQ), are allowed to be members of a virtual wire pair.

### Example

In this example, the FortiGate has two VLAN interfaces. The first interface is a QinQ (802.1ad) interface over the physical interface port3. The second interface is a basic 802.1Q VLAN interface over physical interface port5. These two interfaces are grouped in a virtual wire pair so that bi-directional traffic is allowed. This example demonstrates ICMP from the client (3.3.3.4) sent to the server (3.3.3.1).

<!-- page 343 -->

**To configure VLAN sub-interfaces in a virtual wire pair:**

**1.** Configure the QinQ interfaces:

```
config system interface
    edit "8021ad-port3"
        set vdom "vdom1"
        set vlan-protocol 8021ad
        set device-identification enable
        set role lan
        set snmp-index 31
        set interface "port3"
        set vlanid 3
    next
    edit "8021Q"
        set vdom "vdom1"
        set device-identification enable
        set role lan
        set snmp-index 32
        set interface "8021ad-port3"
        set vlanid 33
    next
end
```

**2.** Configure the 802.1Q interface:

```
config system interface
    edit "8021q-port5"
        set vdom "vdom1"
        set device-identification enable
        set role lan
        set snmp-index 33
        set interface "port5"
        set vlanid 5
    next
end
```

**3.** Configure the virtual wire pair:

```
config system virtual-wire-pair
    edit "VWP1"
        set member "8021Q" "8021q-port5"
    next
end
```

**4.** Configure the firewall policy:

```
config firewall policy
    edit 1
        set name "1"
        set srcintf "8021Q" "8021q-port5"
        set dstintf "8021Q" "8021q-port5"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
    next
end
```

<!-- page 344 -->
**To verify that bi-directional traffic passes through the FortiGate:**

```
# diagnose sys session filter policy
                                      1
# diagnose sys session list
session info: proto=1 proto_state=00 duration=18 expire=42 timeout=0 flags=00000000 socktype=0
sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/0
state=may_dirty br
npu
statistic(bytes/packets/allow_err): org=168/2/1 reply=168/2/1 tuples=2
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0
orgin->sink: org pre->post, reply pre->post dev=56->55/55->56 gwy=0.0.0.0/0.0.0.0
hook=pre dir=org act=noop 3.3.3.4:3072->3.3.3.1:8(0.0.0.0:0)
hook=post dir=reply act=noop 3.3.3.1:3072->3.3.3.4:0(0.0.0.0:0)
src_mac=08:5b:0e:71:bf:c6
                           dst_mac=d4:76:a0:5d:b2:de
misc=0 policy_id=1 pol_uuid_idx=534 auth_info=0 chk_client_info=0 vd=3
serial=00005f6c tos=ff/ff app_list=0 app=0 url_cat=0
rpdb_link_id=00000000 ngfwid=n/a
npu_state=0x4000c00 ofld-O ofld-R
npu info: flag=0x81/0x81, offload=8/8, ips_offload=0/0, epid=187/156, ipid=156/187,
vlan=0x0005/0x0021
vlifid=156/187, vtag_in=0x0005/0x0021 in_npu=1/1, out_npu=1/1, fwd_en=0/0, qid=0/5
total session 1
```

### DVLAN QinQ on NP7 platforms over virtual wire pairs

DVLAN 802.1ad and 802.1Q modes are supported on NP7 platforms over virtual wire pairs, which provides better performance and packet processing.

The default DVLAN mode is 802.1ad, but the DVLAN mode can be changed using `diagnose npu np7 dvlan-mode <dvlan_mode> {<npid> | all}`. The DVLAN mode can be applied to a specific NPID or all NPIDs. For example:

- `diagnose npu np7 dvlan-mode 802.1AD 0` will set NP0 to work in 802.1ad mode.

- `diagnose npu np7 dvlan-mode 802.1Q all` will set all NPUs to work in 802.1Q mode.

<!-- page 345 -->

A reboot is required for custom DVLAN settings to take effect. To avoid any inconveniences or disruptions, changing the DVLAN settings should be done during a scheduled downtime or maintenance window. The DVLAN mode should only be changed if you are solely using the virtual wire pair (VWP) and are seeking to enhance performance. Enabling this feature may impact VLAN interfaces within your network.

In the virtual wire pair settings, the `outer-vlan-id` can be set. This is the same value as the outer provider-tag (S-Tag).

**To configure the outer VLAN ID:**

```
config system virtual-wire-pair
    edit "dvlan-test"
        set member "port33" "port34"
        set wildcard-vlan enable
        set outer-vlan-id 1234
    next
end
```

### Enhanced multicast session key for virtual wire pair

FortiOS now adds ingress interface and VLAN ID as additional session keys for multicast traffic in virtual wire pair (VWP) configurations with wildcard-vlan enabled. This enhancement enables the FortiGate to create distinct multicast sessions for traffic returning through the same VWP on different VLANs, improving accuracy and ensuring optimal session handling.

### Example

<!-- page 346 -->

In this example, a VWP with wildcard-vlan enabled is created. A firewall policy and multicast policy are created. Multicast traffic goes through FortiGate multiple times in different directions, and distinct multicast sessions are created for traffic returning through the same VWP on different VLANs.

**To configure:**

**1.** Configure a virtual wire pair: The VWP contains members `a` and `b`, and *wildcard-vlan* is enabled.

```
config system virtual-wire-pair
    edit "vwp"
        set member "a" "b"
        set wildcard-vlan enable
    next
end
```

**2.** Configure a firewall policy: The firewall policy specifies VWP members `a` and `b` as source and destination interfaces.

```
config firewall policy
    edit 1
        set uuid dfb4861a-f6ff-51f0-888b-682470ce488d
        set srcintf "a" "b"
        set dstintf "b" "a"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
    next
end
```

**3.** Configure a multicast policy:

```
config firewall multicast-policy
    edit 1
        set uuid 9d6c29a4-f720-51f0-f60b-07a30ec0aaac
        set srcintf "any"
        set dstintf "any"
        set srcaddr "all"
        set dstaddr "all"
        set logtraffic all
    next
end
```

**4.** After multicast traffic flows, view the different multicast sessions in traffic logs:

```
1: date=2026-01-21 time=15:38:42 eventtime=1769038717948452847 tz="-0800" logid="0002000012"
type="traffic" subtype="multicast" level="notice" vd="root" srcip=10.1.1.1 identifier=13
srcintf="b" srcintfrole="undefined" dstip=225.1.1.1 dstintf="a" dstintfrole="undefined"
vlan=60 srccountry="Reserved" dstcountry="Reserved" sessionid=4089 proto=1 action="accept"
policyid=1 policytype="multicast-policy" poluuid="9d6c29a4-f720-51f0-f60b-07a30ec0aaac"
service="PING" trandisp="noop" appcat="unscanned" duration=181 sentbyte=168 rcvdbyte=0
sentpkt=2 rcvdpkt=0
2: date=2026-01-21 time=15:38:42 eventtime=1769038717948449960 tz="-0800" logid="0002000012"
type="traffic" subtype="multicast" level="notice" vd="root" srcip=10.1.1.1 identifier=13
srcintf="a" srcintfrole="undefined" dstip=225.1.1.1 dstintf="b" dstintfrole="undefined"
vlan=50 srccountry="Reserved" dstcountry="Reserved" sessionid=4088 proto=1 action="accept"
policyid=1 policytype="multicast-policy" poluuid="9d6c29a4-f720-51f0-f60b-07a30ec0aaac"
service="PING" trandisp="noop" appcat="unscanned" duration=181 sentbyte=168 rcvdbyte=0
sentpkt=2 rcvdpkt=0
3: date=2026-01-21 time=15:38:42 eventtime=1769038717940450742 tz="-0800" logid="0002000012"
type="traffic" subtype="multicast" level="notice" vd="root" srcip=10.1.1.1 identifier=13
srcintf="a" srcintfrole="undefined" dstip=225.1.1.1 dstintf="b" dstintfrole="undefined"
vlan=70 srccountry="Reserved" dstcountry="Reserved" sessionid=4090 proto=1 action="accept"
policyid=1 policytype="multicast-policy" poluuid="9d6c29a4-f720-51f0-f60b-07a30ec0aaac"
service="PING" trandisp="noop" appcat="unscanned" duration=181 sentbyte=168 rcvdbyte=0
sentpkt=2 rcvdpkt=0
```

<!-- page 347 -->
**5.** View the different multicast sessions using the `diagnose sys mcast-session list` command:

```
# diagnose sys mcast-session list
session info: id=4264 vf=0 vrf=0 proto=1 10.1.1.1.16->225.1.1.1.8
used=2 path=1 duration=167 expire=13 indev=11 vlanid=50 pkts=2 bytes=168
state=0000001a: tp npu-cap offloaded
session-npu-info: ipid/vlifid=9/9 vlanid/vtag_in=50/50 in_npuid=1 tae_index=0 qid=1 fwd_
map=0x00000000
path: log offloaded policy=1, outdev=12, tos=0xff
act-npu-info:
               ipid/vlifid=9/9 vlanid/vtag_in=50/50 in_npu_id=1, out_npuid=1 epid=10 fwd=0
session info: id=4265 vf=0 vrf=0 proto=1 10.1.1.1.16->225.1.1.1.8
used=2 path=1 duration=167 expire=13 indev=12 vlanid=60 pkts=2 bytes=168
state=0000001a: tp npu-cap offloaded
session-npu-info: ipid/vlifid=10/10 vlanid/vtag_in=60/60 in_npuid=1 tae_index=0 qid=2 fwd_
map=0x00000000
path: log offloaded policy=1, outdev=11, tos=0xff
act-npu-info:
               ipid/vlifid=10/10 vlanid/vtag_in=60/60 in_npu_id=1, out_npuid=1 epid=9 fwd=0
session info: id=4266 vf=0 vrf=0 proto=1 10.1.1.1.16->225.1.1.1.8
used=2 path=1 duration=167 expire=13 indev=11 vlanid=70 pkts=2 bytes=168
state=0000001a: tp npu-cap offloaded
session-npu-info: ipid/vlifid=9/9 vlanid/vtag_in=70/70 in_npuid=1 tae_index=0 qid=7 fwd_
map=0x00000000
path: log offloaded policy=1, outdev=12, tos=0xff
act-npu-info:
               ipid/vlifid=9/9 vlanid/vtag_in=70/70 in_npu_id=1, out_npuid=1 epid=10 fwd=0
Total 3 sessions
```

<!-- page 348 -->
## Enhanced MAC VLAN

The Media Access Control (MAC) Virtual Local Area Network (VLAN) feature in Linux allows you to configure multiple virtual interfaces with different MAC addresses (and therefore different IP addresses) on a physical interface.

FortiGate implements an enhanced MAC VLAN consisting of a MAC VLAN with bridge functionality. Because each MAC VLAN has a unique MAC address, virtual IP addresses (VIPs) and IP pools are supported, and you can disable Source Network Address Translation (SNAT) in policies.

MAC VLAN cannot be used in a transparent mode virtual domain (VDOM). In a transparent mode VDOM, a packet leaves an interface with the MAC address of the original source instead of the interface’s MAC address. FortiGate implements an enhanced version of MAC VLAN where it adds a MAC table in the MAC VLAN which learns the MAC addresses when traffic passes through.

If you configure a VLAN ID for an enhanced MAC VLAN, it won’t join the switch of the underlying interface. When a packet is sent to this interface, a VLAN tag is inserted in the packet and the packet is sent to the driver of the underlying interface. When the underlying interface receives a packet, if the VLAN ID doesn’t match, it won’t deliver the packet to this enhanced MAC VLAN interface.

When using a VLAN ID, the ID and the underlying interface must be a unique pair, even if the belong to different VDOMs. This is because the underlying, physical interface uses the VLAN ID as the identifier to dispatch traffic among the VLAN and enhanced MAC VLAN interfaces.

If you use an interface in an enhanced MAC VLAN, do not use it for other purposes such as a management interface, HA heartbeat interface, or in Transparent VDOMs.

If a physical interface is used by an EMAC VLAN interface, you cannot use it in a Virtual Wire Pair.

In high availability (HA) configurations, enhanced MAC VLAN is treated as a physical interface. It’s assigned a unique physical interface ID and the MAC table is synchronized with the secondary devices in the same HA cluster.

In HA configurations, FortiGate assigns a virtual MAC to each interface. Virtual interfaces, such as EMAC VLAN interfaces with underlying NPU VLINK interface, are an exception and do not get assigned virtual MAC addresses.

### Example 1: Enhanced MAC VLAN configuration for multiple VDOMs that use the same interface or VLAN

In this example, a FortiGate is connected, through port 1 to a router that’s connected to the Internet. Three VDOMs share the same interface (port 1) which connects to the same router that’s connected to the Internet. Three enhanced MAC VLAN interfaces are configured on port 1 for the three VDOMs. The enhanced MAC VLAN interfaces are in the same IP subnet segment and each have unique MAC addresses.

The underlying interface (port 1) can be a physical interface, an aggregate interface, or a VLAN interface on a physical or aggregate interface.

<!-- page 349 -->

**To configure enhanced MAC VLAN for this example in the CLI:**

```
config system interface
    edit port1.emacvlan1
        set vdom VDOM1
        set type emac-vlan
        set interface port1
    next
    edit port 1.emacvlan2
        set vdom VDOM2
        set type emac-vlan
        set interface port1
    next
    edit port1.emacvlan3
        set vdom VDOM3
        set type emac-vlan
        set interface port1
    next
end
```

### Example 2: Enhanced MAC VLAN configuration for shared VDOM links among multiple VDOMs

In this example, multiple VDOMs can connect to each other using enhanced MAC VLAN on network processing unit (NPU) virtual link (Vlink) interfaces.

FortiGate VDOM links (NPU-Vlink) are designed to be peer-to-peer connections and VLAN interfaces on NPU Vlink ports use the same MAC address. Connecting more than two VDOMs using NPU Vlinks and VLAN interfaces is not recommended as the VLAN interfaces share the same MAC address. To avoid overlapping MAC addresses on the same NPU Vlink, use EMAC VLANs instead.

<!-- page 350 -->

**To configure enhanced MAC VLAN for this example in the CLI:**

```
config system interface
    edit npu0_vlink0.emacvlan1
        set vdom VDOM1
        set type emac-vlan
        set interface npu0_vlink0
    next
    edit npu0_vlink0.emacvlan2
        set vdom VDOM3
        set type emac-vlan
        set interface npu0_vlink0
    next
    edit npu0_vlink1.emacvlan1
        set vdom VDOM2
        set type emac-vlan
        set interface npu0_vlink1
    next
end
```

### Example 3: Enhanced MAC VLAN configuration for unique MAC addresses for each VLAN interface on the same physical port

Some networks require a unique MAC address for each VLAN interface when the VLAN interfaces share the same physical port. In this case, the enhanced MAC VLAN interface is used the same way as normal VLAN interfaces.

To configure this, use the `set vlanid` command for the VLAN tag. The VLAN ID and interface must be a unique pair, even if they belong to different VDOMs.

**To configure enhanced MAC VLAN:**

```
  config system interface
     edit <interface-name>
         set type emac-vlan
         set vlanid <VLAN-ID>
         set interface <physical-interface>
    next
end
```

<!-- page 351 -->
FortiGate supports a maximum of 512 EMAC VLAN interfaces per underlying interface, and a maximum of 600 MAC addresses including EMAC VLAN interfaces.

## VXLAN

Virtual Extensible LAN (VXLAN) is a network virtualization technology used in large cloud computing deployments. It encapsulates layer 2 Ethernet frames within layer 3 IP packets using the UDP transport protocol on port 4789. VXLAN endpoints that terminate VXLAN tunnels can be virtual or physical switch ports, and are known as VXLAN tunnel endpoints (VTEPs).

**Sample VXLAN packet**

A VXLAN packet encapsulation occurs by first inserting a VXLAN header in front of the original layer 2 frame. This VXLAN header uses 3 B for the VNID that is used to identify the VXLAN segment, meaning that there are 16,777,215 different possible VNIDs. This allows for more unique LAN segments than possible VLANs. The original frame and the VXLAN header are then encapsulated into the UDP payload. The outer IP header allows it to be routed and transported over a layer 3 network, thus providing a layer 2 overlay scheme over a layer 3 network.

This equates to 50 B of overhead over the original frame: 14 B (Ethernet) + 20 B (IPv4) + 8 B (UDP) + 8 B (VXLAN headers). Since fragmenting a VXLAN packet is not recommended, it is advisable to increase the MTU size to 1550 B or above if possible, or to decrease the TCP MSS size inside a firewall policy.

For more information about VXLAN, see RFC 7348.

The following topics provide information about VXLAN:

- General VXLAN configuration and topologies on page 352

- VLAN inside VXLAN on page 356

- Virtual wire pair with VXLAN on page 358

- VXLAN over IPsec tunnel with virtual wire pair on page 360

- VXLAN over IPsec using a VXLAN tunnel endpoint on page 364

- VXLAN with MP-BGP EVPN on page 370

- EVPN support for VXLAN Anycast gateway and type-5 routing on page 383

- VXLAN troubleshooting on page 399

<!-- page 352 -->

### General VXLAN configuration and topologies

This topic describes general VXLAN configurations and commonly used topologies. In the most basic configuration, a FortiGate is configured as a VXLAN tunnel endpoint (VTEP).

**To configure a FortiGate as a VTEP:**

**1.** Configure the local interface:

```
config system vxlan
    edit <name>
        set interface <string>
        set vni <integer>
        set ip-version {ipv4-unicast | ipv6-unicast | ipv4-multicast | ipv6-multicast}
        set dstport <integer>
        set remote-ip <IP_address>
        set remote-ip6 <IP_address>
    next
end
```

| `interface <string>` | Set the local outgoing interface for the VXLAN encapsulated traffic. |
|---|---|
| `vni <integer>` | Set the VXLAN network ID. |
| `ip-version {ipv4-unicast \|` `ipv6-unicast \| ipv4-` `multicast \| ipv6-` `multicast}` | Set the IP version to use for the VXLAN device and communication over VXLAN (default = ipv4-unicast). |
| `dstport <integer>` | Set the VXLAN destination port (default = 4789). |
| `remote-ip <IP_address>` | Set the IPv4 address of the remote VXLAN endpoint. |
| `remote-ip6 <IP_address>` | Set the IPv6 address of the remote VXLAN endpoint. |

The VXLAN system interface is automatically created with a `vxlan` type. **2.** Configure the VXLAN interface settings:

```
config system interface
    edit <name>
        set vdom <string>
        set type vxlan
        set ip <IP_address>
        set allowaccess {ping https ssh http telnet fgfm radius-acct probe-response fabric ftm
speed-test}
    next
end
```

**3.** Connect the internal interface and VXLAN interface to the same L2 network.

- Connect using a software switch:

```
config system switch-interface
    edit <name>
        set vdom <string>
        set member <member_1> <member_2> ... <member_n>
        set intra-switch-policy {implicit | explicit}
    next
end
```

<!-- page 353 -->
| `member <member_1>` `<member_2> ...` `<member_n>` | Enter the VXLAN interface and other physical or virtual interfaces that will share the L2 network. When adding an interface member to a software switch, it cannot have an IP address or be referenced in any other settings. For newly created VLAN interfaces, it is advised to change the role from LAN to undefined so that an address is not automatically assigned. |
|---|---|
| `intra-switch-policy` `{implicit \|` `explicit}` | Allow any traffic between switch interfaces or require firewall policies to allow traffic between switch interfaces: • `implicit`: traffic between switch members is implicitly allowed. • `explicit`: traffic between switch members must match firewall policies (explicit firewall policies are required to allow traffic between members). When in explicit mode, traffic can be offloaded to SOC4/SOC5/NP6/NP7 processors. |

- Connect using a virtual wire pair:

```
config system virtual-wire-pair
    edit <name>
        set member <member_1> <member_2>
        set wildcard-vlan {enable | disable}
        set vlan-filter <filter>
    next
end
```

| `member <member_1>` `<member_2>` | Enter the VXLAN interface and other physical or virtual interface that will share the L2 network. |
|---|---|
| `wildcard-vlan {enable \|` `disable}` | Enable/disable wildcard VLAN. Disable to prevent VLAN-tagged traffic between the members of the virtual wire pair (default). Enable for VLAN tags to be allowed between the members. |
| `vlan-filter <filter>` | When wildcard-vlan is enabled, set the VLAN filter to specify which VLANs are allowed. By default, an empty vlan-filter allows all VLANs. |

**4.** If using a virtual wire pair, configure a firewall policy that allows bi-directional traffic between the members of the virtual wire pair and inspection between them:

```
config firewall policy
    edit <id>
        set name <name>
        set srcintf <member_1> <member_2>
        set dstintf <member_1> <member_2>
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
    next
end
```

<!-- page 354 -->
### Topologies

Many topologies can be deployed with VXLAN. A FortiGate can connect to VXLAN endpoints that are Fortinet devices or devices from other vendors. In the following topologies, it is assumed that at least one of the VTEPs is a FortiGate. The second VTEP can be any vendor.

**Basic VXLAN between two VTEPs**

In this topology, a FortiGate (VTEP 1) is configured with a VXLAN interface over port1 where the `remote-ip` points to port1 of VTEP 2. The VXLAN interface and port2 can be associated with the same L2 network by making them members of either a software switch or a virtual wire pair. Devices under the L2 switches are part of the same L2 network.

See Virtual wire pair with VXLAN on page 358 for an example configuration.

**VXLAN between two VTEPs with wildcard VLANs**

In this topology, a FortiGate (VTEP 1) is configured with a VXLAN interface over port1 where the `remote-ip` points to port1 of VTEP 2. The VXLAN interface is combined with port2 into the same L2 network using a virtual wire pair. The virtual wire pair allows wildcard VLANs to pass, which allows VLAN tags to be encapsulated over VXLAN. As a result, VLANs can span different switches over VXLAN.

Variations of these two scenarios can also be found in FortiGate to FortiSwitch FortiLink connections over VXLAN. See Deployment procedures in the FortiSwitch VXLAN Deployment Guide for example configurations.

<!-- page 355 -->

**VXLAN between two VTEPs over IPsec**

In scenarios where VTEPs are located in different sites and traffic must be secured between the sites, VXLAN will need to be encrypted over IPsec. The VXLAN interface must use the IPsec interface as its outgoing interface. The `remote-ip` must be configured as the IP of the remote IPsec gateway. The VXLAN interface can be combined with port2 into the same L2 network using a software switch or virtual wire pair. Devices under the L2 switches can communicate with each other.

See VXLAN over IPsec tunnel with virtual wire pair on page 360 for an example configuration. A variation of this scenario is explained in FortiGate LAN extension on page 1108 and in FortiExtender as FortiGate LAN extension (FortiExtender FortiGate-Managed Administration Guide).

**VXLAN between multiple VTEPs in an IPsec hub and spoke topology**

In this topology, an IPsec VPN hub and spoke overlay network is already configured between sites. To allow networks behind the hub and spokes to be connected together, each spoke has a VXLAN connection to the hub, and the hub allows interconnection between its private network and each of the VXLAN interfaces to the spokes. In this scenario, the private networks behind each spoke are actually on the same L2 network as the private network behind the hub.

See VXLAN over IPsec using a VXLAN tunnel endpoint on page 364 for an example configuration.

<!-- page 356 -->

### VLAN inside VXLAN

VLANs can be assigned to VXLAN interfaces. In a data center network where VXLAN is used to create an L2 overlay network and for multitenant environments, a customer VLAN tag can be assigned to VXLAN interface. This allows the VLAN tag from VLAN traffic to be encapsulated within the VXLAN packet.

**To configure VLAN inside VXLAN on HQ1:**

**1.** Configure VXLAN:

```
config system vxlan
    edit "vxlan1"
        set interface port1
        set vni 1000
        set remote-ip 173.1.1.1
    next
end
```

**2.** Configure system interface:

```
config system interface
    edit vlan100
        set vdom root
        set vlanid 100
        set interface dmz
    next
    edit vxlan100
        set type vlan
        set vlanid 100
        set vdom root
        set interface vxlan1
    next
end
```

**3.** Configure software-switch:

```
config system switch-interface
    edit sw1
        set vdom root
        set member vlan100 vxlan100
        set intra-switch-policy implicit
    next
end
```

<!-- page 357 -->
The default `intra-switch-policy implicit` behavior allows traffic between member interfaces within the switch. Therefore, it is not necessary to create firewall policies to allow this traffic.

Instead of creating a software-switch, it is possible to use a virtual-wire-pair as well. See Virtual wire pair with VXLAN on page 358.

**To configure VLAN inside VXLAN on HQ2:**

**1.** Configure VXLAN:

```
config system vxlan
    edit "vxlan2"
        set interface port25
        set vni 1000
        set remote-ip 173.1.1.2
    next
end
```

**2.** Configure system interface:

```
config system interface
    edit vlan100
        set vdom root
        set vlanid 100
        set interface port20
    next
    edit vxlan100
        set type vlan
        set vlanid 100
        set vdom root
        set interface vxlan2
    next
end
```

**3.** Configure software-switch:

```
config system switch-interface
    edit sw1
        set vdom root
        set member vlan100 vxlan100
    next
end
```

**To verify the configuration:**

Ping PC1 from PC2.

The following is captured on HQ2:

<!-- page 358 -->

This captures the VXLAN traffic between 172.1.1.1 and 172.1.1.2 with the VLAN 100 tag inside.

### Virtual wire pair with VXLAN

Virtual wire pairs can be used with VXLAN interfaces.

In this examples, VXLAN interfaces are added between FortiGate HQ1 and FortiGate HQ2, a virtual wire pair is added in HQ1, and firewall policies are created on both HQ1 and HQ2.

**To create VXLAN interface on HQ1:**

```
config system interface
    edit "port11"
        set vdom "root"
        set ip 10.2.2.1 255.255.255.0
        set allowaccess ping https ssh snmp telnet
    next
end
config system vxlan
    edit "vxlan1"
        set interface "port11"
        set vni 1000
        set remote-ip "10.2.2.2"
    next
end
```

<!-- page 359 -->
**To create VXLAN interface on HQ2:**

```
config system interface
    edit "port11"
        set vdom "root"
        set ip 10.2.2.2 255.255.255.0
        set allowaccess ping https ssh snmp http
    next
end
config system vxlan
    edit "vxlan1"
        set interface "port11"
        set vni 1000
        set remote-ip "10.2.2.1"
    next
end
config system interface
    edit "vxlan1"
        set vdom "root"
        set ip 10.1.100.2 255.255.255.0
        set allowaccess ping https ssh snmp
    next
end
```

**To create a virtual wire pair on HQ1:**

```
config system virtual-wire-pair
    edit "vwp1"
        set member "port10" "vxlan1"
    next
end
```

**To create a firewall policy on HQ1:**

```
config firewall policy
    edit 5
        set name "vxlan-policy"
        set srcintf "port10" "vxlan1"
        set dstintf "port10" "vxlan1"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set ssl-ssh-profile "certificate-inspection"
        set av-profile "default"
        set webfilter-profile "default"
        set dnsfilter-profile "default"
        set ips-sensor "default"
        set application-list "default"
        set fsso disable
    next
end
```

<!-- page 360 -->
**To create a firewall policy on HQ2:**

```
config firewall policy
    edit 5
        set name "1"
        set srcintf "port13"
        set dstintf "vxlan1"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set fsso disable
        set nat enable
    next
end
```

### VXLAN over IPsec tunnel with virtual wire pair

VXLAN can be used to encapsulate VLAN traffic over a Layer 3 network. Using IPsec VPN tunnels to secure a connection between two sites, VXLAN can encapsulate VLAN traffic over the VPN tunnel to extend the VLANs between the two sites.

In this example, a site-to-site VPN tunnel is formed between two FortiGates. A VXLAN is configured over the IPsec interface. Multiple VLANs are connected to a switch behind each FortiGate. Host1 and Host2 are connected to VLAN10 on the switches on each site, and Host21 and Host22 are connected to VLAN20. Using virtual wire pairs, the internal interface (port1) will be paired with the VXLAN interface (vxlan) to allow VLAN traffic to pass through in either direction.

<!-- page 361 -->

**To configure FGT-A:**

**1.** Configure the WAN interface:

```
config system interface
    edit "wan1"
        set vdom "root"
        set ip 11.11.11.11 255.255.255.0
        set allowaccess ping https ssh http fgfm
        set type physical
        set role wan
        set snmp-index 1
    next
end
```

**2.** Configure a static route to send all traffic out the WAN interface:

```
config router static
    edit 1
        set gateway 11.11.11.1
        set device "wan1"
    next
end
```

**3.** Configure the IPsec tunnel:

```
config vpn ipsec phase1-interface
    edit "ipsec"
        set interface "wan1"
        set peertype any
        set proposal aes256-sha1
        set remote-gw 22.22.22.22
        set psksecret **********
    next
end
config vpn ipsec phase2-interface
    edit "ipsec"
        set phase1name "ipsec"
        set proposal aes256-sha1
        set auto-negotiate enable
    next
end
```

**4.** Configure local and remote IP addresses for the IPsec interface:

```
config system interface
    edit "ipsec"
        set ip 10.200.0.1 255.255.255.255
        set remote-ip 10.200.0.2 255.255.255.252
    next
end
```

**5.** Configure the VXLAN interface and bind it to the IPsec interface:

<!-- page 362 -->

```
config system vxlan
    edit "vxlan"
        set interface "ipsec"
        set vni 10
        set remote-ip "10.200.0.2"
    next
end
```

The remote IP address is the address of the remote IPsec peer. **6.** Configure a virtual wire pair with the port1 and vxlan interfaces as members:

```
config system virtual-wire-pair
    edit "vwp"
        set member "port1" "vxlan"
        set wildcard-vlan enable
    next
end
```

The interfaces added to the virtual wire pair cannot be part of a switch, such as the default internal interface. By enabling wildcard VLANs on the virtual wire pair, all VLAN tagged traffic that is allowed by the virtual wire pair firewall policies passes through the pair. **7.** Configure a virtual wire pair firewall policy to allow traffic between the port1 and vxlan interfaces:

```
config firewall policy
    edit 4
        set name "vwp-pol"
        set srcintf "port1" "vxlan"
        set dstintf "port1" "vxlan"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
    next
end
```

**To configure FGT-B**

**1.** Configure the WAN interface:

```
config system interface
    edit "wan1"
        set vdom "root"
        set ip 22.22.22.22 255.255.255.0 255.255.255.0
        set allowaccess ping https ssh http fgfm
        set type physical
        set role wan
        set snmp-index 1
    next
end
```

<!-- page 363 -->
**2.** Configure a static route to send all traffic out the WAN interface:

```
config router static
    edit 1
        set gateway 22.22.22.2
        set device "wan1"
    next
end
```

**3.** Configure the IPsec tunnel:

```
config vpn ipsec phase1-interface
    edit "ipsec"
        set interface "wan1"
        set peertype any
        set proposal aes256-sha1
        set remote-gw 11.11.11.11
        set psksecret **********
    next
end
config vpn ipsec phase2-interface
    edit "ipsec"
        set phase1name "ipsec"
        set proposal aes256-sha1
        set auto-negotiate enable
    next
end
```

**4.** Configure local and remote IP addresses for the IPsec interface:

```
config system interface
    edit "ipsec"
        set ip 10.200.0.2 255.255.255.255
        set remote-ip 10.200.0.1 255.255.255.252
    next
end
```

**5.** Configure the VXLAN interface and bind it to the IPsec interface:

```
config system vxlan
    edit "vxlan"
        set interface "ipsec"
        set vni 10
        set remote-ip "10.200.0.1"
    next
end
```

The remote IP address is the address of the remote IPsec peer. **6.** Configure a virtual wire pair with the port1 and vxlan interfaces as members:

```
config system virtual-wire-pair
    edit "vwp"
        set member "port1" "vxlan"
        set wildcard-vlan enable
    next
end
```

<!-- page 364 -->
**7.** Configure a firewall policy to allow traffic between the port1 and vxlan interfaces:

```
config firewall policy
    edit 4
        set name "vwp-pol"
        set srcintf "port1" "vxlan"
        set dstintf "port1" "vxlan"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
    next
end
```

### Test the configuration

**To test the configuration, ping Host2 (VLAN10: 192.168.10.2/24) from Host1 (VLAN10: 192.168.10.1/24):**

```
C:\>ping 192.168.10.2
Pinging 192.168.10.2 with 32 bytes of data:
Reply from 192.168.10.2: bytes=32 time=8ms TTL=56
Reply from 192.168.10.2: bytes=32 time=8ms TTL=56
Reply from 192.168.10.2: bytes=32 time=8ms TTL=56
Reply from 192.168.10.2: bytes=32 time=11ms TTL=56
Ping statistics for 192.168.10.2:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 8ms, Maximum = 11ms, Average = 8ms
```

Host21 should also be able to ping Host22.

### VXLAN over IPsec using a VXLAN tunnel endpoint

This example describes how to implement VXLAN over IPsec VPN using a VXLAN tunnel endpoint (VTEP).

<!-- page 365 -->

This example uses a hub and spoke topology. Dialup VPN is used because it allows a single phase 1 dialup definition on the hub FortiGate. Additional spoke tunnels are added with minimal changes to the hub by adding a user account and VXLAN interface for each spoke. Spoke-to-spoke communication is established through the hub. This example assumes that the authentication users and user groups have already been created. While this topology demonstrates hub and spoke with dialup tunnels with XAuth authentication, the same logic can be applied to a static VPN with or without XAuth.

IPsec tunnel interfaces are used to support VXLAN tunnel termination. An IP address is set for each tunnel interface. Ping access is allowed for troubleshooting purposes.

VTEPs are created on the hub and each spoke to forward VXLAN traffic through the IPsec tunnels. VXLAN encapsulates OSI layer 2 Ethernet frames within layer 3 IP packets. You will need to either combine the internal port1 and VXLAN interface into a soft switch, or create a virtual wire pair so that devices behind port1 have direct layer 2 access to remote peers over the VXLAN tunnel. This example uses a switch interface on the hub and a virtual wire pair on the spokes to demonstrate the two different methods.

In order to apply an IPsec VPN interface on the VXLAN interface setting, `net-device` must be disabled in the IPsec VPN phase 1 settings.

**To configure the hub FortiGate:**

**1.** Configure the IPsec phase 1 interface:

```
  config vpn ipsec phase1-interface
     edit "SPOKES"
         set type dynamic
         set interface "port2"
         set mode aggressive
         set peertype one
         set net-device disable
         set proposal aes256-sha256
         set xauthtype auto
         set authusrgrp "SPOKES"
         set peerid "SPOKES"
         set psksecret <secret>
    next
end
```

<!-- page 366 -->
**2.** Configure the IPsec phase 2 interface:

```
config vpn ipsec phase2-interface
    edit "SPOKES"
        set phase1name "SPOKES"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm
chacha20poly1305
    next
end
```

**3.** Configure the IPsec VPN policy that allows VXLAN traffic between the spokes:

```
config firewall policy
    edit 1
        set name "VXLAN_SPOKE_to_SPOKE"
        set srcintf "SPOKES"
        set dstintf "SPOKES"
        set srcaddr "NET_192.168.255.0"
        set dstaddr "NET_192.168.255.0"
        set action accept
        set schedule "always"
        set service "UDP_4789"
        set logtraffic all
        set fsso disable
    next
end
```

**4.** Configure the IPsec tunnel interfaces (the remote IP address is not used, but it is necessary for this configuration):

```
config system interface
    edit "SPOKES"
        set vdom "root"
        set ip 192.168.255.1 255.255.255.255
        set allowaccess ping
        set type tunnel
        set remote-ip 192.168.255.254 255.255.255.0
        set snmp-index 12
        set interface "port2"
    next
end
```

**5.** Configure the VXLAN interfaces. Each spoke requires a VXLAN interface with a different VNI. The remote IP is the tunnel interfaces IP of the spokes. **a.** Spoke 1:

```
config system VXLAN
    edit "SPOKES_VXLAN1"
        set interface "SPOKES"
        set vni 1
        set remote-ip "192.168.255.2"
    next
end
```

<!-- page 367 -->
**b.** Spoke 2:

```
config system VXLAN
    edit "SPOKES_VXLAN2"
        set interface "SPOKES"
        set vni 2
        set remote-ip "192.168.255.3"
    next
end
```

**To configure the spoke FortiGates:**

**1.** Configure the IPsec phase 1 interface:

```
config vpn ipsec phase1-interface
    edit "HUB"
        set interface "port2"
        set mode aggressive
        set peertype any
        set net-device disable
        set proposal aes256-sha256
        set localid "SPOKES"
        set xauthtype client
        set authusr "SPOKE1"
        set authpasswd <secret>
        set remote-gw <hub public IP>
        set psksecret <secret>
    next
end
```

**2.** Configure the IPsec phase 2 interface:

```
config vpn ipsec phase2-interface
    edit "HUB"
        set phase1name "HUB"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm
chacha20poly1305
        set auto-negotiate enable
        set src-subnet 192.168.255.2 255.255.255.255
    next
end
```

The hub FortiGate inserts a reverse route pointing to newly established tunnel interfaces for any of the subnets that the spoke FortiGate's source quick mode selectors provides. This is why you should set the tunnel IP address here.

**3.** Configure the IPsec VPN policy:

<!-- page 368 -->

```
config firewall policy
    edit 1
        set name "VTEP_IPSEC_POLICY"
        set srcintf "HUB"
        set dstintf "HUB"
        set srcaddr "none"
        set dstaddr "none"
        set action accept
        set schedule "always"
        set service "PING"
        set logtraffic disable
        set fsso disable
    next
end
```

**4.** Configure the IPsec tunnel interface:

```
config system interface
    edit "HUB"
        set vdom "root"
        set ip 192.168.255.2 255.255.255.255
        set allowaccess ping
        set type tunnel
        set remote-ip 192.168.255.1 255.255.255.0
        set snmp-index 12
        set interface "port2"
    next
end
```

**5.** Configure the VXLAN interfaces (the remote IP is the tunnel interface IP of the hub): **a.** Spoke 1:

```
config system VXLAN
    edit "HUB_VXLAN"
        set interface "HUB"
        set vni 1
        set remote-ip "192.168.255.1"
    next
end
```

**b.** Spoke 2:

```
config system VXLAN
    edit "HUB_VXLAN"
        set interface "HUB"
        set vni 2
        set remote-ip "192.168.255.1"
    next
end
```

<!-- page 369 -->
**To bind the VXLAN interface to the internal interface:**

**1.** Configure a switch interface on the hub:

```
config system switch-interface
    edit "SW"
        set vdom "root"
        set member "port1" "SPOKES_VXLAN1" "SPOKES_VXLAN2"
        set intra-switch-policy {implicit | explicit}
    next
end
```

Allowing intra-switch traffic is implicitly allowed by default. Use `set intra-switch-policy` `explicit` to require firewall policies to allow traffic between switch interfaces.

**2.** Configure a virtual wire pair on the spokes:

```
config system virtual-wire-pair
    edit "VWP"
        set member "HUB_VXLAN" "port1"
    next
end
```

The virtual wire pair requires an explicit policy to allow traffic between interfaces.

**To test the configuration:**

**1.** Ping the hub FortiGate from the spoke FortiGate:

```
user@pc-spoke1:~$ ping 192.168.1.1 -c 3
PING 192.168.1.1 (192.168.1.1) 56(84) bytes of data.
64 bytes from 192.168.1.1: icmp_seq=1 ttl=64 time=1.24 ms
64 bytes from 192.168.1.1: icmp_seq=2 ttl=64 time=0.672 ms
64 bytes from 192.168.1.1: icmp_seq=3 ttl=64 time=0.855 ms
--- 192.168.1.1 ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 2002 ms
rtt min/avg/max/mdev = 0.672/0.923/1.243/0.239 ms
```

**2.** Sniff traffic on the hub FortiGate:

```
# diagnose sniffer packet any 'icmp or (udp and port 4789)' 4 0
interfaces=[any] filters=[icmp or (udp and port 4789)]
15:00:01.438230 SPOKES in 192.168.255.2.4790 -&gt; 192.168.255.1.4789: udp 106
15:00:01.438256 SPOKES_VXLAN1 in 192.168.1.2 -&gt; 192.168.1.1: icmp: echo request
15:00:01.438260 port1 out 192.168.1.2 -&gt; 192.168.1.1: icmp: echo request
15:00:01.438532 port1 in 192.168.1.1 -&gt; 192.168.1.2: icmp: echo reply
15:00:01.438536 SPOKES_VXLAN1 out 192.168.1.1 -&gt; 192.168.1.2: icmp: echo reply
15:00:01.438546 SPOKES out 192.168.255.1.4851 -&gt; 192.168.255.2.4789: udp 106
```

<!-- page 370 -->
### VXLAN with MP-BGP EVPN

FortiOS supports VXLAN as implemented according to RFC 7348. Currently, VXLAN relies on determining the MAC address of the destination host by using address resolution protocol (ARP) broadcast frames encapsulated in multicast packets.

- A multicast group is maintained with all the VXLAN tunnel endpoints (VTEPs) associated with the same VXLAN, namely, with the same VXLAN network identifier (VNI).

- The multicast packets that encapsulate ARP broadcast frames are sent to this multicast group, and then the destination host replies to the source host using unicast IP packet encapsulated using VXLAN.

- The source and destination FortiGates as VTEPs each maintain a mapping of MAC addresses to remote VTEPs.

As with non-VXLAN traffic, VXLAN relies on the preceding ARP process, commonly known as flood-and-learn that floods the network with broadcast frames encapsulated as multicast packets to learn MAC addresses. In the RFC 7348 implementation of VXLAN, the data plane is simultaneously used as a control plane.

The following topology demonstrates how flood-and-learn uses ARP broadcast traffic flooded throughout the VXLAN for PC A to learn PC D's MAC address when PC A tries to connect to PC D.

Multiprotocol Border Gateway Protocol Ethernet Virtual Private Network (MP-BGP EVPN) support for VXLAN allows for learning MAC addresses in a way that is more suitable for large deployments than flood-and-learn.

MP-BGP EVPN is a standards-based control plane that supports the distribution of attached host MAC and IP addresses using MP-BGP, namely, using the EVPN address family and MAC addresses treated as routing entries in BGP. As a control plane that is separate from the data plane, MP-BGP EVPN avoids flood-and-learn in the network, and the wide use of BGP as an external gateway protocol on the internet proves its ability to scale well with large deployments. The following topology demonstrates how MP-BGP EVPN distributes route type 2 MAC/IP advertisement routes among VTEPs in the VXLAN, and minimizes ARP broadcast traffic required for PC A to learn PC D's MAC address when PC A tries to connect to PC D.

<!-- page 371 -->

MP-BGP EVPN supports the following features:

- Route type 2 (MAC/IP advertisement route) and route type 3 (inclusive multicast Ethernet tag route)

- Intra-subnet communication

- Single-homing use cases

- VLAN-based service, namely, there is only one broadcast domain per EVPN instance (EVI). This is due to the current VXLAN design that supports a single VNI for a VXLAN interface.

- EVPN running on IPv4 unicast VXLAN

- Egress replication for broadcast, unknown unicast, and multicast (BUM) traffic

- VXLAN MAC learning from traffic

- IP address local learning

- ARP suppression

For more information about MP-BGP EVPN, see RFC 7432. For more information about EVPN and VXLAN, see RFC 8365.

Currently, MP-BGP EVPN supports only VRF 0.

### Basic MP-BGP EVPN configuration

The MP-BGP EVPN feature builds on the CLI commands used for configuring VXLAN using a VXLAN tunnel endpoint (VTEP). See General VXLAN configuration and topologies on page 352 for more details.

After configuring VXLAN using a VTEP, the following CLI commands are configured to enable MP-BGP EVPN on each VTEP.

<!-- page 372 -->

**To configure MP-BGP EVPN on each VTEP:**

**1.** Configure the EVPN settings:

```
config system evpn
    edit <id>
        set rd {AA | AA:NN | A.B.C.D:NN}
        set import-rt <AA:NN>
        set export-rt <AA:NN>
        set ip-local-learning {enable | disable}
        set arp-suppression {enable | disable}
    next
end
```

The `ip-local-learning` setting is used to enable/disable monitoring the local ARP table of the switch interface to learn the IP/MAC bindings, and advertise them to neighbors. This setting is disabled by default, but must be enabled when configuring MP-BGP EVPN. The `arp-suppression` setting is used to enable/disable using proxy ARP to perform suppression of ARP discovery using the flood-and-learn approach. This setting is disabled by default. When enabled, proxy ARP entries are added on the switch interface to suppress the ARP flooding of known IP/MAC bindings, which were learned by the MP-BGP EVPN control plane. **2.** Configure the EVPN settings within the VXLAN settings:

```
config system vxlan
    edit <name>
        set interface <string>
        set vni <integer>
        set evpn-id <integer>
        set learn-from-traffic {enable | disable}
    next
end
```

The `learn-from-traffic` setting is used to enable/disable learning of remote VNIs from VXLAN traffic. This setting is disabled by default, and should only be enabled when local and all remote peers are using same VNI value, and some of the peers do not have MP-BGP EVPN capability. **3.** Configure the BGP settings:

```
config router bgp
    set ibgp-multipath {enable | disable}
    set recursive-next-hop {enable | disable}
    set graceful-restart {enable | disable}
    config neighbor
        edit <WAN_IP_of_other_VTEP>
            set ebgp-enforce-multihop {enable | disable}
            set next-hop-self {enable | disable}
            set next-hop-self-vpnv4 {enable | disable}
            set soft-reconfiguration {enable | disable}
            set soft-reconfiguration-evpn {enable | disable}
            set remote-as <AS_number>
        next
    end
end
```

<!-- page 373 -->
**4.** Configure the EVPN setting within the HA settings:

```
config system ha
    set evpn-ttl <integer>
end
```

### Example

In this example, two FortiGates are configured as VXLAN tunnel endpoints (VTEPs). A VXLAN is configured to allow L2 connectivity between the networks behind each FortiGate. The VXLAN interface vxlan1 and port2 are placed on the same L2 network using a software switch (sw1). An L2 network is formed between PC1 and PC2. MP-BGP EVPN is used as the control plane to learn and distribute MAC address information within a single L2 domain identified using a specific VNI.

The VTEPs have the following MAC address tables:

| **Interface/endpoint** | **VTEP1** | **VTEP2** |
|---|---|---|
| vxlan1 | 82:51:d1:44:bf:93 | d2:21:00:c9:e6:98 |
| port2 | 50:00:00:03:00:01 | 50:00:00:04:00:01 |
| sw1 | 50:00:00:03:00:01 | 50:00:00:04:00:01 |

The MAC address of PC1 is 00:50:00:00:06:00. The MAC address of PC2 is 00:50:00:00:07:00.

This example assumes that the WAN interface and default route settings have already been configured on the VTEP 1 and VTEP 2 FortiGates. These configurations are omitted from the example. All peers are configured for MP-BGP EVPN.

**To configure the VTEP1 FortiGate:**

**1.** Configure the loopback interface:

```
config system interface
    edit "loopback1"
        set vdom "root"
        set ip 1.1.1.1 255.255.255.255
        set allowaccess ping https ssh http
        set type loopback
    next
end
```

<!-- page 374 -->
**2.** Configure the EVPN settings:

```
config system evpn
    edit 100
        set rd "100:100"
        set import-rt "1:1"
        set export-rt "1:1"
        set ip-local-learning enable
        set arp-suppression enable
    next
end
```

**3.** Configure the local interface and EVPN settings within the VXLAN settings:

```
config system vxlan
    edit "vxlan1"
        set interface "loopback1"
        set vni 1000
        set evpn-id 100
    next
end
```

**4.** Configure the EVPN settings within the BGP settings:

```
config router bgp
    set as 65001
    set router-id 1.1.1.1
    set ibgp-multipath enable
    set recursive-next-hop enable
    set graceful-restart enable
    config neighbor
        edit "172.25.160.101"
            set ebgp-enforce-multihop enable
            set next-hop-self enable
            set next-hop-self-vpnv4 enable
            set soft-reconfiguration enable
            set soft-reconfiguration-evpn enable
            set remote-as 65001
        next
    end
    config network
        edit 1
            set prefix 1.1.1.1 255.255.255.255
        next
    end
end
```

<!-- page 375 -->
172.27.16.237 is the WAN IP address of the VTEP2 FortiGate. **5.** Configure the software switch:

```
config system switch-interface
    edit "sw1"
        set vdom "root"
        set member "port2" "vxlan1"
        set intra-switch-policy explicit
    next
end
```

**6.** Configure the software switch interface settings:

```
config system interface
    edit "sw1"
        set vdom "root"
        set ip 172.18.1.253 255.255.255.0
        set allowaccess ping
        set type switch
    next
end
```

**7.** Configure the firewall policies between the member interfaces in the software switch:

```
config firewall policy
     edit 1
         set srcintf "port2"
         set dstintf "vxlan1"
         set action accept
         set srcaddr "all"
         set dstaddr "all"
         set schedule "always"
         set service "ALL"
     next
     edit 2
         set srcintf "vxlan1"
         set dstintf "port2"
         set action accept
         set srcaddr "all"
         set dstaddr "all"
         set schedule "always"
         set service "ALL"
     next
end
```

**To configure the VTEP2 FortiGate:**

**1.** Configure the loopback interface:

```
config system interface
    edit "loopback2"
        set vdom "root"
        set ip 2.2.2.2 255.255.255.255
        set allowaccess ping https ssh http
        set type loopback
    next
end
```

<!-- page 376 -->
**2.** Configure the EVPN settings:

```
config system evpn
    edit 100
        set rd "100:100"
        set import-rt "1:1"
        set export-rt "1:1"
        set ip-local-learning enable
        set arp-suppression enable
    next
end
```

**3.** Configure the local interface and EVPN settings within the VXLAN settings:

```
config system vxlan
    edit "vxlan1"
        set interface "loopback2"
        set vni 1000
        set evpn-id 100
    next
end
```

**4.** Configure the EVPN settings within the BGP settings:

```
config router bgp
    set as 65001
    set router-id 2.2.2.2
    set ibgp-multipath enable
    set recursive-next-hop enable
    set graceful-restart enable
    config neighbor
        edit "172.25.160.100"
            set ebgp-enforce-multihop enable
            set next-hop-self enable
            set next-hop-self-vpnv4 enable
            set soft-reconfiguration enable
            set soft-reconfiguration-evpn enable
            set remote-as 65001
        next
    end
    config network
        edit 1
            set prefix 2.2.2.2 255.255.255.255
        next
    end
end
```

<!-- page 377 -->
172.27.16.236 is the WAN IP address of the VTEP1 FortiGate. **5.** Configure the software switch:

```
config system switch-interface
    edit "sw1"
        set vdom "root"
        set member "port2" "vxlan1"
        set intra-switch-policy explicit
    next
end
```

**6.** Configure the software switch interface settings:

```
config system interface
    edit "sw1"
        set vdom "root"
        set ip 172.18.1.254 255.255.255.0
        set allowaccess ping
        set type switch
    next
end
```

**7.** Configure the firewall policies between the member interfaces in the software switch:

```
config firewall policy
     edit 1
         set srcintf "port2"
         set dstintf "vxlan1"
         set action accept
         set srcaddr "all"
         set dstaddr "all"
         set schedule "always"
         set service "ALL"
     next
     edit 2
         set srcintf "vxlan1"
         set dstintf "port2"
         set action accept
         set srcaddr "all"
         set dstaddr "all"
         set schedule "always"
         set service "ALL"
     next
end
```

**To verify the MP-BGP EVPN status on the VTEP1 FortiGate:**

**1.** From a host computer with IP address 172.18.1.11, perform the following. **a.** Check the ARP cache:

<!-- page 378 -->

```
# arp
Address
                         HWtype
                                 HWaddress
                                                    Flags Mask
                                                                          Iface
172.18.1.253
                         ether
                                 50:00:00:03:00:01
                                                    C
                                                                          ens3
```

**b.** Ping the host computer with IP address 172.18.1.33:

```
# ping 172.18.1.33 -c 4
PING 172.18.1.33 (172.18.1.33) 56(84) bytes of data.
64 bytes from 172.18.1.33: icmp_seq=1 ttl=64 time=1325 ms
64 bytes from 172.18.1.33: icmp_seq=2 ttl=64 time=319 ms
64 bytes from 172.18.1.33: icmp_seq=3 ttl=64 time=3.96 ms
64 bytes from 172.18.1.33: icmp_seq=4 ttl=64 time=1.66 ms
--- 172.18.1.33 ping statistics ---
4 packets transmitted, 4 received, 0% packet loss, time 3007ms
rtt min/avg/max/mdev = 1.660/412.614/1325.209/542.530 ms
```

**c.** Check the ARP cache again:

```
# arp
Address
                         HWtype
                                 HWaddress
                                                    Flags Mask
                                                                          Iface
172.18.1.33
                         ether
                                 00:50:00:00:07:00
                                                    C
                                                                          ens3
172.18.1.253
                         ether
                                 50:00:00:03:00:01
                                                    C
                                                                          ens3
```

**2.** On the VTEP1 FortiGate, run the switch and VXLAN debug commands. **a.** Verify the forwarding database for vxlan1:

```
# diagnose sys vxlan fdb list vxlan1
mac=00:00:00:00:00:00 state=0x0082 remote_ip=2.2.2.2 port=4789 vni=1000 ifindex0
mac=00:50:00:00:07:00 state=0x0082 remote_ip=2.2.2.2 port=4789 vni=1000 ifindex0
total fdb num: 2
```

**b.** Verify the forwarding database statistics for vxlan1:

```
# diagnose sys vxlan fdb stat vxlan1
fdb_table_size=256 fdb_table_used=2 fdb_entry=2 fdb_max_depth=1 cleanup_idx=0 c2
```

**c.** Verify the bridging information for sw1:

```
# diagnose netlink brctl name host sw1
show bridge control interface sw1 host.
fdb: hash size=32768, used=5, num=5, depth=1, gc_time=4, ageing_time=3, arp-sups
Bridge sw1 host table
port no device
                devname mac addr
                                                ttl
                                                       attributes
  2
        15
                vxlan1
                        00:00:00:00:00:00
                                                28
                                                        Hit(28)
  2
        15
                vxlan1
                        00:50:00:00:07:00
                                                18
                                                        Hit(18)
  2
        15
                vxlan1
                        82:51:d1:44:bf:93
                                                0
                                                       Local Static
  1
        4
                port2
                        00:50:00:00:06:00
                                                14
                                                        Hit(14)
  1
        4
                port2
                        50:00:00:03:00:01
                                                0
                                                       Local Static
```

**3.** Run the BGP EVPN commands and observe the route type 2 (MAC/IP advertisement route) and route type 3 (inclusive multicast Ethernet tag route).

<!-- page 379 -->

**a.** Verify the BGP L2 VPN EVPN summary information:

```
# get router info bgp evpn summary
VRF 0 BGP router identifier 1.1.1.1, local AS number 65001
BGP table version is 2
1 BGP AS-PATH entries
0 BGP community entries
Neighbor
               V
                         AS MsgRcvd MsgSent
                                              TblVer
                                                     InQ OutQ Up/Down
                                                                       State/Pd
172.25.160.101 4
                      65001
                                  9
                                          9
                                                  1
                                                       0
                                                            0 00:04:02
                                                                              3
Total number of neighbors 1
```

**b.** Verify the BGP L2 VPN EVPN network information:

```
# get router info bgp evpn network
   Network
                    Next Hop
                                        Metric
                                                  LocPrf Weight RouteTag Path
Route Distinguisher: 100:100 (Default for VRF 0)
*> [2][0][48][00:50:00:00:06:00][0]/72
                    1.1.1.1
                                        0
                                                     100
                                                          32768
                                                                       0 i <-/>
*> [2][0][48][00:50:00:00:06:00][32][172.18.1.11]/104
                    1.1.1.1
                                        0
                                                     100
                                                          32768
                                                                       0 i <-/>
*>i[2][0][48][00:50:00:00:07:00][0]/72
                    2.2.2.2
                                        0
                                                     100
                                                              0
                                                                       0 i <-/>
*>i[2][0][48][00:50:00:00:07:00][32][172.18.1.33]/104
                    2.2.2.2
                                        0
                                                     100
                                                              0
                                                                       0 i <-/>
*> [3][0][32][1.1.1.1]/80
                    1.1.1.1
                                        0
                                                     100
                                                          32768
                                                                       0 i <-/>
*>i[3][0][32][2.2.2.2]/80
                    2.2.2.2
                                        0
                                                     100
                                                              0
                                                                       0 i <-/>
   Network
                    Next Hop
                                        Metric
                                                  LocPrf Weight RouteTag Path
Route Distinguisher: 100:100 (received from VRF 0)
*>i[2][0][48][00:50:00:00:07:00][0]/72
                    2.2.2.2
                                        0
                                                     100
                                                              0
                                                                       0 i <-/>
*>i[2][0][48][00:50:00:00:07:00][32][172.18.1.33]/104
                    2.2.2.2
                                        0
                                                     100
                                                              0
                                                                       0 i <-/>
*>i[3][0][32][2.2.2.2]/80
                    2.2.2.2
                                        0
                                                     100
                                                              0
                                                                       0 i <-/>
```

**c.** Verify the BGP L2 VPN EVPN context:

```
# get router info bgp evpn context
L2VPN EVPN context for VRF 0
ID 100 vlan-based, RD is [100:100]
 Import RT: RT:1:1
 Export RT: RT:1:1
  Bridge domain 0 VNI 1000
   Encapsulation 8(VXLAN)
   Source interface loopback1
   Source address 1.1.1.1
```

**d.** Verify the BGP L2 VPN EVPN information for VRF 0:

<!-- page 380 -->

```
# get router info bgp evpn vrf 0
   Network
                    Next Hop
                                        Metric
                                                  LocPrf Weight RouteTag Path
Route Distinguisher: 100:100 (Default for VRF 0)
*> [2][0][48][00:50:00:00:06:00][0]/72
                    1.1.1.1
                                        0
                                                     100
                                                          32768
                                                                       0 i <-/>
*> [2][0][48][00:50:00:00:06:00][32][172.18.1.11]/104
                    1.1.1.1
                                        0
                                                     100
                                                          32768
                                                                       0 i <-/>
*>i[2][0][48][00:50:00:00:07:00][0]/72
                    2.2.2.2
                                        0
                                                     100
                                                              0
                                                                       0 i <-/>
*>i[2][0][48][00:50:00:00:07:00][32][172.18.1.33]/104
                    2.2.2.2
                                        0
                                                     100
                                                              0
                                                                       0 i <-/>
*> [3][0][32][1.1.1.1]/80
                    1.1.1.1
                                        0
                                                     100
                                                          32768
                                                                       0 i <-/>
*>i[3][0][32][2.2.2.2]/80
                    2.2.2.2
                                        0
                                                     100
                                                              0
                                                                       0 i <-/>
   Network
                    Next Hop
                                        Metric
                                                  LocPrf Weight RouteTag Path
Route Distinguisher: 100:100 (received from VRF 0)
*>i[2][0][48][00:50:00:00:07:00][0]/72
                    2.2.2.2
                                        0
                                                     100
                                                              0
                                                                       0 i <-/>
*>i[2][0][48][00:50:00:00:07:00][32][172.18.1.33]/104
                    2.2.2.2
                                        0
                                                     100
                                                              0
                                                                       0 i <-/>
*>i[3][0][32][2.2.2.2]/80
                    2.2.2.2
                                        0
                                                     100
                                                              0
                                                                       0 i <-/>
```

**e.** Verify the BGP L2 VPN EVPN information for RD 100:100:

```
# get router info bgp evpn rd 100:100
   Network
                    Next Hop
                                        Metric
                                                  LocPrf Weight RouteTag Path
Route Distinguisher: 100:100 (Default for VRF 0)
*> [2][0][48][00:50:00:00:06:00][0]/72
                    1.1.1.1
                                        0
                                                     100
                                                          32768
                                                                       0 i <-/>
*> [2][0][48][00:50:00:00:06:00][32][172.18.1.11]/104
                    1.1.1.1
                                        0
                                                     100
                                                          32768
                                                                       0 i <-/>
*>i[2][0][48][00:50:00:00:07:00][0]/72
                    2.2.2.2
                                        0
                                                     100
                                                              0
                                                                       0 i <-/>
*>i[2][0][48][00:50:00:00:07:00][32][172.18.1.33]/104
                    2.2.2.2
                                        0
                                                     100
                                                              0
                                                                       0 i <-/>
*> [3][0][32][1.1.1.1]/80
                    1.1.1.1
                                        0
                                                     100
                                                          32768
                                                                       0 i <-/>
*>i[3][0][32][2.2.2.2]/80
                    2.2.2.2
                                        0
                                                     100
                                                              0
                                                                       0 i <-/>
   Network
                    Next Hop
                                        Metric
                                                  LocPrf Weight RouteTag Path
Route Distinguisher: 100:100 (received from VRF 0)
*>i[2][0][48][00:50:00:00:07:00][0]/72
                    2.2.2.2
                                        0
                                                     100
                                                              0
                                                                       0 i <-/>
*>i[2][0][48][00:50:00:00:07:00][32][172.18.1.33]/104
                    2.2.2.2
                                        0
                                                     100
                                                              0
                                                                       0 i <-/>
*>i[3][0][32][2.2.2.2]/80
                    2.2.2.2
                                        0
                                                     100
                                                              0
                                                                       0 i <-/>
```

**f.** Verify the neighbor EVPN advertised routes for 172.25.160.101:

<!-- page 381 -->

```
# get router info bgp neighbors 172.25.160.101 advertised-routes evpn
Status codes: s suppressed, d damped, h history, * valid, > best, i - internal,
              S Stale
Origin codes: i - IGP, e - EGP, ? - incomplete
   Network
                    Next Hop
                                        Metric LocPrf Weight RouteTag Path
Route Distinguisher: 100:100 (Default for VRF 0) (Default for VRF 0)
*>i[2][0][48][00:50:00:00:06:00][0]/72
                    1.1.1.1
                                                     100
                                                          32768
                                                                       0 i <-/>
*>i[2][0][48][00:50:00:00:06:00][32][172.18.1.11]/104
                    1.1.1.1
                                                     100
                                                          32768
                                                                       0 i <-/>
*>i[3][0][32][1.1.1.1]/80
                    1.1.1.1
                                                     100
                                                          32768
                                                                       0 i <-/>
Total number of prefixes 3
```

**g.** Verify the neighbor EVPN received routes for 172.25.160.101:

```
# get router info bgp neighbors 172.25.160.101 received-routes evpn
Status codes: s suppressed, d damped, h history, * valid, > best, i - internal,
              S Stale
Origin codes: i - IGP, e - EGP, ? - incomplete
   Network
                    Next Hop
                                        Metric LocPrf Weight RouteTag Path
Route Distinguisher: 100:100 (received from VRF 0) (received from VRF 0)
*>i[2][0][48][00:50:00:00:07:00][0]/72
                    2.2.2.2
                                                     100
                                                              0
                                                                       0 i <-/>
*>i[2][0][48][00:50:00:00:07:00][32][172.18.1.33]/104
                    2.2.2.2
                                                     100
                                                              0
                                                                       0 i <-/>
*>i[3][0][32][2.2.2.2]/80
                    2.2.2.2
                                                     100
                                                              0
                                                                       0 i <-/>
Total number of prefixes 3
```

**h.** Verify the neighbor EVPN routes:

```
# get router info bgp neighbors 172.25.160.101 routes evpn
Status codes: s suppressed, d damped, h history, * valid, > best, i - internal,
              S Stale
Origin codes: i - IGP, e - EGP, ? - incomplete
   Network
                    Next Hop
                                        Metric LocPrf Weight RouteTag Path
Route Distinguisher: 100:100 (Default for VRF 0) (Default for VRF 0)
*>i[2][0][48][00:50:00:00:07:00][0]/72
                    2.2.2.2
                                        0
                                                     100
                                                              0
                                                                       0 i <-/>
*>i[2][0][48][00:50:00:00:07:00][32][172.18.1.33]/104
                    2.2.2.2
                                        0
                                                     100
                                                              0
                                                                       0 i <-/>
*>i[3][0][32][2.2.2.2]/80
                    2.2.2.2
                                        0
                                                     100
                                                              0
                                                                       0 i <-/>
Route Distinguisher: 100:100 (received from VRF 0) (received from VRF 0)
*>i[2][0][48][00:50:00:00:07:00][0]/72
                    2.2.2.2
                                        0
                                                     100
                                                              0
                                                                       0 i <-/>
*>i[2][0][48][00:50:00:00:07:00][32][172.18.1.33]/104
                    2.2.2.2
                                        0
                                                     100
                                                              0
                                                                       0 i <-/>
*>i[3][0][32][2.2.2.2]/80
                    2.2.2.2
                                        0
                                                     100
                                                              0
                                                                       0 i <-/>
Total number of prefixes 6
```

<!-- page 382 -->
**4.** Run the following EVPN get commands. **a.** Verify the EVPN instances:

```
# get l2vpn evpn instance
EVPN instance: 100
IP local learning enabled
ARP suppression enabled
HA primary
   Number of bridge domain: 1
   Bridge domain: TAGID 0 VNI 1000 ADDR 1.1.1.1 VXLAN vxlan1 SWITCH sw1
```

**b.** Verify the EVPN table:

```
# get l2vpn evpn table
EVPN instance 100
 Broadcast domain VNI 1000 TAGID 0
  EVPN instance 100
 Broadcast domain VNI 1000 TAGID 0
  EVPN MAC table:
  MAC
                    VNI
                             Remote Addr
                                             Binded Address
  00:50:00:00:07:00 1000
                             2.2.2.2
                                             172.18.1.33
                    1000
                             2.2.2.2
                                             -
  EVPN IP table:
  Address
                  VNI
                           Remote Addr
                                           MAC
  172.18.1.33
                  1000
                           2.2.2.2
                                           00:50:00:00:07:00
  EVPN Local MAC table:
  "Inactive" means this MAC/IP pair will not be sent to peer.
  Flag code: S - Static F - FDB. Trailing * means HA
  MAC
                    Flag Status
                                  Binded Address
  00:50:00:00:06:00
                         Active
                                  172.18.1.11
                    F
                         Active
                                  -
  EVPN Local IP table:
  Address
                  MAC
  172.18.1.11
                  00:50:00:00:06:00
  EVPN PEER table:
  VNI
           Remote Addr
                           Binded Address
  1000
           2.2.2.2
                           2.2.2.2
```

**5.** Run the proxy ARP diagnose command:

<!-- page 383 -->

```
# diagnose ip parp list
Address
                  Hardware Addr
                                    Interface
172.18.1.33
                  00:50:00:00:07:00 sw1
```

### EVPN support for VXLAN Anycast gateway and type-5 routing

This feature adds support for VXLAN Anycast gateway, EVPN IRB (Ethernet VPN Integrated Routing and Bridging), and type-5 EVPN routes, enabling seamless L2/L3 service integration and scalable IP prefix advertisement across the VXLAN fabric. It simplifies mobility and routing in modern data center deployments. For more information about EVPN, see VXLAN with MP-BGP EVPN on page 370.

The `config router bgp` command has the following relevant options:

```
config router bgp
    config redistribute {connected | static | isis | ospf | rip}
        set status-evpn {enable | disable}
        set route-map-evpn <string>
    end
    config {neighbor | neighbor-group}
        edit <string>
            set adv-evpn-route {type2 | type5 | local}
        next
    end
end
```

| **Option** | **Description** |
|---|---|
| `config redistribute` `{connected \| static \| isis` `\| ospf \| rip}` | Types of routes to be redistributed. |
| `status-evpn {enable \|` `disable}` | Enable/disable EVPN redistribution status. |
| `route-map-evpn <string>` | Route map name for EVPN redistribution. |
| `adv-evpn-route {type2 \|` `type5 \| local}` | Types of EVPN routes that can be advertised to this neighbor as IPv4 routes: • `type2`: Type 2 EVPN routes. • `type5`: Type 5 EVPN routes. • `local`: Local EVPN routes. |

The `config system evpn` command has the following relevant options:

```
config system evpn
    edit <id>
        set type {macvrf | ipvrf}
        set adv-default-gw {enable | disable}
        set virtual-mac-vrid <integer>
        set l3-instance <integer>
        set *interface <string>
        set distribute-local-route {enable | disable}
    next
end
```

<!-- page 384 -->
| **Option** | **Description** |
|---|---|
| `type {macvrf \| ipvrf}` | EVPN instance type: • `macvrf`: MAC VRF. • `ipvrf`: L3 VRF. |
| `adv-default-gw {enable \|` `disable}` | Enable/disable advertisement of default gateway. |
| `virtual-mac-vrid <integer>` | VRID used to generate virtual MAC address (1 to 255). |
| `l3-instance <integer>` | L3VRF EVPN instance ID (0 to 4294967295). |
| `*interface <string>` | Outgoing interface for all VxLANs in this L3VRF EVPN instance. Available when `type` is set to `ipvrf`. |
| `distribute-local-route` `{enable \| disable}` | Enable/disable distribution of local EVPN routes as IPv4 routes to BGP. |

A new `get` command is available for `default-gateway`:

```
get l2vpn evpn default-gateway
```

### Example

This section includes the following examples:

- Anycast gateway example on page 384

- IRB example on page 389

- Type-5 route example on page 394

**Anycast gateway example**

<!-- page 385 -->

In a Security Fabric configured with EVPN, VXLAN, and an Anycast gateway (swch1), all leaf switches that connect endpoints in the same VLAN (or subnet) share the same virtual default gateway IP address. The leaf switches also share the same virtual MAC address for that gateway.

Endpoints (such as servers, VMs, containers) always see the same gateway regardless of which leaf they connect to. If a VM or host moves from Leaf1 to Leaf2, its default gateway stays the same and doesn't require any reconfiguration (for example re-ARP or a new IP address), which provides seamless mobility.

This example describes how to configure FortiGate-71F and FortiGate-601F in the topology. It also describes how to verify the configuration.

**To configure FortiGate-71F:**

**1.** Configure EVPN:

```
config system evpn
    edit 100
        set rd "100:100"
        set import-rt "1:1"
        set export-rt "1:1"
        set ip-local-learning enable
        set adv-default-gw enable
        set virtual-mac-vrid 2
    next
end
```

**2.** Configure VXLAN:

```
config system vxlan
    edit "vxlan1"
        set interface "loopback1"
        set vni 1000
        set evpn-id 100
        set learn-from-traffic enable
    next
end
```

**3.** Configure a system switch interface:

```
config system switch-interface
    edit "swch1"
        set vdom "root"
        set member "vxlan1" "vlannpur"
    next
end
```

**4.** Configure a system interface:

```
config system interface
    edit "swch1"
        set vdom "root"
        set ip 172.18.1.254 255.255.255.0
        set allowaccess ping
        set type switch
        set snmp-index 26
    next
end
```

<!-- page 386 -->
**5.** Configure BGP:

```
config router bgp
    set as 65412
    set router-id 1.1.1.1
    set ibgp-multipath enable
    set network-import-check disable
    set recursive-next-hop enable
    set graceful-restart enable
    config neighbor
        edit "172.18.5.123"
            set ebgp-enforce-multihop enable
            set next-hop-self enable
            set next-hop-self-vpnv4 enable
            set soft-reconfiguration enable
            set soft-reconfiguration-evpn enable
            set remote-as 65412
            set graceful-shutdown-community "22:55"
        next
    end
    config network
        edit 1
            set prefix 1.1.1.1 255.255.255.255
        next
        edit 4
            set prefix 172.28.6.0 255.255.255.0
        next
    end
    config redistribute "connected"
    end
    config redistribute "rip"
    end
    config redistribute "ospf"
    end
    config redistribute "static"
    end
    config redistribute "isis"
    end
    config redistribute6 "connected"
    end
    config redistribute6 "rip"
    end
    config redistribute6 "ospf"
    end
    config redistribute6 "static"
    end
    config redistribute6 "isis"
    end
end
```

<!-- page 387 -->
**To configure FortiGate-601F:**

**1.** Configure EVPN:

```
config system evpn
    edit 100
        set rd "100:100"
        set import-rt "1:1"
        set export-rt "1:1"
        set ip-local-learning enable
        set adv-default-gw enable
        set virtual-mac-vrid 2
    next
end
```

**2.** Configure VXLAN:

```
config system vxlan
    edit "vxlan1"
        set interface "loopback1"
        set vni 1000
        set evpn-id 100
        set learn-from-traffic enable
    next
end
```

**3.** Configure a system switch interface:

```
config system switch-interface
    edit "swch1"
        set vdom "root"
        set member "vxlan1" "vlannpur"
    next
end
```

**4.** Configure a system interface:

```
config system interface
    edit "swch1"
        set vdom "root"
        set ip 172.18.1.254 255.255.255.0
        set allowaccess ping
        set type switch
        set snmp-index 50
    next
end
```

**5.** Configure BGP:

<!-- page 388 -->

```
config router bgp
    set as 65412
    set router-id 4.4.4.4
    set ibgp-multipath enable
    set recursive-next-hop enable
    config neighbor
        edit "172.18.5.121"
            set next-hop-self enable
            set next-hop-self-vpnv4 enable
            set soft-reconfiguration enable
            set soft-reconfiguration-evpn enable
            set remote-as 65412
        next
    end
    config network
        edit 1
            set prefix 4.4.4.4 255.255.255.255
        next
    end
    config redistribute "connected"
    end
    config redistribute "rip"
    end
    config redistribute "ospf"
    end
    config redistribute "static"
    end
    config redistribute "isis"
    end
    config redistribute6 "connected"
    end
    config redistribute6 "rip"
    end
    config redistribute6 "ospf"
    end
    config redistribute6 "static"
    end
end
```

To verify:

**1.** From FortiGate-601F, ping 172.18.1.11:

```
# execute ping 172.18.1.11
PING 172.18.1.11 (172.18.1.11): 56 data bytes
64 bytes from 172.18.1.11: icmp_seq=0 ttl=255 time=0.4 ms
64 bytes from 172.18.1.11: icmp_seq=1 ttl=255 time=0.3 ms
^C
--- 172.18.1.11 ping statistics ---
2 packets transmitted, 2 packets received, 0% packet loss
round-trip min/avg/max = 0.3/0.3/0.4 ms
FortiGate-601F (vdom1) (Interim)# diagnose ip arp list | grep 254
index=51 ifname=vlannpu1 172.18.1.254 00:00:5e:00:01:02 state=00000004 use=9094399
confirm=9100246 update=9094246 ref=0
FortiGate-601F (vdom1) (Interim)#
```

<!-- page 389 -->
**2.** From FortiGate-71F, diagnose the IP ARP list:

```
# diagnose ip arp list
index=27 ifname=vlannpu1 172.18.1.33 86:39:8f:13:f7:01 state=00000002 use=2374 confirm=2374
update=1946 ref=3
index=27 ifname=vlannpu1 172.18.1.254 00:00:5e:00:01:02 state=00000002 use=435 confirm=435
update=435 ref=2
version count: 2
```

**IRB example**

IRB (Integrated Routing and Bridging) in EVPN means that FortiGate can both bridge (L2) and route (L3) traffic inside the Security Fabric configured with VXLAN/EVPN. EVPN IRB allows L2 services for intra-subnet communication and L3 services for inter-subnet communications.

This example uses the following VLAN, subnets, and VNI names:

| **PC** | **VLAN** | **Subnet** | **VNI** |
|---|---|---|---|
| PC95 | vlan95 | 192.95.1.0/24 | vni 141 |
| PC94 | vlan84 | 192.84.1.0/24 | vni 84 |

This example describes how to configure FGT116 and FGT117 in the topology to allow inter-subnet routing between vlan95 and vlan84 over the VXLANs between the two FortiGate VTEPs. This allows PC95 to reach PC84 using EVPN over VXLAN.

**To configure FGT116:**

**1.** Configure EVPN:

```
config system evpn
    edit 1
        set import-rt "1:1"
        set export-rt "1:1"
        set ip-local-learning enable
    next
    edit 84
        set import-rt "84:84"
        set export-rt "84:84"
        set ip-local-learning enable
    next
end
```

<!-- page 390 -->
**2.** Configure VXLAN interfaces:

```
config system vxlan
    edit "vx1"
        set interface "loopback1"
        set vni 141
        set evpn-id 1
        set learn-from-traffic enable
    next
     edit "vx84"
        set interface "loopback1"
        set vni 84
        set evpn-id 84
        set learn-from-traffic enable
    next
end
```

**3.** Configure a system interface:

```
config system interface
    edit "int3-v95"
        set vdom "root"
        set interface "internal3"
        set vlanid 95
    next
end
```

**4.** Configure system switch interfaces and select the VXLAN interface:

```
config system switch-interface
    edit "sw1"
        set vdom "root"
        set member "int3-v95" "vx1"
        set intra-switch-policy explicit
    next
    edit "sw84"
        set vdom "root"
        set member "vx84"
        set intra-switch-policy explicit
    next
end
```

<!-- page 391 -->
**5.** Configure system interfaces:

```
config system interface
    edit "sw1"
        set vdom "root"
        set ip 192.95.1.254 255.255.255.0
        set allowaccess ping ssh telnet
    next
    edit "sw84"
        set vdom "root"
        set ip 192.84.1.254 255.255.255.0
        set allowaccess ping ssh telnet
    next
end
```

**6.** Configure BGP:

```
config router bgp
    set as 65010
    set router-id 10.255.255.116
    config neighbor
        edit "10.1.2.117"
            set next-hop-self enable
            set soft-reconfiguration-evpn enable
            set remote-as 65010
            set connect-timer 1
        next
    end
    config network
        edit 1
            set prefix 10.255.255.116 255.255.255.255
        next
    end
end
```

**To configure FGT117:**

**1.** Configure EVPN:

```
config system evpn
    edit 1
        set import-rt "1:1"
        set export-rt "1:1"
        set ip-local-learning enable
    next
    edit 84
        set import-rt "84:84"
        set export-rt "84:84"
        set ip-local-learning enable
    next
end
```

**2.** Configure VXLAN interfaces:

<!-- page 392 -->

```
config system vxlan
    edit "vx1"
        set interface "loopback1"
        set vni 141
        set evpn-id 1
        set learn-from-traffic enable
    next
    edit "vx84"
        set interface "loopback1"
        set vni 84
        set evpn-id 84
        set learn-from-traffic enable
    next
end
```

**3.** Configure a system switch interface and select the VXLAN interfaces:

```
config system switch-interface
    edit "sw1"
        set vdom "root"
        set member "vx1"
        set intra-switch-policy explicit
    next
    edit "sw84"
        set vdom "root"
        set member "int3-v84"
                               "vx84"
        set intra-switch-policy explicit
    next
end
```

**4.** Configure system interfaces:

```
config system interface
    edit "sw1"
        set vdom "root"
        set ip 192.95.1.254 255.255.255.0
        set allowaccess ping ssh telnet
    next
    edit "sw84"
        set vdom "root"
        set ip 192.84.1.254 255.255.255.0
        set allowaccess ping ssh telnet
    next
end
```

**5.** Configure BGP:

```
config router bgp
    set as 65010
    set router-id 10.255.255.117
    config neighbor
        edit "10.1.2.116"
            set next-hop-self enable
            set soft-reconfiguration-evpn enable
            set remote-as 65010
            set connect-timer 1
        next
    end
    config network
        edit 1
            set prefix 10.255.255.117 255.255.255.255
        next
    end
end
```

<!-- page 393 -->
**To verify:**

**1.** On FGT116, view the routing table. The FortiGate learned both the subnet of vlan95 and vlan84:

```
# get router info routing-table
                                 all
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP
       O - OSPF, IA - OSPF inter area
       N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
       E1 - OSPF external type 1, E2 - OSPF external type 2
       i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area
       V - BGP VPNv4, E - BGP EVPN
       * - candidate default
Routing table for VRF=0
S*
        0.0.0.0/0 [10/0] via 172.18.18.1, wan1, [1/0]
C
        10.1.2.0/24 is directly connected, wan2
C
        10.255.255.116/32 is directly connected, loopback1
B
        10.255.255.117/32 [200/0] via 10.1.2.117 (recursive is directly connected, wan2),
20:28:32, [1/0]
C
        172.18.18.0/24 is directly connected, wan1
C
        192.84.1.0/24 is directly connected, sw84
C
        192.95.1.0/24 is directly connected, sw1
C
        192.96.0.0/16 is directly connected, int3-v96
```

**2.** Look at the L2 EVPN table for VNI 84, FGT116 has learned the MAC address for PC84. The MAC address for PC84 is 00:0c:29:da:ca:07 84.

```
# get l2vpn evpn table 84
EVPN instance 84
 Broadcast domain VNI 84 TAGID 0
  EVPN MAC table:
  MAC
                    VNI
                             Remote Addr
                                             Binded Address
  00:0c:29:da:ca:07 84
                             10.255.255.117
                                             -
  00:11:92:d4:5e:8f 84
                             10.255.255.117
                                             -
  04:d5:90:b1:9d:e8 84
                             10.255.255.117
                                             -
  6a:a5:45:75:d5:65 84
                             10.255.255.117
                                             -
  EVPN Local MAC table:
  "Inactive" means this MAC/IP pair will not be sent to peer.
  Flag code: S - Static, F - FDB, L - Switch local MAC, G - Default Gateway.
  Trailing * means HA
  MAC
                    Flag Status
                                  Binded Address
  02:4c:63:08:3d:39 LG
                         Inactive 192.84.1.254
                    L
                         Active
                                  -
  EVPN Local IP table:
  Address
                  MAC
  192.84.1.254
                  02:4c:63:08:3d:39
  EVPN PEER table:
  VNI
           Remote Addr
                           Binded Address
  84
           10.255.255.117
                           10.255.255.117
```

<!-- page 394 -->
**Type-5 route example**

Instead of advertising MAC/IP bindings used in type-2 routes, type-5 EVPN routes advertise IP prefixes (subnets), allowing EVPN to carry L3 VPN routes across the Security Fabric configured with VXLAN to provide more than only L2 reachability.

This example uses the following VLAN and VNI names and IDs:

| **PC and L3 instance** | **VLAN** | **VNI** |
|---|---|---|
| PC95 | vlan95 | vni 95 |
| PC94 | vlan84 | vni 84 |
| L3 instance | - | vni 100 |

This example describes how to configure FGT116 and FGT117 in the topology. It also describes how to verify the configuration.

<!-- page 395 -->

**To configure FGT116:**

**1.** Configure EVPN:

```
config system evpn
    edit 95
        set import-rt "95:95"
        set export-rt "95:95"
        set l3-instance 100
    next
    edit 100
        set type ipvrf
        set rd "100:100"
        set import-rt "100:100"
        set export-rt "100:100"
        set interface "loopback1"
    next
end
```

**2.** Configure VXLAN interfaces:

```
config system vxlan
    edit "vx95"
        set vni 95
        set evpn-id 95
        set learn-from-traffic enable
    next
    edit "vx100"
        set vni 100
        set evpn-id 100
    next
end
```

**3.** Configure the system switch interface:

```
config system switch-interface
    edit "sw2"
        set vdom "root"
        set member "vx95" "internal3"
        set intra-switch-policy explicit
    next
end
```

**4.** Configure the system interface:

```
config system interface
    edit "sw2"
        set vdom "root"
        set ip 192.95.1.254 255.255.0.0
        set allowaccess ping
        set type switch
    next
end
```

<!-- page 396 -->
**5.** Configure BGP:

```
config router bgp
    set as 65010
    set router-id 10.255.255.116
    config neighbor
        edit "10.1.2.117"
            set next-hop-self enable
            set soft-reconfiguration-evpn enable
            set remote-as 65010
            set connect-timer 1
        next
    end
    config network
        edit 1
            set prefix 10.255.255.116 255.255.255.255
        next
    end
    config redistribute "connected"
        set status evpn enable
    end
end
```

**To configure FGT117:**

**1.** Configure EVPN:

```
config system evpn
    edit 100
        set type ipvrf
        set rd "100:100"
        set import-rt "100:100"
        set export-rt "100:100"
        set interface "loopback1"
    next
    edit 84
        set import-rt "84:84"
        set export-rt "84:84"
        set l3-instance 100
    next
end
```

**2.** Configure VXLAN interfaces:

```
config system vxlan
    edit "vx84"
        set vni 84
        set evpn-id 84
        set learn-from-traffic enable
    next
    edit "vx100"
        set vni 100
        set evpn-id 100
        set learn-from-traffic enable
    next
end
```

<!-- page 397 -->
**3.** Configure the system switch interface:

```
config system switch-interface
    edit "sw84"
        set vdom "root"
        set member "vx84" "internal3"
        set intra-switch-policy explicit
    next
end
```

**4.** Configure the system interface:

```
config system interface
    edit "sw84"
        set vdom "root"
        set ip 192.84.1.254 255.255.0.0
        set allowaccess ping
        set type switch
    next
end
```

**To verify:**

**1.** On FGT117, get router info for the BGP EVPN network: Type-5 routes are in bold.

```
FGT117# get router info bgp evpn network
<string>
            L2VPN EVPN prefix
FGT117# get router info bgp evpn network
   Network
                    Next Hop
                                        Metric
                                                  LocPrf Weight RouteTag Path
Route Distinguisher: 100:100 (Default for VRF 0)
*> [5][0][16][192.84.0.0]/72
                    10.255.255.117
                                        0
                                                     100
                                                          32768
                                                                       0 ? <-/1>
*> [5][0][16][192.95.0.0]/72
                    10.255.255.116
                                        0
                                                     100
                                                              0
                                                                       0 ? <-/1>
*> [5][0][16][192.96.0.0]/72
                    10.255.255.116
                                        0
                                                     100
                                                              0
                                                                       0 ? <-/1>
*
   [5][0][16][192.96.0.0]/72
                    10.255.255.117
                                        0
                                                     100
                                                          32768
                                                                       0 ? <-/->
*> [5][0][24][10.1.2.0]/72
                    10.255.255.116
                                        0
                                                     100
                                                              0
                                                                       0 ? <-/1>
*
   [5][0][24][10.1.2.0]/72
                    10.255.255.117
                                        0
                                                     100
                                                          32768
                                                                       0 ? <-/->
*> [5][0][24][172.18.18.0]/72
                    10.255.255.116
                                        0
                                                     100
                                                              0
                                                                       0 ? <-/1>
*
   [5][0][24][172.18.18.0]/72
                    10.255.255.117
                                        0
                                                     100
                                                          32768
                                                                       0 ? <-/->
*> [5][0][32][10.255.255.116]/72
                    10.255.255.116
                                        0
                                                     100
                                                              0
                                                                       0 ? <-/1>
*> [5][0][32][10.255.255.117]/72
                    10.255.255.117
                                        0
                                                     100
                                                          32768
                                                                       0 ? <-/1>
   Network
                    Next Hop
                                        Metric
                                                  LocPrf Weight RouteTag Path
Route Distinguisher: 100:100 (received from VRF 0)
*>i[5][0][16][192.95.0.0]/72
                    10.255.255.116
                                        0
                                                     100
                                                              0
                                                                       0 ? <-/1>
*>i[5][0][16][192.96.0.0]/72
                    10.255.255.116
                                        0
                                                     100
                                                              0
                                                                       0 ? <-/1>
*>i[5][0][24][10.1.2.0]/72
                    10.255.255.116
                                        0
                                                     100
                                                              0
                                                                       0 ? <-/1>
*>i[5][0][24][172.18.18.0]/72
                    10.255.255.116
                                        0
                                                     100
                                                              0
                                                                       0 ? <-/1>
*>i[5][0][32][10.255.255.116]/72
                    10.255.255.116
                                        0
                                                     100
                                                              0
                                                                       0 ? <-/1>
   Network
                    Next Hop
                                        Metric
                                                  LocPrf Weight RouteTag Path
Route Distinguisher: 0.0.0.0:84 (Default for VRF 0)
*> [2][0][48][00:0c:29:da:ca:07][0]/72
                    10.255.255.117
                                        0
                                                     100
                                                          32768
                                                                       0 i <-/1>
*> [2][0][48][00:11:92:d4:5e:8f][0]/72
                    10.255.255.117
                                        0
                                                     100
                                                          32768
                                                                       0 i <-/1>
*> [2][0][48][04:d5:90:b1:9d:e8][0]/72
                    10.255.255.117
                                        0
                                                     100
                                                          32768
                                                                       0 i <-/1>
*> [2][0][48][0e:61:aa:b2:bb:c3][0]/72
                    10.255.255.117
                                        0
                                                     100
                                                          32768
                                                                       0 i <-/1>
*> [3][0][32][10.255.255.117]/80
                    10.255.255.117
                                        0
                                                     100
                                                          32768
                                                                       0 i <-/1>
```

<!-- page 398 -->
**2.** Get router info for the BGP EVPN network:

```
FGT117# get router info bgp evpn network [5][0][16][192.95.0.0]/72
Route Distinguisher: 100:100 (Default for VRF 0)
BGP routing table entry for [5][0][16][192.95.0.0]/72
  Original VRF 0
  Local
    10.255.255.116 from 10.1.2.116 (10.255.255.116)
      Origin incomplete distance 200 metric 0, localpref 100, valid, internal, evpn, best
      Extended Community: RT:100:100
                                      RMAC:d2:22:98:41:e5:ba
      RD [100:100]
      LABEL1 100
      Last update: Fri Apr 11 14:08:56 2025
Route Distinguisher: 100:100 (received from VRF 0)
BGP routing table entry for [5][0][16][192.95.0.0]/72
  Original VRF 0
  Local
    10.255.255.116 from 10.1.2.116 (10.255.255.116)
      Origin incomplete distance 200 metric 0, localpref 100, valid, internal, evpn, best
      Extended Community: RT:100:100
                                      RMAC:d2:22:98:41:e5:ba
      RD [100:100]
      LABEL1 100
      Last update: Fri Apr 11 14:08:56 2025
```

<!-- page 399 -->
### VXLAN troubleshooting

The following commands can be used to troubleshoot VXLAN connectivity:

- 

```
diagnose sys vxlan fdb list <VXLAN_interface>
```

- 

```
diagnose sys vxlan fdb stat <VXLAN_interface>
```

- 

```
diagnose netlink brctl name host <switch_interface>
```

- 

```
diagnose sniffer packet any 'udp and port 4789' 4 0 l
```

- 

```
diagnose debug enable
```

- 

```
diagnose debug flow filter port 4789
```

- 

```
diagnose debug flow trace start <repeat_#>
```

### Topology

The following topology is used as an example configuration to demonstrate VXLAN troubleshooting steps.

In this example, two FortiGates are configured as VXLAN tunnel endpoints (VTEPs). A VXLAN is configured to allow L2 connectivity between the networks behind each FortiGate. The VXLAN interface and port6 are placed on the same L2 network using a software switch (sw100). An L2 network is formed between PC1 and PC2.

The VTEPs have the following MAC address tables:

| **Interface/endpoint** | **VTEP 1** | **VTEP 2** |
|---|---|---|
| vxlan100 | 7e:f2:d1:84:75:0f | ca:fa:31:23:8d:c1 |
| **Interface/endpoint** | **VTEP 1** | **VTEP 2** |
| port6 | 00:0c:29:4e:5c:1c | 00:0c:29:d0:3e:0d |
| sw100 | 00:0c:29:4e:5c:1c | 00:0c:29:d0:3e:0d |

<!-- page 400 -->

The MAC address of PC1 is 00:0c:29:90:4f:bf. The MAC address of PC2 is 00:0c:29:f0:88:2c.

**To configure the VTEP 1 FortiGate:**

**1.** Configure the local interface:

```
config system vxlan
    edit "vxlan100"
        set interface "port2"
        set vni 100
        set remote-ip "192.168.2.87"
    next
end
```

**2.** Configure the interface settings:

```
config system interface
    edit "port2"
        set vdom "root"
        set ip 192.168.2.86 255.255.255.0
        set allowaccess ping https ssh http fabric
    next
    edit "vxlan100"
        set vdom "root"
        set type vxlan
        set interface "port2"
    next
end
```

**3.** Configure the software switch:

```
config system switch-interface
    edit "sw100"
        set vdom "root"
        set member "port6" "vxlan100"
    next
end
```

**4.** Configure the software switch interface settings:

```
config system interface
    edit "sw100"
        set vdom "root"
        set ip 10.10.100.86 255.255.255.0
        set allowaccess ping
        set type switch
        set device-identification enable
        set lldp-transmission enable
        set role lan
    next
end
```

<!-- page 401 -->
**To configure the VTEP 2 FortiGate:**

**1.** Configure the local interface:

```
config system vxlan
    edit "vxlan100"
        set interface "port2"
        set vni 100
        set remote-ip "192.168.2.86"
    next
end
```

**2.** Configure the interface settings:

```
config system interface
    edit "port2"
        set vdom "root"
        set ip 192.168.2.87 255.255.255.0
        set allowaccess ping https ssh snmp http
    next
    edit "vxlan100"
        set vdom "root"
        set type vxlan
        set interface "port2"
    next
end
```

**3.** Configure the software switch:

```
config system switch-interface
    edit "sw100"
        set vdom "root"
        set member "port6" "vxlan100"
    next
end
```

**4.** Configure the software switch interface settings:

```
config system interface
    edit "sw100"
        set vdom "root"
        set ip 10.10.100.87 255.255.255.0
        set allowaccess ping
        set type switch
        set device-identification enable
        set lldp-transmission enable
        set role lan
        set snmp-index 42
    next
end
```

<!-- page 402 -->
**To run diagnostics and debugs:**

**1.** Start a ping from PC1 10.10.100.10 to PC2 10.10.100.20:

```
C:\Users\fortidocs>ping 10.10.100.20
Pinging 10.10.100.20 with 32 bytes of data:
Reply from 10.10.100.20: bytes=32 time=2ms TTL=128
Reply from 10.10.100.20: bytes=32 time=1ms TTL=128
Reply from 10.10.100.20: bytes=32 time=1ms TTL=128
Reply from 10.10.100.20: bytes=32 time<1ms TTL=128
Ping statistics for 10.10.100.20:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 2ms, Average = 1ms
```

**2.** Verify the ARP table:

```
C:\Users\fortidocs>arp /a
Interface: 10.10.100.10 --- 0x21
  Internet Address
                        Physical Address
                                              Type
  10.10.100.20
                        00-0c-29-f0-88-2c
                                              dynamic
  10.10.100.86
                        00-0c-29-4e-5c-1c
                                              dynamic
  10.10.100.255
                        ff-ff-ff-ff-ff-ff
                                              static
  224.0.0.22
                        01-00-5e-00-00-16
                                              static
  224.0.0.252
                        01-00-5e-00-00-fc
                                              static
```

**3.** Run diagnostics on the VTEP 1 FortiGate. **a.** Verify the forwarding database of VXLAN interface vxlan100:

```
# diagnose sys vxlan fdb list vxlan100
mac=00:00:00:00:00:00 state=0x0082 remote_ip=192.168.2.87 port=4789 vni=100 ifindex=6
mac=00:0c:29:f0:88:2c state=0x0002 remote_ip=192.168.2.87 port=4789 vni=100 ifindex=6
total fdb num: 2
```

The MAC address 00:0c:29:f0:88:2c is learned from PC2 10.10.100.20. **b.** Verify the summary of statistics from the VXLAN’s forwarding database:

```
# diagnose sys vxlan fdb stat vxlan100
fdb_table_size=256 fdb_table_used=2 fdb_entry=2 fdb_max_depth=1 cleanup_idx=0 cleanup_
timer=252
```

**c.** Verify the software switch’s forwarding table:

<!-- page 403 -->

```
# diagnose netlink brctl name host sw100
show bridge control interface sw100 host.
fdb: hash size=32768, used=6, num=6, depth=1, gc_time=4, ageing_time=3, simple=switch
Bridge sw100 host table
port no device
                devname mac addr
                                                ttl
                                                       attributes
  1
        7
                port6
                        00:0c:29:4e:5c:1c
                                                0
                                                       Local Static
  2
        33
                vxlan100
                                7e:f2:d1:84:75:0f
                                                       0
                                                               Local Static
  2
        33
                vxlan100
                                00:00:00:00:00:00
                                                       26
                                                                Hit(26)
  1
        7
                port6
                        00:0c:29:90:4f:bf
                                                0
                                                        Hit(0)
  1
        7
                port6
                        00:0c:29:d0:3e:ef
                                                7
                                                        Hit(7)
  2
        33
                vxlan100
                                00:0c:29:f0:88:2c
                                                       0
                                                                Hit(0)
```

The MAC address of port6 is 00:0c:29:4e:5c:1c. The MAC address of vxlan100 is 7e:f2:d1:84:75:0f. The MAC address 00:0c:29:f0:88:2c of PC2 is learned from the remote network. **4.** Run diagnostics on the VTEP 2 FortiGate. **a.** Verify the forwarding database of VXLAN interface vxlan100:

```
# diagnose sys vxlan fdb list vxlan100
mac=00:00:00:00:00:00 state=0x0082 remote_ip=192.168.2.86 port=4789 vni=100 ifindex=6
mac=00:0c:29:90:4f:bf state=0x0002 remote_ip=192.168.2.86 port=4789 vni=100 ifindex=6
total fdb num: 2
```

The MAC address 00:0c:29:90:4f:bf is learned from PC1 10.10.100.10. **b.** Verify the summary of statistics from the VXLAN’s forwarding database:

```
# diagnose sys vxlan fdb stat vxlan100
fdb_table_size=256 fdb_table_used=2 fdb_entry=2 fdb_max_depth=1 cleanup_idx=0 cleanup_
timer=304
```

**c.** Verify the software switch’s forwarding table:

```
# diagnose netlink brctl name host sw100
show bridge control interface sw100 host.
fdb: hash size=32768, used=5, num=5, depth=1, gc_time=4, ageing_time=3, simple=switch
Bridge sw100 host table
port no device
                devname mac addr
                                                ttl
                                                       attributes
  2
        50
                vxlan100
                                00:00:00:00:00:00
                                                       10
                                                                Hit(10)
  2
        50
                vxlan100
                                00:0c:29:90:4f:bf
                                                       2
                                                                Hit(2)
  1
        7
                port6
                        00:0c:29:d0:3e:0d
                                                0
                                                       Local Static
  2
        50
                vxlan100
                                ca:fa:31:23:8d:c1
                                                       0
                                                               Local Static
  1
        7
                port6
                        00:0c:29:f0:88:2c
                                                0
                                                        Hit(0)
```

The MAC address of port6 is 00:0c:29:d0:3e:0d. The MAC address of vxlan100 is ca:fa:31:23:8d:c1. The MAC address 00:0c:29:90:4f:bf of PC1 is learned from the remote network. **5.** Perform a sniffer trace on the VTEP 1 FortiGate to view the life of the packets as they pass through the FortiGate:

```
# diagnose sniffer packet any 'host 10.10.100.20 or (udp and host 192.168.2.87)' 4 0 l
Using Original Sniffing Mode
interfaces=[any]
filters=[host 10.10.100.20 or (udp and host 192.168.2.87)]
2022-11-04 14:35:18.567602 port6 in arp who-has 10.10.100.20 tell 10.10.100.10
2022-11-04 14:35:18.567629 vxlan100 out arp who-has 10.10.100.20 tell 10.10.100.10
2022-11-04 14:35:18.567642 port2 out 192.168.2.86.4804 -> 192.168.2.87.4789: udp 68
2022-11-04 14:35:18.567658 sw100 in arp who-has 10.10.100.20 tell 10.10.100.10
2022-11-04 14:35:18.568239 port2 in 192.168.2.87.4789 -> 192.168.2.86.4789: udp 68
2022-11-04 14:35:18.568263 vxlan100 in arp reply 10.10.100.20 is-at 00:0c:29:f0:88:2c
2022-11-04 14:35:18.568272 port6 out arp reply 10.10.100.20 is-at 00:0c:29:f0:88:2c
2022-11-04 14:35:18.568425 port6 in 10.10.100.10 -> 10.10.100.20: icmp: echo request
2022-11-04 14:35:18.568435 vxlan100 out 10.10.100.10 -> 10.10.100.20: icmp: echo request
2022-11-04 14:35:18.568443 port2 out 192.168.2.86.4805 -> 192.168.2.87.4789: udp 82
2022-11-04 14:35:18.568912 port2 in 192.168.2.87.4789 -> 192.168.2.86.4789: udp 68
2022-11-04 14:35:18.568925 vxlan100 in arp who-has 10.10.100.10 tell 10.10.100.20
2022-11-04 14:35:18.568935 port6 out arp who-has 10.10.100.10 tell 10.10.100.20
2022-11-04 14:35:18.568945 sw100 in arp who-has 10.10.100.10 tell 10.10.100.20
2022-11-04 14:35:18.569070 port6 in arp reply 10.10.100.10 is-at 00:0c:29:90:4f:bf
2022-11-04 14:35:18.569076 vxlan100 out arp reply 10.10.100.10 is-at 00:0c:29:90:4f:bf
2022-11-04 14:35:18.569081 port2 out 192.168.2.86.4806 -> 192.168.2.87.4789: udp 68
2022-11-04 14:35:18.569417 port2 in 192.168.2.87.4789 -> 192.168.2.86.4789: udp 82
2022-11-04 14:35:18.569427 vxlan100 in 10.10.100.20 -> 10.10.100.10: icmp: echo reply
2022-11-04 14:35:18.569431 port6 out 10.10.100.20 -> 10.10.100.10: icmp: echo reply
```

<!-- page 404 -->
In the output, the following packet sequence is seen on the FortiGate: **a.** The FortiGate receives an ARP request from PC1 10.10.100.10 on port6. **b.** The ARP request is forwarded to vxlan100 on the same software switch, where it gets encapsulated and sent out as a UDP port 4789 packet on port2. **c.** A reply is received on port2 from the remote VTEP with the ARP response encapsulated in UDP port 4789 again. **d.** The ARP reply is forwarded back out of port6 to PC1. **e.** PC1 sends the ICMP request using the same steps. **6.** Perform the same sniffer trace filter with a level 6 verbose level. In this example, the packet capture is converted into a Wireshark file.

<!-- page 405 -->

The packet that leaves the physical port2 is encapsulated in UDP and has a VXLAN header with VNI 100 as the identifier. There is an additional 50 B overhead of the UDP encapsulated VXLAN packets as opposed to the unencapsulated packets (for example, packet 4 versus packets 1 and 2).
