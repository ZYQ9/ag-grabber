---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "SD-WAN"
title: "Overlay"
pages: [1459, 1648]
---

# Overlay

<!-- page 1459 -->

The following topics provide instructions on SD-WAN VPN overlays:

- VPN on page 1459

- ADVPN on page 1465

- ADVPN 2.0 on page 1533

- Self-healing and application protection on page 1572

## VPN

This section introduces some options available when creating your overlay VPN tunnels, such as the VPN tunnel wizard, and SD-WAN Overlay-as-a-Service. VPN enhancements, such as Forward Error Correction, are introduced as options to increase resiliency or provide QoS traffic shaping:

- Dual VPN tunnel wizard on page 1459

- SD-WAN Overlay-as-a-Service on page 1460

- Interface based QoS on individual child tunnels based on speed test results on page 1462

### Dual VPN tunnel wizard

This wizard is used to automatically set up multiple VPN tunnels to the same destination over multiple outgoing interfaces. This includes automatically configuring IPsec, routing, and firewall settings, avoiding cumbersome

<!-- page 1460 -->

and error-prone configuration steps.

**To create a new SD-WAN VPN interface using the tunnel wizard:**

**1.** Go to *Network > SD-WAN*, select the *SD-WAN Zones* tab, and click *Create New > SD-WAN Member*. **2.** In the *Interface* drop-down, click *+VPN*. The *Create IPsec VPN for SD-WAN members* pane opens.

**3.** Enter the required information, then click *Next*. **4.** Review the settings then click *Create*. **5.** Click *Close* to return to the SD-WAN page. The newly created VPN interface will be highlighted in the *Interface* drop-down list. **6.** Select the VPN interface to add it as an SD-WAN member, then click *OK*.

### SD-WAN Overlay-as-a-Service

SD-WAN overlay networks are provisioned from SD-WAN Overlay in FortiManagement Cloud (formerly FortiGate Cloud). Each FortiGate used as an SD-WAN Overlay spoke requires the SD-WAN Overlay-as-a-Service (OaaS) entitlement, displayed as *SD-WAN Overlay as a Service* on the *System > FortiGuard* page.

The entitlement is included in the SD-WAN Service Bundle, together with FortiManagement Cloud Standard. FortiGate VMs can use a FortiManagement Cloud Advanced subscription instead. Existing standalone Overlay-as-a-Service and FortiGate Cloud Advanced subscriptions remain valid until they expire.

For configuration information, see SD-WAN Overlay in the FortiManagement Cloud Administration Guide.

<!-- page 1461 -->

**To view the status of the OaaS license in the GUI:**

**1.** Go to *System > FortiGuard*. **2.** Expand *License Information*, then *SD-WAN and SASE Services*. The *SD-WAN Overlay as a Service* license status is listed as:

- *Licensed*: OaaS is currently licensed and will expire on the provided date.

- *Expires Soon*: OaaS is currently licensed but will expire soon on the provided date.

- *Expired*: The OaaS license has already expired on the provided date.

- *Not Licensed*: OaaS has not been licensed.

**To view the status of the OaaS license in the CLI:**

**1.** Verify that the entitlement can be updated:

The SD-WAN Overlay-as-a-Service license is listed as `SWOS` in the CLI.

```
# diagnose test update info
System contracts:
    FMWR,Wed Dec 20 16:00:00 2023
    SPAM,Wed Dec 20 16:00:00 2023
    SBCL,Wed Dec 20 16:00:00 2023
    SWNO,Wed Dec 20 16:00:00 2023
    SWNM,Wed Sep 27 17:00:00 2023
    SWOS,Mon Aug 14 17:00:00 2023
    SPRT,Wed Dec 20 16:00:00 2023
    SDWN,Sun Dec 10 16:00:00 2023
    SBCL,Wed Dec 20 16:00:00 2023
    SBEN,Wed Dec 20 16:00:00 2023
```

**2.** Verify that the expiration date log can be generated:

```
# execute log display
1: date=2023-08-10 time=00:00:01 eventtime=1691650800645347120 tz="-0700" logid="0100020138"
type="event" subtype="system" level="warning" vd="root" logdesc="FortiGuard SD-WAN Overlay as
a Service license expiring" msg="FortiGuard SD-WAN Overlay Service license will expire in 4
day(s)"
```

To ensure FortiGate spoke traffic remains uninterrupted when configuration is orchestrated from FortiManagement Cloud SD-WAN Overlay, FortiOS includes the SD-WAN Overlay agent (also called the OaaS agent). The agent communicates with the SD-WAN Overlay controller in FortiManagement Cloud, validates and compares the FortiOS configuration, and applies the configuration to the FortiGate as a transaction. Secure communication between the agent and the controller uses the FGFM management tunnel.

If any configuration change fails to be applied, then the OaaS agent rolls back all configuration changes that were orchestrated. The OaaS status can be acquired using `get oaas status`.

<!-- page 1462 -->

**To determine the status of OaaS:**

```
# get oaas status
Account ID: 78992
Account: admin@domain.com
Site: site1
Configuration version: 4
Configuration sync status: SUCCESS
    Target version: 4
    Task ID: xxxxxxxxx
    Error:
```

### Interface based QoS on individual child tunnels based on speed test results

In a hub and spoke SD-WAN topology that uses dial-up VPN overlays, QoS can be applied on individual tunnels based on the measured bandwidth between the hub and spokes. The FortiGate can use the built in speed test to dynamically populate the egress bandwidth to individual dial-up tunnels from the hub.

A bandwidth limit, derived from the speed test, and a traffic shaping profile can be applied on the dial-up IPsec tunnel interface on the hub. A class ID and percentage based QoS settings can be applied to individual child tunnels using a traffic shaping policy and profile.

### CLI commands

If the interface is an IPsec dial-up server, then egress shaping profile type can only be set to `policing`; it cannot be set to `queuing`:

```
config firewall shaping-profile
    edit <profile-name>
        set type policing
    next
end
```

The outbandwidth value is dynamically obtained from the speed test results for each individual child tunnel, and should not be set manually:

```
config system interface
    edit <dialup-server-phase1-name>
        set egress-shaping-profile <profile-name>
        set outbandwidth <bandwidth>
    next
end
```

<!-- page 1463 -->
### Example

In this example, the hub is configured as a VPN dial-up server and both of the spokes are connected to the hub. It is assumed that the VPN configuration is already done, with a dynamic gateway type and kernel device creation (`net-device`) disabled. Only one SD-WAN interface is used, so there is only one VPN overlay member in the SD-WAN zone. Multiple WAN interfaces and VPN overlays could be used.

The VPN interfaces and IP addresses are:

| **FortiGate** | **Interface** | **IP Address** |
|---|---|---|
| FGT_A (Hub) | hub-phase1 | 10.10.100.254 |
| FGT_B (Spoke) | spoke11-p1 | 10.10.100.2 |
| FGT_D (Spoke) | spoke21-p1 | 10.10.100.3 |

The hub VPN has two child tunnels, one to each spoke.

The speed test configuration is shown in Running speed tests from the hub to the spokes in dial-up IPsec tunnels on page 1424. This example shows applying a shaping profile to the hub's tunnel interface in order to apply interface based traffic shaping to the child tunnels.

A traffic shaping policy is used to match and assign traffic to the classes in the shaping profile.

**To configure the hub FortiGate (FGT_A) and check the results:**

**1.** Configure the hub FortiGate (FGT_A) as in Running speed tests from the hub to the spokes in dial-up IPsec tunnels on page 1424. **2.** Configure the shaping profile:

```
config firewall shaping-profile
    edit "profile_1"
        config shaping-entries
            edit 1
                set class-id 2
                set priority low
                set guaranteed-bandwidth-percentage 10
                set maximum-bandwidth-percentage 10
            next
            edit 2
                set class-id 3
                set priority medium
                set guaranteed-bandwidth-percentage 30
                set maximum-bandwidth-percentage 40
            next
            edit 3
                set class-id 4
                set priority high
                set guaranteed-bandwidth-percentage 20
                set maximum-bandwidth-percentage 60
            next
        end
        set default-class-id 2
    next
end
```

<!-- page 1464 -->
**3.** Configure a traffic shaping policy:

```
config firewall shaping-policy
    edit 2
        set service "ALL"
        set schedule "always"
        set dstintf "hub-phase1"
        set class-id 3
        set srcaddr "all"
        set dstaddr "all"
    next
end
```

In this example, all traffic through the hub-phase1 interface is put into class ID 3. Class IDs an be assigned based on your traffic requirements. **4.** At the schedules time, the speed test will start for the hub-phase1 interface from the hub to the spokes. The speed test results can then be dynamically applied on individual child tunnels as egress traffic shaping, and the class ID percentage based QoS settings is applicable on them as templates.

```
# diagnose vpn tunnel list
------------------------------------------------------
name=hub-phase1_0 ver=2 serial=c 172.16.200.1:0->172.16.200.4:0 tun_id=172.16.200.4 dst_
mtu=1500 dpd-link=on remote_location=0.0.0.0 weight=1
...
egress traffic control:
        bandwidth=737210(kbps) lock_hit=0 default_class=2 n_active_class=3
        class-id=2
                        allocated-bandwidth=73720(kbps)
                                                               guaranteed-bandwidth=73720
(kbps)
                        max-bandwidth=73720(kbps)
                                                       current-bandwidth=0(kbps)
                        priority=low
                                        forwarded_bytes=52
                        dropped_packets=0
                                                dropped_bytes=0
        class-id=3
                        allocated-bandwidth=221163(kbps)
                                                               guaranteed-bandwidth=221162
(kbps)
                        max-bandwidth=294883(kbps)
                                                       current-bandwidth=0(kbps)
                        priority=medium
                                                forwarded_bytes=0
                        dropped_packets=0
                                                dropped_bytes=0
        class-id=4
                        allocated-bandwidth=442325(kbps)
                                                               guaranteed-bandwidth=147441
(kbps)
                        max-bandwidth=442325(kbps)
                                                       current-bandwidth=0(kbps)
                        priority=high
                                        forwarded_bytes=0
                        dropped_packets=0
                                                dropped_bytes=0
------------------------------------------------------
name=hub-phase1_1 ver=2 serial=d 172.16.200.1:0->172.16.200.2:0 tun_id=172.16.200.2 dst_
mtu=1500 dpd-link=on remote_location=0.0.0.0 weight=1
...
egress traffic control:
        bandwidth=726813(kbps) lock_hit=0 default_class=2 n_active_class=3
        class-id=2
                        allocated-bandwidth=72681(kbps)
                                                               guaranteed-bandwidth=72681
(kbps)
                        max-bandwidth=72681(kbps)
                                                       current-bandwidth=0(kbps)
                        priority=low
                                        forwarded_bytes=123
                        dropped_packets=0
                                                dropped_bytes=0
        class-id=3
                        allocated-bandwidth=218044(kbps)
                                                               guaranteed-bandwidth=218043
(kbps)
                        max-bandwidth=290725(kbps)
                                                       current-bandwidth=0(kbps)
                        priority=medium
                                                forwarded_bytes=0
                        dropped_packets=0
                                                dropped_bytes=0
        class-id=4
                        allocated-bandwidth=436087(kbps)
                                                               guaranteed-bandwidth=145362
(kbps)
                        max-bandwidth=436087(kbps)
                                                       current-bandwidth=0(kbps)
                        priority=high
                                        forwarded_bytes=0
                        dropped_packets=0
                                                dropped_bytes=0
```

<!-- page 1465 -->
The guaranteed and maximum bandwidths equal 10% of the speed test result, as expected.

## ADVPN

ADVPN (Auto Discovery VPN) is an IPsec technology that allows a traditional hub-and-spoke VPN’s spokes to establish dynamic, on-demand, direct tunnels between each other to avoid routing through the topology's hub device. The primary advantage is that it provides full meshing capabilities to a standard hub-and-spoke topology. This greatly reduces the provisioning effort for full spoke-to-spoke low delay reachability and addresses the scalability issues associated with very large fully meshed VPN networks.

The following topics provide information on ADVPN for SD-WAN:

- ADVPN and shortcut paths on page 1466

- Active dynamic BGP neighbor triggered by ADVPN shortcut on page 1479

- SD-WAN monitor on ADVPN shortcuts on page 1490

- Hold down time to support SD-WAN service strategies on page 1491

- Keeping sessions in established ADVPN shortcuts while they remain in SLA on page 1493

<!-- page 1466 -->

- Using a single IKE selector in ADVPN to match all SD-WAN control plane traffic on page 1504

- ADVPN in large scale deployments on page 1512

- Deprioritizing the hub-to-hub backbone using IKE phase 1 priority on page 1524

### ADVPN and shortcut paths

This topic provides an example of how to use SD-WAN and ADVPN together.

ADVPN (Auto Discovery VPN) is an IPsec technology that allows a traditional hub-and-spoke VPN’s spokes to establish dynamic, on-demand, direct tunnels between each other to avoid routing through the topology's hub device. The primary advantage is that it provides full meshing capabilities to a standard hub-and-spoke topology. This greatly reduces the provisioning effort for full spoke-to-spoke low delay reachability, and addresses the scalability issues associated with very large fully meshed VPN networks.

If a customer's head office and branch offices all have two or more internet connections, they can build a dual-hub ADVPN network. Combined with SD-WAN technology, the customer can load-balance traffic to other offices on multiple dynamic tunnels, control specific traffic using specific connections, or choose better performance connections dynamically.

SD-WAN load-balance mode rules (or services) do not support ADVPN members. Other modes' rules, such as SLA and priority, support ADVPN members.

This topic covers three parts:

**1.** Configure dual-hub ADVPN with multiple branches. **2.** Configure BGP to exchange routing information among hubs and spokes. **3.** Configure SD-WAN on spoke to do load-balancing and control traffic.

**Configuration example**

A typical ADVPN configuration with SD-WAN usually has two hubs, and each spoke connects to two ISPs and establishes VPN tunnels with both hubs.

<!-- page 1467 -->

This example shows a hub-and-spoke configuration using two hubs and one spoke:

- Hub1 and Hub2 both use wan1 to connect to the ISPs and port10 to connect to internal network.

- Spoke1 uses wan1 to connect to ISP1 and wan2 to connect to ISP2.

- wan1 sets up VPN to hub1.

- wan2 sets up VPN to hub2.

The SD-WAN is configured on the spoke. It uses the two VPN interfaces as members and two rules to control traffic to headquarters or other spokes using ADVPN VPN interfaces. You can create more rules if required.

For this example:

- Use SD-WAN member 1 (via ISP1) and its dynamic shortcuts for financial department traffic if member 1 meets SLA requirements. If it doesn't meet SLA requirements, it will use SD-WAN member 2 (via ISP2).

- Use SD-WAN member 2 (via ISP2) and its dynamic shortcuts for engineering department traffic.

- Load balance other traffic going to hubs and other spokes between these two members.

- Set up all other traffic to go with their original ISP connection. All other traffic does not go through SD-WAN.

- Set up basic network configuration to let all hubs and spokes connect to their ISPs and the Internet.

| Hub internal network | 172.16.101.0/24 |
|---|---|
| Spoke1 internal network | 10.1.100.0/24 |
| ADVPN 1 network | 10.10.100.0/24 |
| ADVPN 2 network | 10.10.200.0/24 |
| Hub1 wan1 IP | 11.1.1.11 |
| Hub2 wan1 IP | 11.1.2.11 |
| Hub1 VPN IP | 10.10.100.254 |
| Hub2 VPN IP | 10.10.200.254 |
| Spoke1 to hub1 VPN IP | 10.10.100.2 |
| Spoke1 to hub2 VPN IP | 10.10.200.2 |
| Ping server in Headquarters | 11.11.11.11 |
| Internal subnet of spoke1 | 22.1.1.0/24 |
| Internal subnet of spoke2 | 33.1.1.0/24 |
| Firewall addresses | Configure hub_subnets and spoke_subnets before using in policies. These can be customized. |

The GUI does not support some ADVPN related options, such as auto-discovery-sender, auto-discovery-receiver, auto-discovery-forwarder, and IBGP neighbor-group setting, so this example only provides CLI configuration commands.

<!-- page 1468 -->

### Hub1 sample configuration

**To configure the IPsec phase1 and phase2 interface:**

```
config vpn ipsec phase1-interface
    edit "hub-phase1"
        set type dynamic
        set interface "wan1"
        set peertype any
        set net-device disable
        set proposal aes128-sha256 aes256-sha256 3des-sha256 aes128-sha1 aes256-sha1 3des-sha1
        set add-route disable
        set dpd on-idle
        set auto-discovery-sender enable
        set psksecret sample
        set dpd-retryinterval 5
    next
end
config vpn ipsec phase2-interface
    edit "hub-phase2"
        set phase1name "hub-phase1"
        set proposal aes128-sha1 aes256-sha1 3des-sha1 aes128-sha256 aes256-sha256 3des-sha256
    next
end
```

When `net-device` is disabled, a tunnel ID is generated for each dynamic tunnel. This ID, in the form of an IP address, is used as the gateway in the route entry to that tunnel. The `tunnel-search` option is removed in FortiOS 7.0.0 and later.

**To configure the VPN interface and BGP:**

```
config system interface
    edit "hub-phase1"
        set ip 10.10.100.254 255.255.255.255
        set remote-ip 10.10.100.253 255.255.255.0
    next
end
config router bgp
    set as 65505
    config neighbor-group
        edit "advpn"
            set link-down-failover enable
            set remote-as 65505
            set route-reflector-client enable
        next
    end
    config neighbor-range
        edit 1
            set prefix 10.10.100.0 255.255.255.0
            set neighbor-group "advpn"
        next
    end
    config network
        edit 1
            set prefix 172.16.101.0 255.255.255.0
        next
        edit 2
            set prefix 11.11.11.0 255.255.255.0
         next
    end
end
```

<!-- page 1469 -->
**To configure the firewall policy:**

```
config firewall policy
    edit 1
        set name "spoke2hub"
        set srcintf "hub-phase1"
        set dstintf "port10"
        set srcaddr "spoke_subnets"
        set dstaddr "hub_subnets"
        set action accept
        set schedule "always"
        set service "ALL"
        set comments "allow traffic from spokes to headquarter"
    next
    edit 2
        set name "spoke2spoke"
        set srcintf "hub-phase1"
        set dstintf "hub-phase1"
        set srcaddr "spoke_subnets"
        set dstaddr "spoke_subnets"
        set action accept
        set schedule "always"
        set service "ALL"
        set comments "allow traffic from spokes to spokes"
    next
    edit 3
        set name "internal2spoke"
        set srcintf "port10"
        set dstintf "hub-phase1"
        set srcaddr "hub_subnets"
        set dstaddr "spoke_subnets"
        set action accept
        set schedule "always"
        set service "ALL"
        set comments "allow traffic from headquarter to spokes"
    next
end
```

<!-- page 1470 -->
### Hub2 sample configuration

Hub2 configuration is the same as hub1 except the wan1 IP address, VPN interface IP address, and BGP neighbor-range prefix.

**To configure the IPsec phase1 and phase2 interface:**

```
config vpn ipsec phase1-interface
    edit "hub-phase1"
        set type dynamic
        set interface "wan1"
        set peertype any
        set net-device disable
        set proposal aes128-sha256 aes256-sha256 3des-sha256 aes128-sha1 aes256-sha1 3des-sha1
        set add-route disable
        set dpd on-idle
        set auto-discovery-sender enable
        set psksecret sample
        set dpd-retryinterval 5
    next
end
config vpn ipsec phase2-interface
    edit "hub-phase2"
        set phase1name "hub-phase1"
        set proposal aes128-sha1 aes256-sha1 3des-sha1 aes128-sha256 aes256-sha256 3des-sha256
    next
end
```

**To configure the VPN interface and BGP:**

```
config system interface
    edit "hub-phase1"
        set ip 10.10.200.254 255.255.255.255
        set remote-ip 10.10.200.253 255.255.255.0
    next
end
config router bgp
    set as 65505
    config neighbor-group
        edit "advpn"
            set link-down-failover enable
            set remote-as 65505
            set route-reflector-client enable
        next
    end
    config neighbor-range
        edit 1
            set prefix 10.10.200.0 255.255.255.0
            set neighbor-group "advpn"
        next
    end
    config network
        edit 1
            set prefix 172.16.101.0 255.255.255.0
        next
        edit 2
            set prefix 11.11.11.0 255.255.255.0
         next
    end
end
```

<!-- page 1471 -->
**To configure the firewall policy:**

```
config firewall policy
    edit 1
        set name "spoke2hub"
        set srcintf "hub-phase1"
        set dstintf "port10"
        set srcaddr "spoke_subnets"
        set dstaddr "hub_subnets"
        set action accept
        set schedule "always"
        set service "ALL"
        set comments "allow traffic from spokes to headquarter"
    next
    edit 2
        set name "spoke2spoke"
        set srcintf "hub-phase1"
        set dstintf "hub-phase1"
        set srcaddr "spoke_subnets"
        set dstaddr "spoke_subnets"
        set action accept
        set schedule "always"
        set service "ALL"
        set comments "allow traffic from spokes to spokes"
    next
    edit 3
        set name "internal2spoke"
        set srcintf "port10"
        set dstintf "hub-phase1"
        set srcaddr "hub_subnets"
        set dstaddr "spoke_subnets"
        set action accept
        set schedule "always"
        set service "ALL"
        set comments "allow traffic from headquarter to spokes"
    next
end
```

<!-- page 1472 -->
### Spoke1 sample configuration

**To configure the IPsec phase1 and phase2 interface:**

```
config vpn ipsec phase1-interface
    edit "spoke1-phase1"
        set interface "wan1"
        set peertype any
        set net-device enable
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set add-route disable
        set dpd on-idle
        set auto-discovery-receiver enable
        set remote-gw 11.1.1.11
        set psksecret sample
        set dpd-retryinterval 5
    next
    edit "spoke1-2-phase1"
        set interface "wan2"
        set peertype any
        set net-device enable
        set proposal aes128-sha256 aes256-sha256 aes128-sha1 aes256-sha1
        set add-route disable
        set dpd on-idle
        set auto-discovery-receiver enable
        set remote-gw 11.1.2.11
        set psksecret sample
        set dpd-retryinterval 5
    next
end
config vpn ipsec phase2-interface
    edit "spoke1-phase2"
        set phase1name "spoke1-phase1"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm
chacha20poly1305
        set auto-negotiate enable
    next
    edit "spoke1-2-phase2"
        set phase1name "spoke1-2-phase1"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm
chacha20poly1305
        set auto-negotiate enable
    next
end
```

**To configure the VPN interface and BGP:**

```
config system interface
    edit "spoke1-phase1"
        set ip 10.10.100.2 255.255.255.255
        set remote-ip 10.10.100.254 255.255.255.0
    next
    edit "spoke1-2-phase1"
        set ip 10.10.200.2 255.255.255.255
        set remote-ip 10.10.200.254 255.255.255.0
    next
end
config router bgp
    set as 65505
    config neighbor
        edit "10.10.100.254"
            set advertisement-interval 1
            set link-down-failover enable
            set remote-as 65505
        next
        edit "10.10.200.254"
            set advertisement-interval 1
            set link-down-failover enable
            set remote-as 65505
        next
    end
    config network
        edit 1
            set prefix 10.1.100.0 255.255.255.0
        next
    end
end
```

<!-- page 1473 -->
**To configure SD-WAN:**

```
config system sdwan
    set status enable
    config members
        edit 1
            set interface "spoke1-phase1"
        next
        edit 2
            set interface "spoke1-2-phase1"
        next
    end
    config health-check
        edit "ping"
            set server "11.11.11.11"
            set members 1 2
            config sla
                edit 1
                    set latency-threshold 200
                    set jitter-threshold 50
                    set packetloss-threshold 5
                next
            end
        next
    end
    config service
        edit 1
            set mode sla
            set dst "financial-department"
            config sla
                edit "ping"
                    set id 1
                next
            end
            set priority-members 1 2
        next
        edit 2
            set priority-members 2
            set dst "engineering-department"
        next
    end
end
```

<!-- page 1474 -->
If no SD-WAN zone is specified, members are added to the default *virtual-wan-link* zone.

**To configure the firewall policy:**

```
config firewall policy
    edit 1
        set name "outbound_advpn"
        set srcintf "internal"
        set dstintf "virtual-wan-link"
        set srcaddr "spoke_subnets"
        set dstaddr "spoke_subnets" "hub_subnets"
        set action accept
        set schedule "always"
        set service "ALL"
        set comments "allow internal traffic going out to headquarter and other spokes"
    next
    edit 2
        set name "inbound_advpn"
        set srcintf "virtual-wan-link"
        set dstintf "internal"
        set srcaddr "spoke_subnets" "hub_subnets"
        set dstaddr "spoke_subnets"
        set action accept
        set schedule "always"
        set service "ALL"
        set comments "allow headquarter and other spokes traffic coming in"
    next
end
```

<!-- page 1475 -->
**Troubleshooting ADVPN and shortcut paths**

### Before spoke vs spoke shortcut VPN is established

Use the following CLI commands to check status before spoke vs spoke shortcut VPN is established.

```
# get router info bgp summary
BGP router identifier 2.2.2.2, local AS number 65505
BGP table version is 13
3 BGP AS-PATH entries
0 BGP community entries
Neighbor
                V
                          AS MsgRcvd MsgSent
                                               TblVer
                                                      InQ OutQ Up/Down
                                                                        State/PfxRcd
10.10.100.254
                4
                       65505
                                3286
                                        3270
                                                  11
                                                        0
                                                             0 00:02:15
                                                                               5
10.10.200.254
                4
                       65505
                                3365
                                        3319
                                                  12
                                                        0
                                                             0 00:02:14
                                                                               5
Total number of neighbors 2
# get router info routing-table bgp
Routing table for VRF=0
B*
        0.0.0.0/0 [200/0] via 10.10.200.254, spoke1-2-phase1, 00:00:58
                  [200/0] via 10.10.100.254, spoke1-phase1, 00:00:58
B
        1.1.1.1/32 [200/0] via 11.1.1.1 (recursive via 12.1.1.1), 00:01:29
                   [200/0] via 11.1.1.1 (recursive via 12.1.1.1), 00:01:29
B
        11.11.11.0/24 [200/0] via 10.10.200.254, spoke1-2-phase1, 00:01:29
                      [200/0] via 10.10.100.254, spoke1-phase1, 00:01:29
B
        33.1.1.0/24 [200/0] via 10.10.200.3, spoke1-2-phase1, 00:00:58
                    [200/0] via 10.10.100.3, spoke1-phase1, 00:00:58
                    [200/0] via 10.10.200.3, spoke1-2-phase1, 00:00:58
                    [200/0] via 10.10.100.3, spoke1-phase1, 00:00:58
# diagnose vpn tunnel list
list all ipsec tunnel in vd 3
------------------------------------------------------
name=spoke1-phase1 ver=1 serial=5 12.1.1.2:0->11.1.1.11:0 tun_id=11.1.1.11 dst_mtu=15324
bound_if=48 lgwy=static/1 tun=intf/0 mode=auto/1 encap=none/536 options[0218]=npu create_dev frag-
rfc
     accept_traffic=1
proxyid_num=1 child_num=0 refcnt=22 ilast=0 olast=0 ad=r/2
stat: rxp=1 txp=185 rxb=16428 txb=11111
dpd: mode=on-demand on=1 idle=20000ms retry=3 count=0 seqno=4
natt: mode=none draft=0 interval=0 remote_port=0
proxyid=spoke1 proto=0 sa=1 ref=4 serial=1 auto-negotiate adr
  src: 0:0.0.0.0/0.0.0.0:0
  dst: 0:0.0.0.0/0.0.0.0:0
  SA:
       ref=6 options=1a227 type=00 soft=0 mtu=15262 expire=42820/0B replaywin=2048
       seqno=ba esn=0 replaywin_lastseq=00000002 itn=0 qat=0
  life: type=01 bytes=0/0 timeout=42903/43200
  dec: spi=03e01a2a esp=aes key=16 56e673f0df05186aa657f55cbb631c13
       ah=sha1 key=20 b0d50597d9bed763c42469461b03da8041f87e88
  enc: spi=2ead61bc esp=aes key=16 fe0ccd4a3ec19fe6d520c437eb6b8897
       ah=sha1 key=20 e3e669bd6df41b88eadaacba66463706f26fb53a
  dec:pkts/bytes=1/16368, enc:pkts/bytes=185/22360
  npu_flag=03 npu_rgwy=11.1.1.11 npu_lgwy=12.1.1.2 npu_selid=0 dec_npuid=1 enc_npuid=1
------------------------------------------------------
name=spoke1-2-phase1 ver=1 serial=6 112.1.1.2:0->11.1.2.11:0 tun_id=11.1.2.11 dst_mtu=15324
bound_if=90 lgwy=static/1 tun=intf/0 mode=auto/1 encap=none/536 options[0218]=npu create_dev frag-
rfc
     accept_traffic=1
proxyid_num=1 child_num=0 refcnt=21 ilast=0 olast=0 ad=r/2
stat: rxp=1 txp=186 rxb=16498 txb=11163
dpd: mode=on-demand on=1 idle=20000ms retry=3 count=0 seqno=74
natt: mode=none draft=0 interval=0 remote_port=0
proxyid=spoke1-2 proto=0 sa=1 ref=4 serial=1 auto-negotiate adr
  src: 0:0.0.0.0/0.0.0.0:0
  dst: 0:0.0.0.0/0.0.0.0:0
  SA:
       ref=6 options=1a227 type=00 soft=0 mtu=15262 expire=42818/0B replaywin=2048
       seqno=bb esn=0 replaywin_lastseq=00000002 itn=0 qat=0
  life: type=01 bytes=0/0 timeout=42901/43200
  dec: spi=03e01a2b esp=aes key=16 fe49f5042a5ad236250bf53312db1346
       ah=sha1 key=20 5dbb15c8cbc046c284bb1c6425dac2b3e15bec85
  enc: spi=2ead61bd esp=aes key=16 d6d97be52c3cccb9e88f28a9db64ac46
       ah=sha1 key=20 e20916ae6ea2295c2fbd5cbc8b8f5dd8b17f52f1
  dec:pkts/bytes=1/16438, enc:pkts/bytes=186/22480
  npu_flag=03 npu_rgwy=11.1.2.11 npu_lgwy=112.1.1.2 npu_selid=1 dec_npuid=1 enc_npuid=1
# diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x0
  TOS(0x0/0x0), Protocol(0: 1->65535), Mode(sla)
  Member sub interface:
  Members:
    1: Seq_num(1), alive, sla(0x1), cfg_order(0), cost(0), selected
    2: Seq_num(2), alive, sla(0x1), cfg_order(1), cost(0), selected
  Dst address: 33.1.1.1-33.1.1.100
Service(2): Address Mode(IPV4) flags=0x0
  TOS(0x0/0x0), Protocol(0: 1->65535), Mode(manual)
  Member sub interface:
  Members:
    1: Seq_num(2), alive, selected
  Dst address: 33.1.1.101-33.1.1.200
# diagnose firewall proute list
list route policy info(vf=vd2):
id=2132869121 vwl_service=1 vwl_mbr_seq=1 dscp_tag=0xff 0xff flags=0x0 tos=0x00 tos_mask=0x00
protocol=0 sport=0:65535 iif=0 dport=1-65535 oif=70 oif=71
destination(1): 33.1.1.1-33.1.1.100
source wildcard(1): 0.0.0.0/0.0.0.0
id=2132869122 vwl_service=2 vwl_mbr_seq=2 dscp_tag=0xff 0xff flags=0x0 tos=0x00 tos_mask=0x00
protocol=0 sport=0:65535 iif=0 dport=1-65535 oif=71
destination(1): 33.1.1.101-33.1.1.200
source wildcard(1): 0.0.0.0/0.0.0.0
```

<!-- page 1477 -->
### After spoke vs spoke shortcut VPN is established

Use the following CLI commands to check status after spoke vs spoke shortcut VPN is established.

```
# get router info routing-table bgp
Routing table for VRF=0
B*
        0.0.0.0/0 [200/0] via 10.10.200.254, spoke1-2-phase1, 00:01:33
                  [200/0] via 10.10.100.254, spoke1-phase1, 00:01:33
B
        1.1.1.1/32 [200/0] via 11.1.1.1 (recursive via 12.1.1.1), 00:02:04
                   [200/0] via 11.1.1.1 (recursive via 12.1.1.1), 00:02:04
B
        11.11.11.0/24 [200/0] via 10.10.200.254, spoke1-2-phase1, 00:02:04
                      [200/0] via 10.10.100.254, spoke1-phase1, 00:02:04
B
        33.1.1.0/24 [200/0] via 10.10.200.3, spoke1-2-phase1_0, 00:01:33
                    [200/0] via 10.10.100.3, spoke1-phase1_0, 00:01:33
                    [200/0] via 10.10.200.3, spoke1-2-phase1_0, 00:01:33
                    [200/0] via 10.10.100.3, spoke1-phase1_0, 00:01:33
# diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x0
  TOS(0x0/0x0), Protocol(0: 1->65535), Mode(sla)
  Member sub interface:
    1: seq_num(1), interface(spoke1-phase1):
       1: spoke1-phase1_0(111)
    2: seq_num(2), interface(spoke1-2-phase1):
       1: spoke1-2-phase1_0(113)
  Members:
    1: Seq_num(1), alive, sla(0x1), cfg_order(0), cost(0), selected
    2: Seq_num(2), alive, sla(0x1), cfg_order(1), cost(0), selected
  Dst address: 33.1.1.1-33.1.1.100
Service(2): Address Mode(IPV4) flags=0x0
  TOS(0x0/0x0), Protocol(0: 1->65535), Mode(manual)
  Member sub interface:
    1: seq_num(2), interface(spoke1-2-phase1):
       1: spoke1-2-phase1_0(113)
  Members:
    1: Seq_num(2), alive, selected
  Dst address: 33.1.1.101-33.1.1.200
# diagnose vpn tunnel list
list all ipsec tunnel in vd 3
------------------------------------------------------
name=spoke1-phase1 ver=1 serial=5 12.1.1.2:0->11.1.1.11:0 tun_id=11.1.1.11 dst_mtu=15324
bound_if=48 lgwy=static/1 tun=intf/0 mode=auto/1 encap=none/536 options[0218]=npu create_dev frag-
rfc
     accept_traffic=1
proxyid_num=1 child_num=1 refcnt=20 ilast=0 olast=0 ad=r/2
stat: rxp=1 txp=759 rxb=16428 txb=48627
dpd: mode=on-demand on=1 idle=20000ms retry=3 count=0 seqno=4
natt: mode=none draft=0 interval=0 remote_port=0
proxyid=vd2-1 proto=0 sa=1 ref=5 serial=1 auto-negotiate adr
  src: 0:0.0.0.0/0.0.0.0:0
  dst: 0:0.0.0.0/0.0.0.0:0
  SA:
       ref=6 options=1a227 type=00 soft=0 mtu=15262 expire=42536/0B replaywin=2048
       seqno=2f8 esn=0 replaywin_lastseq=00000002 itn=0 qat=0
  life: type=01 bytes=0/0 timeout=42898/43200
  dec: spi=03e01a42 esp=aes key=16 1f131bda108d33909d49fc2778bd08bb
       ah=sha1 key=20 14131d3f0da9b741a2fd13d530b0553aa1f58983
  enc: spi=2ead61d8 esp=aes key=16 81ed24d5cd7bb59f4a80dceb5a560e1f
       ah=sha1 key=20 d2ccc2f3223ce16514e75f672cd88c4b4f48b681
  dec:pkts/bytes=1/16360, enc:pkts/bytes=759/94434
  npu_flag=03 npu_rgwy=11.1.1.11 npu_lgwy=12.1.1.2 npu_selid=0 dec_npuid=1 enc_npuid=1
------------------------------------------------------
name=spoke1-2-phase1 ver=1 serial=6 112.1.1.2:0->11.1.2.11:0 tun_id=11.1.2.11 dst_mtu=15324
bound_if=90 lgwy=static/1 tun=intf/0 mode=auto/1 encap=none/536 options[0218]=npu create_dev frag-
rfc
     accept_traffic=1
proxyid_num=1 child_num=1 refcnt=19 ilast=0 olast=0 ad=r/2
stat: rxp=1 txp=756 rxb=16450 txb=48460
dpd: mode=on-demand on=1 idle=20000ms retry=3 count=0 seqno=74
natt: mode=none draft=0 interval=0 remote_port=0
proxyid=vd2-2 proto=0 sa=1 ref=5 serial=1 auto-negotiate adr
  src: 0:0.0.0.0/0.0.0.0:0
  dst: 0:0.0.0.0/0.0.0.0:0
  SA:
       ref=6 options=1a227 type=00 soft=0 mtu=15262 expire=42538/0B replaywin=2048
       seqno=2f5 esn=0 replaywin_lastseq=00000002 itn=0 qat=0
  life: type=01 bytes=0/0 timeout=42900/43200
  dec: spi=03e01a43 esp=aes key=16 7fc87561369f88b56d08bfda769eb45b
       ah=sha1 key=20 0ed554ef231c5ac16dc2e71d1907d7347dda33d6
  enc: spi=2ead61d9 esp=aes key=16 00286687aa1762e7d8216881d6720ef3
       ah=sha1 key=20 59d5eec6299ebcf038c190860774e2833074d7c3
  dec:pkts/bytes=1/16382, enc:pkts/bytes=756/94058
  npu_flag=03 npu_rgwy=11.1.2.11 npu_lgwy=112.1.1.2 npu_selid=1 dec_npuid=1 enc_npuid=1
------------------------------------------------------
name=spoke1-phase1_0 ver=1 serial=55 12.1.1.2:0->13.1.1.3:0 tun_id=13.1.1.3 dst_mtu=15324
bound_if=48 lgwy=static/1 tun=intf/0 mode=dial_inst/3 encap=none/728 options[02d8]=npu create_dev
no-sysctl rgwy-chg frag-rfc
                             accept_traffic=1
 parent=vd2-1 index=0
proxyid_num=1 child_num=0 refcnt=18 ilast=8 olast=8 ad=r/2
stat: rxp=0 txp=0 rxb=0 txb=0
dpd: mode=on-demand on=1 idle=20000ms retry=3 count=0 seqno=0
natt: mode=none draft=0 interval=0 remote_port=0
proxyid=vd2-1 proto=0 sa=1 ref=2 serial=1 auto-negotiate adr
  src: 0:0.0.0.0/0.0.0.0:0
  dst: 0:0.0.0.0/0.0.0.0:0
  SA:
       ref=3 options=1a227 type=00 soft=0 mtu=15262 expire=42893/0B replaywin=2048
       seqno=1 esn=0 replaywin_lastseq=00000000 itn=0 qat=0
  life: type=01 bytes=0/0 timeout=42901/43200
  dec: spi=03e01a44 esp=aes key=16 c3b77a98e3002220e2373b73af14df6e
       ah=sha1 key=20 d18d107c248564933874f60999d6082fd7a78948
  enc: spi=864f6dba esp=aes key=16 eb6181806ccb9bac37931f9eadd4d5eb
       ah=sha1 key=20 ab788f7a372877a5603c4ede1be89a592fc21873
  dec:pkts/bytes=0/0, enc:pkts/bytes=0/0
  npu_flag=00 npu_rgwy=13.1.1.3 npu_lgwy=12.1.1.2 npu_selid=51 dec_npuid=0 enc_npuid=0
------------------------------------------------------
name=spoke1-2-phase1_0 ver=1 serial=57 112.1.1.2:0->113.1.1.3:0 tun_id=113.1.1.3 dst_mtu=15324
bound_if=90 lgwy=static/1 tun=intf/0 mode=dial_inst/3 encap=none/728 options[02d8]=npu create_dev
no-sysctl rgwy-chg frag-rfc
                             accept_traffic=1
 parent=vd2-2 index=0
proxyid_num=1 child_num=0 refcnt=17 ilast=5 olast=5 ad=r/2
stat: rxp=0 txp=0 rxb=0 txb=0
dpd: mode=on-demand on=1 idle=20000ms retry=3 count=0 seqno=0
natt: mode=none draft=0 interval=0 remote_port=0
proxyid=vd2-2 proto=0 sa=1 ref=3 serial=1 auto-negotiate adr
  src: 0:0.0.0.0/0.0.0.0:0
  dst: 0:0.0.0.0/0.0.0.0:0
  SA:
       ref=3 options=1a227 type=00 soft=0 mtu=15262 expire=42900/0B replaywin=2048
       seqno=1 esn=0 replaywin_lastseq=00000000 itn=0 qat=0
  life: type=01 bytes=0/0 timeout=42901/43200
  dec: spi=03e01a45 esp=aes key=16 0beb519ed9f800e8b4c0aa4e1df7da35
       ah=sha1 key=20 bc9f38db5296cce4208a69f1cc8a9f7ef4803c37
  enc: spi=864f6dbb esp=aes key=16 1d26e3556afcdb9f8e3e33b563b44228
       ah=sha1 key=20 564d05ef6f7437e1fd0a88d5fee7b6567f9d387e
  dec:pkts/bytes=0/0, enc:pkts/bytes=0/0
  npu_flag=00 npu_rgwy=113.1.1.3 npu_lgwy=112.1.1.2 npu_selid=53 dec_npuid=0 enc_npuid=0
# diagnose firewall proute list
list route policy info(vf=vd2):
id=2132869121 vwl_service=1 vwl_mbr_seq=1 dscp_tag=0xff 0xff flags=0x0 tos=0x00 tos_mask=0x00
protocol=0 sport=0:65535 iif=0 dport=1-65535 oif=111 oif=70 oif=113 oif=71
destination(1): 33.1.1.1-33.1.1.100
source wildcard(1): 0.0.0.0/0.0.0.0
id=2132869122 vwl_service=2 vwl_mbr_seq=2 dscp_tag=0xff 0xff flags=0x0 tos=0x00 tos_mask=0x00
protocol=0 sport=0:65535 iif=0 dport=1-65535 oif=113 oif=71
destination(1): 33.1.1.101-33.1.1.200
source wildcard(1): 0.0.0.0/0.0.0.0
```

<!-- page 1479 -->
### Active dynamic BGP neighbor triggered by ADVPN shortcut

When a customer using SD-WAN with ADVPN has numerous IPv4 and IPv6 routes per spoke and there are many spokes in the topology, using ADVPN with a route reflector-based design poses the following challenges:

- The hub FortiGate will experience high CPU usage due to the amount of processing required to reflect the routes to the spoke FortiGates.

<!-- page 1480 -->

- Spoke FortiGates will learn many unnecessary routes.

For such cases, it is more suitable to deploy an IPv4- and IPv6-supported solution without a route-reflector that involves an active dynamic BGP neighbor triggered by an ADVPN shortcut. This solution allows a spoke FortiGate to form a BGP neighbor with another spoke FortiGate only after the shortcut tunnel between them has been established. As a result, the spoke only learns routes from its BGP neighbors.

### How this solution differs from typical SD-WAN with ADVPN

In a topology where the Spoke 1 and Spoke 2 FortiGates are connected directly to the Hub FortiGate, route reflection will not be enabled. The Hub FortiGate is only configured with each spoke's summary route. An ADVPN shortcut tunnel is established between the Spoke 1 and Spoke 2 FortiGates. The valid routing between the Spoke 1 and Spoke 2 FortiGate is still through the Hub FortiGate at this point.

When a host behind Spoke 1 tries to connect to a host behind Spoke 2, Spoke 1 first reaches the Hub based on the valid routing table. The Hub determines that the destination is reachable, and the ADVPN shortcut tunnel between the spokes is established. Then, Spoke 1 and Spoke 2 will actively initiate a BGP connection to each other over the shortcut. Once established, they will exchange their routing information using BGP. On both spokes, BGP will resolve those routes on the shortcut and update the routing table accordingly.

For this solution, the following IPv4/IPv6 BGP configuration settings are required:

- The hub FortiGate should be configured with `neighbor-group` and `neighbor-range`/`neighbor-range6`.

- Each spoke FortiGate should be configured with `neighbor-group` and `neighbor-range`/`neighbor-range6` like the hub. More importantly, each spoke should be configured with `set passive disable` to ensure spokes are able to initiate dynamic BGP connections between each other.

- The hub FortiGate should have route reflection disabled (by default) where each `neighbor-group` setting should have `set route-reflector-client disable`.

In the configuration, each of the spokes will form a BGP neighbor relationship with the hub. This is unchanged from the typical SD-WAN with ADVPN configuration.

### Example

This example configuration contains the following structure:

- Use SD-WAN member 1 (via ISP1) and its dynamic shortcuts for Financial Department traffic.

- Use SD-WAN member 2 (via ISP2) and its dynamic shortcuts for Engineering Department traffic.

- Internal subnets of Spoke 1:

- IPv4: 22.1.1.0/24

- IPv6: 2001:22::/64

- Internal subnets of Spoke 2:

- IPv4: 33.1.1.0/24

- Financial Department: 33.1.1.1 to 33.1.1.100

- Engineering Department: 33.1.1.101 to 33.1.1.200

- IPv6: 2001:33::/64

- Financial Department: 2001:33::1 to 2001:33::100

- Engineering Department: 2001:33::101 to 2001:33::200

<!-- page 1481 -->

**To configure the Hub FortiGate:**

**1.** Configure the BGP settings (neighbor group and ranges):

```
config router bgp
    set as 65100
    set router-id 10.200.1.1
    set ibgp-multipath enable
    config neighbor-group
        edit "EDGE"
            set activate6 disable
            set remote-as 65100
            set update-source "lo1"
            set route-reflector-client disable
        next
        edit "EDGEv6"
            set activate disable
            set remote-as 65100
            set update-source "lo1"
            set route-reflector-client disable
        next
    end
    config neighbor-range
        edit 2
            set prefix 10.200.1.0 255.255.255.0
            set neighbor-group "EDGE"
        next
    end
    config neighbor-range6
        edit 2
            set prefix6 2001::10:200:1:0/112
            set neighbor-group "EDGEv6"
        next
    end
    config network
        edit 2
            set prefix 10.200.1.0 255.255.255.0
        next
        edit 4
            set prefix 33.0.0.0 255.0.0.0
        next
        edit 5
            set prefix 22.0.0.0 255.0.0.0
        next
    end
    config network6
        edit 4
            set prefix6 2001:33::/32
        next
        edit 2
            set prefix6 2001:22::/32
        next
    end
end
```

<!-- page 1482 -->
**2.** Configure the static routes. **a.** For IPv4:

```
config router static
    edit 33
        set dst 33.0.0.0 255.0.0.0
        set blackhole enable
        set vrf 0
    next
    edit 22
        set dst 22.0.0.0 255.0.0.0
        set blackhole enable
        set vrf 0
    next
end
```

**b.** For IPv6:

```
config router static6
    edit 33
        set dst 2001:33::/32
        set blackhole enable
        set vrf 0
    next
    edit 22
        set dst 2001:22::/32
        set blackhole enable
        set vrf 0
    next
end
```

<!-- page 1483 -->
The following IPv4 summary routes are advertised:

- 33.0.0.0/8

- 22.0.0.0/8

The following IPv6 summary routes are advertised:

- 2001:33::/32

- 2001:22::/32

Because route reflection has been disabled in this example, initially, Spoke 1 will not know the local subnet of Spoke 2, and Spoke 2 will not know the local subnet of Spoke 1. Therefore, for traffic routing, summary routes are configured on the hub as blackhole routes and then advertised to the spokes using BGP.

For example, for traffic from the local subnet of Spoke 2 destined for the local subnet of Spoke 1:

- For the IPv4 case, the summary route 22.0.0.0/8, which includes the local subnet of Spoke 1 (22.1.1.0/24), is advertised to Spoke 2. When Spoke 2 sends traffic destined for 22.1.1.0/24 to the Hub, the Hub forwards this traffic to Spoke 1 since they are BGP neighbors.

- For the IPv6 case, the summary route 2001:22::/32, which includes the local subnet of Spoke 1 (2001:22::/64), is advertised to Spoke 2. When Spoke 2 sends traffic destined for 2001:22::/64 to the Hub, the Hub forwards this traffic to Spoke 1 since they are BGP neighbors.

Although traffic from spoke-to-spoke goes through the hub first, it is expected that the spoke will eventually go through the shortcut tunnel.

**To configure the Spoke 1 FortiGate:**

**1.** Configure the SD-WAN settings:

```
config system sdwan
    set status enable
    config zone
        edit "virtual-wan-link"
        next
    end
    config members
        edit 1
            set interface "spoke1-1"
            set cost 10
        next
        edit 2
            set interface "spoke-2"
            set cost 20
        next
    end
    config health-check
        edit "ping"
            set server "11.11.11.11"
            set source 10.200.1.100
            set members 1 2
            config sla
                edit 1
                    set latency-threshold 200
                    set jitter-threshold 50
                next
            end
        next
    end
    config service
        edit 1
            set dst "financial-department"
            set priority-members 1
        next
        edit 2
            set dst "engineering-department"
            set priority-members 2
        next
        edit 61
            set addr-mode ipv6
            set priority-members 1
            set dst6 "financial-department-IPv6"
        next
        edit 62
            set addr-mode ipv6
            set priority-members 2
            set dst6 "engineering-department-IPv6"
        next
    end
end
```

<!-- page 1484 -->
**2.** Configure the BGP settings (neighbor group and ranges):

```
config router bgp
    set as 65100
    set router-id 10.200.1.100
    set ibgp-multipath enable
    config neighbor
        edit "10.200.1.1"
            set activate6 disable
            set remote-as 65100
            set connect-timer 10
            set update-source "lo1"
        next
        edit "2001::10:200:1:1"
            set advertisement-interval 1
            set activate disable
            set remote-as 65100
            set update-source "lo1"
        next
    end
    config neighbor-group
        edit "spokes"
            set activate6 disable
            set passive disable
            set remote-as 65100
            set update-source "lo1"
        next
        edit "spokesv6"
            set activate disable
            set passive disable
            set remote-as 65100
            set update-source "lo1"
        next
    end
    config neighbor-range
        edit 1
            set prefix 10.200.1.0 255.255.255.0
            set neighbor-group "spokes"
        next
    end
    config neighbor-range6
        edit 1
            set prefix6 2001::10:200:1:0/112
            set neighbor-group "spokesv6"
        next
    end
    config network
        edit 3
            set prefix 22.1.1.0 255.255.255.0
        next
    end
    config network6
        edit 1
            set prefix6 2001:22::/64
        next
    end
end
```

<!-- page 1485 -->
**Verifying the configuration before a spoke-to-spoke shortcut VPN is established**

### IPv4 use case

**To verify the status on Spoke 1:**

**1.** Verify the BGP status:

```
# get router info bgp summary
VRF 0 BGP router identifier 10.200.1.100, local AS number 65100
BGP table version is 5
1 BGP AS-PATH entries
0 BGP community entries
Neighbor
           V
                     AS MsgRcvd MsgSent
                                          TblVer
                                                 InQ OutQ Up/Down
                                                                   State/PfxRcd
10.200.1.1 4
                  65100
                            222
                                    225
                                               3
                                                   0
                                                        0 00:15:14
                                                                          3
Total number of neighbors 1
```

<!-- page 1486 -->
**2.** Verify the BGP routing table:

```
# get router info routing-table bgp
Routing table for VRF=0
B
        11.11.11.11/32 [200/0] via 10.200.1.1 (recursive via spoke1-1 tunnel 11.1.1.11),
00:15:19
                                              (recursive via spoke1-2 tunnel 111.1.1.11),
00:15:19, [1/0]
B
        22.0.0.0/8 [200/0] via 10.200.1.1 (recursive via spoke1-1 tunnel 11.1.1.11), 00:15:19
                                          (recursive via spoke1-2 tunnel 111.1.1.11),
00:15:19, [1/0]
B
        33.0.0.0/8 [200/0] via 10.200.1.1 (recursive via spoke1-1 tunnel 11.1.1.11), 00:15:19
                                          (recursive via spoke1-2 tunnel 111.1.1.11),
00:15:19, [1/0]
```

### IPv6 use case

**To verify the status on Spoke 1:**

**1.** Verify the BGP status:

```
# get router info6 bgp summary
VRF 0 BGP router identifier 10.200.1.100, local AS number 65100
BGP table version is 6
1 BGP AS-PATH entries
0 BGP community entries
Neighbor
                 V
                           AS MsgRcvd MsgSent
                                                TblVer
                                                       InQ OutQ Up/Down
                                                                         State/PfxRcd
2001::10:200:1:1 4
                        65100
                                  223
                                          224
                                                    4
                                                         0
                                                              0 00:15:21
                                                                                3
Total number of neighbors 1
```

**2.** Verify the BGP routing table:

```
# get router info6 routing-table bgp
Routing table for VRF=0
B
        2001::11:11:11:11/128 [200/0] via 2001::10:200:1:1 (recursive via spoke1-1 tunnel
::11.1.1.11), 00:15:29
                                                          (recursive via spoke1-2 tunnel
::111.1.1.11), 00:15:29, [1024/0]
B
        2001:22::/32 [200/0] via 2001::10:200:1:1 (recursive via spoke1-1 tunnel ::11.1.1.11),
00:15:29
                                                 (recursive via spoke1-2 tunnel
::111.1.1.11), 00:15:29, [1024/0]
B
        2001:33::/32 [200/0] via 2001::10:200:1:1 (recursive via spoke1-1 tunnel ::11.1.1.11),
00:15:29
                                                 (recursive via spoke1-2 tunnel
::111.1.1.11), 00:15:29, [1024/0]
```

<!-- page 1487 -->
**Verifying the configuration after a single spoke-to-spoke shortcut VPN is established**

### IPv4 use case

To trigger a single spoke-to-spoke shortcut VPN, on host 22.1.1.22, ping the host 33.1.1.33 in the Financial Department. Because of the SD-WAN rule, use SD-WAN member 1 (via ISP1) and its dynamic shortcuts to reach hosts in the Financial Department.

**To verify the status on Spoke 1:**

**1.** Verify the BGP status:

```
# get router info bgp summary
VRF 0 BGP router identifier 10.200.1.100, local AS number 65100
BGP table version is 6
1 BGP AS-PATH entries
0 BGP community entries
Neighbor
             V
                       AS MsgRcvd MsgSent
                                            TblVer
                                                   InQ OutQ Up/Down
                                                                     State/PfxRcd
10.200.1.1
             4
                    65100
                              252
                                      254
                                                3
                                                     0
                                                          0 00:17:22
                                                                            3
10.200.1.101 4
                    65100
                                6
                                        6
                                                5
                                                     0
                                                          0 00:00:14
                                                                            1
Total number of neighbors 2
```

Spoke 1 has as its BGP neighbors:

- Hub FortiGate at 10.200.1.1

- Spoke 2 FortiGate at 10.200.1.101 **2.** Verify the BGP routing table:

```
# get router info routing-table bgp
Routing table for VRF=0
B
        11.11.11.11/32 [200/0] via 10.200.1.1 (recursive via spoke1-1 tunnel 11.1.1.11),
00:17:26
                                              (recursive via spoke1-2 tunnel 111.1.1.11),
00:17:26, [1/0]
B
        22.0.0.0/8 [200/0] via 10.200.1.1 (recursive via spoke1-1 tunnel 11.1.1.11), 00:17:26
                                          (recursive via spoke1-2 tunnel 111.1.1.11),
00:17:26, [1/0]
B
        33.0.0.0/8 [200/0] via 10.200.1.1 (recursive via spoke1-1 tunnel 11.1.1.11), 00:17:26
                                          (recursive via spoke1-2 tunnel 111.1.1.11),
00:17:26, [1/0]
B
        33.1.1.0/24 [200/0] via 10.200.1.101 (recursive via spoke1-1_0 tunnel 13.1.1.3),
00:00:18, [1/0]
```

The remote route learned from Spoke 2 through the spoke1_1_0 tunnel and using BGP is 33.1.1.0/24.

### IPv6 use case

To trigger a single spoke-to-spoke shortcut VPN over IPv6, on host 2001:22::22/64, ping the host 2001:33::33/64 in the Financial Department. Because of the SD-WAN rule, use SD-WAN member 1 (via ISP1) and its dynamic shortcuts to reach hosts in the Financial Department.

<!-- page 1488 -->

**To verify the status on Spoke 1:**

**1.** Verify the BGP status:

```
# get router info6 bgp summary
VRF 0 BGP router identifier 10.200.1.100, local AS number 65100
BGP table version is 7
1 BGP AS-PATH entries
0 BGP community entries
Neighbor
                   V
                             AS MsgRcvd MsgSent
                                                 TblVer
                                                         InQ OutQ Up/Down
                                                                           State/PfxRcd
2001::10:200:1:1
                   4
                          65100
                                    253
                                            254
                                                      4
                                                           0
                                                                0 00:17:28
                                                                                  3
2001::10:200:1:101 4
                          65100
                                      7
                                              7
                                                      6
                                                           0
                                                                0 00:00:21
                                                                                  1
Total number of neighbors 2
```

Spoke 1 has as its BGP neighbors:

- Hub FortiGate at 2001::10:200:1:1

- Spoke 2 FortiGate at 2001::10:200:1:101 **2.** Verify the BGP routing table:

```
# get router info6 routing-table bgp
Routing table for VRF=0
B
        2001::11:11:11:11/128 [200/0] via 2001::10:200:1:1 (recursive via spoke1-1 tunnel
::11.1.1.11), 00:17:30
                                                          (recursive via spoke1-2 tunnel
::111.1.1.11), 00:17:30, [1024/0]
B
        2001:22::/32 [200/0] via 2001::10:200:1:1 (recursive via spoke1-1 tunnel ::11.1.1.11),
00:17:30
                                                 (recursive via spoke1-2 tunnel
::111.1.1.11), 00:17:30, [1024/0]
B
        2001:33::/32 [200/0] via 2001::10:200:1:1 (recursive via spoke1-1 tunnel ::11.1.1.11),
00:17:30
                                                 (recursive via spoke1-2 tunnel
::111.1.1.11), 00:17:30, [1024/0]
B
        2001:33::/64 [200/0] via 2001::10:200:1:101 (recursive via spoke1-1_0 tunnel
::13.1.1.3), 00:00:24, [1024/0]
```

The remote route learned from Spoke 2 through the spoke1-1_0 tunnel and using BGP is 2001:33::/64.

**Verifying the configuration after a second spoke-to-spoke shortcut VPN is established**

### IPv4 use case

To trigger a second spoke-to-spoke shortcut VPN, on host 22.1.1.22, ping the host 33.1.1.133 in the Engineering Department. Because of the SD-WAN rule, use SD-WAN member 2 (via ISP2) and its dynamic shortcuts to reach hosts in the Engineering Department.

<!-- page 1489 -->

**To verify the status on Spoke 1:**

**1.** Verify the BGP status:

```
# get router info bgp summary
VRF 0 BGP router identifier 10.200.1.100, local AS number 65100
BGP table version is 6
1 BGP AS-PATH entries
0 BGP community entries
Neighbor
             V
                       AS MsgRcvd MsgSent
                                            TblVer
                                                   InQ OutQ Up/Down
                                                                     State/PfxRcd
10.200.1.1
             4
                    65100
                              263
                                      265
                                                3
                                                     0
                                                          0 00:18:12
                                                                            3
10.200.1.101 4
                    65100
                               17
                                       17
                                                5
                                                     0
                                                          0 00:01:04
                                                                            1
Total number of neighbors
```

Spoke 1 continues to have its BGP neighbors:

- Hub FortiGate at 10.200.1.1

- Spoke 2 FortiGate at 10.200.1.101 **2.** Verify the BGP routing table:

```
# get router info routing-table bgp
Routing table for VRF=0
B
        11.11.11.11/32 [200/0] via 10.200.1.1 (recursive via spoke1-1 tunnel 11.1.1.11),
00:18:17
                                              (recursive via spoke1-2 tunnel 111.1.1.11),
00:18:17, [1/0]
B
        22.0.0.0/8 [200/0] via 10.200.1.1 (recursive via spoke1-1 tunnel 11.1.1.11), 00:18:17
                                          (recursive via spoke1-2 tunnel 111.1.1.11),
00:18:17, [1/0]
B
        33.0.0.0/8 [200/0] via 10.200.1.1 (recursive via spoke1-1 tunnel 11.1.1.11), 00:18:17
                                          (recursive via spoke1-2 tunnel 111.1.1.11),
00:18:17, [1/0]
B
        33.1.1.0/24 [200/0] via 10.200.1.101 (recursive via spoke1-1_0 tunnel 13.1.1.3),
00:01:09
                                             (recursive via spoke1-2_0 tunnel 113.1.1.3),
00:01:09, [1/0]
```

The remote route learned from Spoke 2 through the spoke1-2_0 tunnel and using BGP is 33.1.1.0/24.

### IPv6 use case

To trigger a second spoke-to-spoke shortcut VPN over IPv6, on host 2001:22::22/64, ping the host 2001:33::133/64 in the Engineering Department. Because of the SD-WAN rule, use SD-WAN member 2 (via ISP2) and its dynamic shortcuts to reach hosts in the Engineering Department.

**To verify the status on Spoke 1:**

**1.** Verify the BGP status:

```
# get router info6 bgp summary
VRF 0 BGP router identifier 10.200.1.100, local AS number 65100
BGP table version is 7
1 BGP AS-PATH entries
0 BGP community entries
Neighbor
                   V
                             AS MsgRcvd MsgSent
                                                 TblVer
                                                         InQ OutQ Up/Down
                                                                           State/PfxRcd
2001::10:200:1:1
                   4
                          65100
                                    264
                                            265
                                                      4
                                                           0
                                                                0 00:18:18
                                                                                  3
2001::10:200:1:101 4
                          65100
                                     19
                                             19
                                                      6
                                                           0
                                                                0 00:01:11
                                                                                  1
Total number of neighbors 2
```

<!-- page 1490 -->
Spoke 1 continues to have its BGP neighbors:

- Hub FortiGate at 2001::10:200:1:1

- Spoke 2 FortiGate at 2001::10:200:1:101 **2.** Verify the BGP routing table:

```
# get router info6 routing-table bgp
Routing table for VRF=0
B
        2001::11:11:11:11/128 [200/0] via 2001::10:200:1:1 (recursive via spoke1-1 tunnel
::11.1.1.11), 00:18:20
                                                          (recursive via spoke1-2 tunnel
::111.1.1.11), 00:18:20, [1024/0]
B
        2001:22::/32 [200/0] via 2001::10:200:1:1 (recursive via spoke1-1 tunnel ::11.1.1.11),
00:18:20
                                                 (recursive via spoke1-2 tunnel
::111.1.1.11), 00:18:20, [1024/0]
B
        2001:33::/32 [200/0] via 2001::10:200:1:1 (recursive via spoke1-1 tunnel ::11.1.1.11),
00:18:20
                                                 (recursive via spoke1-2 tunnel
::111.1.1.11), 00:18:20, [1024/0]
B
        2001:33::/64 [200/0] via 2001::10:200:1:101 (recursive via spoke1-1_0 tunnel
::13.1.1.3), 00:01:14
                                                   (recursive via spoke1-2_0 tunnel
::113.1.1.3), 00:01:14, [1024/0]
```

The remote route learned from Spoke 2 through the spoke1-2_0 tunnel and using BGP is 2001:33::/64.

### SD-WAN monitor on ADVPN shortcuts

SD-WAN monitors ADVPN shortcut link quality by dynamically creating link monitors for each ADVPN link. The dynamic link monitor on the spoke will use ICMP probes and the IP address of the gateway as the monitored server. These ICMP probes will not be counted as actual user traffic that keeps the spoke-to-spoke tunnel alive.

<!-- page 1491 -->

- When no shortcut is established:

```
# diagnose sys sdwan health-check
Health Check(ping):
Seq(1 tunnel-1): state(alive), packet-loss(0.000%) latency(0.038), jitter(0.006) sla_map=0x3
Seq(2 tunnel-2): state(alive), packet-loss(0.000%) latency(0.035), jitter(0.004) sla_map=0x3
```

- When one shortcut is established:

```
# diagnose sys sdwan health-check
Health Check(ping):
Seq(1 tunnel-1): state(alive), packet-loss(0.000%) latency(0.039), jitter(0.003) sla_map=0x3
Seq(1 tunnel-1_0): state(alive), packet-loss(0.000%) latency(0.060), jitter(0.023) sla_map=0x3
Seq(2 tunnel-2): state(alive), packet-loss(0.000%) latency(0.035), jitter(0.002) sla_map=0x3
```

- When more than one shortcut is established:

```
# diagnose sys sdwan health-check
Health Check(ping):
Seq(1 tunnel-1): state(alive), packet-loss(0.000%) latency(0.036), jitter(0.004) sla_map=0x3
Seq(1 tunnel-1_0): state(alive), packet-loss(0.000%) latency(0.041), jitter(0.009) sla_map=0x3
Seq(2 tunnel-2): state(alive), packet-loss(0.000%) latency(0.030), jitter(0.005) sla_map=0x3
Seq(2 tunnel-2_0): state(alive), packet-loss(0.000%) latency(0.031), jitter(0.004) sla_map=0x3
```

### Hold down time to support SD-WAN service strategies

In a hub and spoke SD-WAN topology with shortcuts created over ADVPN, a downed or recovered shortcut can affect which member is selected by an SD-WAN service strategy. When a downed shortcut tunnel recovers and the shortcut is added back into the service strategy, the shortcut is held at a low priority until the hold down time has elapsed.

By default, the hold down time is zero seconds. It can be set to 0 - 10000000 seconds.

The hold down time also applies to the primary VPN tunnels between hub and spoke devices.

<!-- page 1492 -->

**To configure the hold down time:**

```
config system sdwan
    config service
        edit 1
            set hold-down-time <integer>
        next
    end
end
```

### Example

In this example, the hold down time is set to 15 seconds, and then the SD-WAN service is looked at before and after the hold down elapses after a downed shortcut recovers.

**To configure the hold down time:**

```
config system sdwan
    config service
        edit 1
            set hold-down-time 15
        next
    end
end
```

**To view which SD-WAN member is selected before and after the hold down time elapses:**

Before the hold down time has elapsed:

```
# diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x200
  Gen(34), TOS(0x0/0x0), Protocol(0: 1->65535), Mode(priority), link-cost-factor(packet-loss),
link-cost-threshold(0), health-check(ping)
Hold down time(15) seconds, Hold start at 2003 second, now 2010
  Member sub interface(4):
    1: seq_num(1), interface(vd2-1):
       1: vd2-1_0(86)
    3: seq_num(2), interface(vd2-2):
       1: vd2-2_0(88)
  Members(4):
    1: Seq_num(1 vd2-1), alive, packet loss: 27.000%, selected
    2: Seq_num(2 vd2-2_0), alive, packet loss: 0.000%, selected
    3: Seq_num(2 vd2-2), alive, packet loss: 0.000%, selected
    4: Seq_num(1 vd2-1_0), alive, packet loss: 61.000%, selected
  Dst address(1):
        33.1.1.101-33.1.1.200
```

<!-- page 1493 -->
After the hold down time has elapsed:

```
# diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x200
  Gen(35), TOS(0x0/0x0), Protocol(0: 1->65535), Mode(priority), link-cost-factor(packet-loss),
link-cost-threshold(0), health-check(ping)
Hold down time(15) seconds, Hold start at 2018 second, now 2019
  Member sub interface(4):
    2: seq_num(2), interface(vd2-2):
       1: vd2-2_0(88)
    3: seq_num(1), interface(vd2-1):
       1: vd2-1_0(86)
  Members(4):
    1: Seq_num(2 vd2-2_0), alive, packet loss: 0.000%, selected
    2: Seq_num(2 vd2-2), alive, packet loss: 0.000%, selected
    3: Seq_num(1 vd2-1), alive, packet loss: 24.000%, selected
    4: Seq_num(1 vd2-1_0), alive, packet loss: 44.000%, selected
  Dst address(1):
        33.1.1.101-33.1.1.200\
```

### Keeping sessions in established ADVPN shortcuts while they remain in SLA

In an SD-WAN hub and spoke configuration where ADVPN is used, when a primary shortcut goes out of SLA, traffic switches to the backup shortcut. During idle timeout, sessions will prefer using the primary parent tunnel and try to establish a new primary shortcut. However, because it is out of SLA, traffic switches back to the backup shortcut, which causes unnecessary traffic interruption.

The `sla-stickiness` option keeps existing sessions on the established ADVPN shortcuts while they remain in SLA instead of switching to a new link every idle timeout. New sessions will be routed through the primary shortcut if it is in SLA.

```
config system sdwan
    config service
        edit <id>
            set mode sla
            set sla-stickiness {enable | disable}
        next
    end
end
```

<!-- page 1494 -->
The `sla-stickiness` option can be applied in the following use cases.

**Use case 1:**

**1.** The sessions will switch over to the backup shortcut due to the primary shortcut being out of SLA. **2.** After an idle timeout, the primary shortcut is torn down, and the routes will be reinstalled on the primary parent tunnel. **3.** When `sla-stickiness` is enabled, even though the primary parent tunnel is preferred, established ADVPN sessions will remain on the backup shortcut (stickiness) instead of switching to the primary parent tunnel. **4.** New sessions will be routed to the primary parent tunnel and trigger the primary shortcut, then traffic switches to the primary shortcut if it is in SLA.

**Use case 2:**

**1.** The sessions will switch over to the backup shortcut due to the primary shortcut being out of SLA. **2.** After some time, the primary shortcut becomes in SLA. **3.** When `sla-stickiness` is enabled, even though primary shortcut is preferred, established ADVPN sessions will remain on the backup shortcut (stickiness) instead of switching to the primary shortcut. **4.** New sessions will be routed through the primary shortcut.

### Example topology

The following examples demonstrates using the `sla-stickiness` option.

After an idle timeout occurs, existing sessions remain on the spoke12-p1_0 backup shortcut tunnel. New sessions will try to create a shortcut over spoke11-p1, but will fall back to spoke12-p1_0 when it detects spoke11-p1 is out of SLA.

Only use case 2 is applicable in ADVPN 2.0 with shortcut stickiness.

<!-- page 1495 -->

### Use case 1 example

**To configure shortcut stickiness for ADVPN shortcuts:**

**1.** Configure SD-WAN on the Spoke_1 FortiGate:

```
config system sdwan
    set status enable
    config zone
        edit "virtual-wan-link"
        next
    end
    config members
        edit 1
            set interface "spoke11-p1"
        next
        edit 2
            set interface "spoke12-p1"
        next
    end
    config health-check
        edit "1"
            set server "9.0.0.1"
            set members 1 2
            config sla
                edit 1
                next
            end
        next
    end
    config service
        edit 1
            set name "1"
            set mode sla
            set sla-stickiness enable
            set dst "all"
            set src "10.1.100.0"
            config sla
                edit "1"
                    set id 1
                next
            end
            set priority-members 1 2
        next
    end
end
```

**2.** Verify the SD-WAN configuration. **a.** Verify the health check status:

```
# diagnose sys sdwan health-check
Health Check(1):
Seq(1 spoke11-p1): state(alive), packet-loss(0.000%) latency(0.368), jitter(0.051), mos
(4.404), bandwidth-up(999999), bandwidth-dw(1000000), bandwidth-bi(1999999) sla_map=0x1
Seq(2 spoke12-p1): state(alive), packet-loss(0.000%) latency(0.211), jitter(0.019), mos
(4.404), bandwidth-up(999999), bandwidth-dw(999979), bandwidth-bi(1999978) sla_map=0x1
```

<!-- page 1496 -->
**b.** Verify the service status:

```
# diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x2200 use-shortcut-sla sla-stickiness
 Tie break: cfg
  Gen(1), TOS(0x0/0x0), Protocol(0: 1->65535), Mode(sla), sla-compare-order
  Members(2):
    1: Seq_num(1 spoke11-p1), alive, sla(0x1), gid(0), cfg_order(0), local cost(0),
selected
    2: Seq_num(2 spoke12-p1), alive, sla(0x1), gid(0), cfg_order(1), local cost(0),
selected
  Src address(1):
        10.1.100.0-10.1.100.255
  Dst address(1):
        0.0.0.0-255.255.255.255
```

The SD-WAN service rule prefers the primary parent tunnel (spoke11-p1) over the backup parent tunnel (spoke12-p1) before shortcuts are established. **3.** Send traffic from PC-1 to PC-2 to trigger the primary shortcut. Verify the diagnostics. **a.** Run a sniffer trace:

```
# diagnose sniffer packet any 'host 192.168.5.44' 4
interfaces=[any]
filters=[host 192.168.5.44]
14.878761 port2 in 10.1.100.22 -> 192.168.5.44: icmp: echo request
14.878905 spoke11-p1 out 10.1.100.22 -> 192.168.5.44: icmp: echo request
14.879842 spoke11-p1 in 192.168.5.44 -> 10.1.100.22: icmp: echo reply
14.880082 port2 out 192.168.5.44 -> 10.1.100.22: icmp: echo reply
15.879761 port2 in 10.1.100.22 -> 192.168.5.44: icmp: echo request
15.879882 spoke11-p1_0 out 10.1.100.22 -> 192.168.5.44: icmp: echo request
15.880433 spoke11-p1_0 in 192.168.5.44 -> 10.1.100.22: icmp: echo reply
15.880496 port2 out 192.168.5.44 -> 10.1.100.22: icmp: echo reply
```

The SD-WAN service rule sends traffic to the parent tunnel (spoke11-p1) initially, and then switches to the primary shortcut tunnel (spoke11-p1_0) once it is established. **b.** Verify the service status:

```
# diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x2200 use-shortcut-sla sla-stickiness
 Tie break: cfg
  Gen(2), TOS(0x0/0x0), Protocol(0: 1->65535), Mode(sla), sla-compare-order
  Member sub interface(3):
    2: seq_num(1), interface(spoke11-p1):
       1: spoke11-p1_0(57)
  Members(3):
    1: Seq_num(1 spoke11-p1_0), alive, sla(0x1), gid(0), cfg_order(0), local cost(0),
selected
    2: Seq_num(1 spoke11-p1), alive, sla(0x1), gid(0), cfg_order(0), local cost(0),
selected
    3: Seq_num(2 spoke12-p1), alive, sla(0x1), gid(0), cfg_order(1), local cost(0),
selected
  Src address(1):
        10.1.100.0-10.1.100.255
  Dst address(1):
        0.0.0.0-255.255.255.255
```

<!-- page 1497 -->
The SD-WAN service rule prefers the primary shortcut tunnel (spoke11-p1_0) over other tunnels. **4.** Make the primary shortcut be out of SLA. The traffic will switch to the backup parent tunnel and trigger the backup shortcut. Verify the diagnostics. **a.** Run a sniffer trace:

```
# diagnose sniffer packet any 'host 192.168.5.44' 4
interfaces=[any]
filters=[host 192.168.5.44]
20.588046 port2 in 10.1.100.22 -> 192.168.5.44: icmp: echo request
20.588157 spoke12-p1 out 10.1.100.22 -> 192.168.5.44: icmp: echo request
20.588791 spoke12-p1 in 192.168.5.44 -> 10.1.100.22: icmp: echo reply
20.588876 port2 out 192.168.5.44 -> 10.1.100.22: icmp: echo reply
21.589079 port2 in 10.1.100.22 -> 192.168.5.44: icmp: echo request
21.589190 spoke12-p1_0 out 10.1.100.22 -> 192.168.5.44: icmp: echo request
21.589661 spoke12-p1_0 in 192.168.5.44 -> 10.1.100.22: icmp: echo reply
21.589733 port2 out 192.168.5.44 -> 10.1.100.22: icmp: echo reply
```

When the primary shortcut tunnel goes out of SLA (spoke11-p1_0, alive, sla(0x0)), traffic reroutes to the backup parent tunnel (spoke12-p1) and then to the backup shortcut tunnel (spoke12-p1_0) once established. **b.** Verify the service status:

```
# diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x2200 use-shortcut-sla sla-stickiness
 Tie break: cfg
  Gen(23), TOS(0x0/0x0), Protocol(0: 1->65535), Mode(sla), sla-compare-order
  Member sub interface(4):
    1: seq_num(1), interface(spoke11-p1):
       1: spoke11-p1_0(62)
    3: seq_num(2), interface(spoke12-p1):
       1: spoke12-p1_0(63)
  Members(4):
    1: Seq_num(1 spoke11-p1), alive, sla(0x1), gid(0), cfg_order(0), local cost(0),
selected
    2: Seq_num(2 spoke12-p1_0), alive, sla(0x1), gid(0), cfg_order(1), local cost(0),
selected
    3: Seq_num(2 spoke12-p1), alive, sla(0x1), gid(0), cfg_order(1), local cost(0),
selected
    4: Seq_num(1 spoke11-p1_0), alive, sla(0x0), gid(0), cfg_order(0), local cost(0),
selected
  Src address(1):
        10.1.100.0-10.1.100.255
  Dst address(1):
        0.0.0.0-255.255.255.255
```

<!-- page 1498 -->
The backup shortcut tunnel (spoke12-p1_0) is now preferred. **5.** After an idle timeout, the primary shortcut is torn down. The primary parent tunnel is now preferred, but traffic is still kept on the backup shortcut due to `sla-stickiness` being enabled. Verify the diagnostics. **a.** Verify the service status:

```
# diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x2200 use-shortcut-sla sla-stickiness
 Tie break: cfg
  Gen(24), TOS(0x0/0x0), Protocol(0: 1->65535), Mode(sla), sla-compare-order
  Member sub interface(3):
    3: seq_num(2), interface(spoke12-p1):
       1: spoke12-p1_0(63)
  Members(3):
    1: Seq_num(1 spoke11-p1), alive, sla(0x1), gid(0), cfg_order(0), local cost(0),
selected
    2: Seq_num(2 spoke12-p1_0), alive, sla(0x1), gid(0), cfg_order(1), local cost(0),
selected
    3: Seq_num(2 spoke12-p1), alive, sla(0x1), gid(0), cfg_order(1), local cost(0),
selected
  Src address(1):
        10.1.100.0-10.1.100.255
  Dst address(1):
        0.0.0.0-255.255.255.255
```

**b.** Run a sniffer trace:

```
  # diagnose sniffer packet any 'host 192.168.5.44' 4
  interfaces=[any]
  filters=[host 192.168.5.44]
  1.065143 port2 in 10.1.100.22 -> 192.168.5.44: icmp: echo request
  1.065218 spoke12-p1_0 out 10.1.100.22 -> 192.168.5.44: icmp: echo request
  1.065471 spoke12-p1_0 in 192.168.5.44 -> 10.1.100.22: icmp: echo reply
  1.065508 port2 out 192.168.5.44 -> 10.1.100.22: icmp: echo reply
  2.066155 port2 in 10.1.100.22 -> 192.168.5.44: icmp: echo request
  2.066198 spoke12-p1_0 out 10.1.100.22 -> 192.168.5.44: icmp: echo request
  2.066442 spoke12-p1_0 in 192.168.5.44 -> 10.1.100.22: icmp: echo reply
  2.066480 port2 out 192.168.5.44 -> 10.1.100.22: icmp: echo reply
  3.067201 port2 in 10.1.100.22 -> 192.168.5.44: icmp: echo request
  3.067255 spoke12-p1_0 out 10.1.100.22 -> 192.168.5.44: icmp: echo request
3.067507 spoke12-p1_0 in 192.168.5.44 -> 10.1.100.22: icmp: echo reply
3.067544 port2 out 192.168.5.44 -> 10.1.100.22: icmp: echo reply
```

<!-- page 1499 -->
**6.** Send new traffic from PC1 to PC2. The traffic is routed to the primary parent tunnel and triggers the primary shortcut, then traffic will switch to the primary shortcut if it is in SLA. Verify the connection. **a.** Run a sniffer trace:

```
# diagnose sniffer packet any 'host 192.168.5.4' 4
interfaces=[any]
filters=[host 192.168.5.4]
17.120310 port2 in 10.1.100.22 -> 192.168.5.4: icmp: echo request
17.120475 spoke11-p1 out 10.1.100.22 -> 192.168.5.4: icmp: echo request
17.121096 spoke11-p1 in 192.168.5.4 -> 10.1.100.22: icmp: echo reply
17.121151 port2 out 192.168.5.4 -> 10.1.100.22: icmp: echo reply
18.121331 port2 in 10.1.100.22 -> 192.168.5.4: icmp: echo request
18.121480 spoke11-p1_0 out 10.1.100.22 -> 192.168.5.4: icmp: echo request
18.121954 spoke11-p1_0 in 192.168.5.4 -> 10.1.100.22: icmp: echo reply
18.122007 port2 out 192.168.5.4 -> 10.1.100.22: icmp: echo reply
...
```

At first, traffic tries to go to the primary parent tunnel so that it can trigger the primary shortcut to establish. The primary shortcut (spoke11-p1_0) is in SLA and new traffic flows through it.

```
...
14.194066 port2 in 10.1.100.22 -> 192.168.5.4: icmp: echo request
14.194247 spoke12-p1_0 out 10.1.100.22 -> 192.168.5.4: icmp: echo request
14.194499 spoke12-p1_0 in 192.168.5.4 -> 10.1.100.22: icmp: echo reply
14.194565 port2 out 192.168.5.4 -> 10.1.100.22: icmp: echo reply
15.195093 port2 in 10.1.100.22 -> 192.168.5.4: icmp: echo request
15.195174 spoke12-p1_0 out 10.1.100.22 -> 192.168.5.4: icmp: echo request
15.195326 spoke12-p1_0 in 192.168.5.4 -> 10.1.100.22: icmp: echo reply
15.195361 port2 out 192.168.5.4 -> 10.1.100.22: icmp: echo reply
```

After the primary shortcut goes out of SLA, the traffic switches to the backup shortcut (spoke12-p1_0). **b.** Verify the service status:

```
# diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x2200 use-shortcut-sla sla-stickiness
 Tie break: cfg
  Gen(36), TOS(0x0/0x0), Protocol(0: 1->65535), Mode(sla), sla-compare-order
  Member sub interface(4):
    1: seq_num(1), interface(spoke11-p1):
       1: spoke11-p1_0(67)
    3: seq_num(2), interface(spoke12-p1):
       1: spoke12-p1_0(66)
  Members(4):
    1: Seq_num(1 spoke11-p1), alive, sla(0x1), gid(0), cfg_order(0), local cost(0),
selected
    2: Seq_num(2 spoke12-p1_0), alive, sla(0x1), gid(0), cfg_order(1), local cost(0),
selected
    3: Seq_num(2 spoke12-p1), alive, sla(0x1), gid(0), cfg_order(1), local cost(0),
selected
    4: Seq_num(1 spoke11-p1_0), alive, sla(0x0), gid(0), cfg_order(0), local cost(0),
selected
  Src address(1):
        10.1.100.0-10.1.100.255
  Dst address(1):
        0.0.0.0-255.255.255.255
```

<!-- page 1500 -->
New traffic switches back to the backup shortcut while the primary shortcut is still out of SLA.

### Use case 2 example

**To configure shortcut stickiness for ADVPN shortcuts:**

**1.** Configure SD-WAN on the Spoke_1 FortiGate:

```
config system sdwan
    set status enable
    config zone
        edit "virtual-wan-link"
            set advpn-select enable
            set advpn-health-check "1"
        next
    end
    config members
        edit 1
            set interface "spoke11-p1"
            set transport-group 1
        next
        edit 2
            set interface "spoke12-p1"
            set transport-group 2
        next
    end
    config health-check
        edit "1"
            set server "9.0.0.1"
            set members 1 2
            config sla
                edit 1
                next
            end
        next
    end
    config service
        edit 1
            set name "1"
            set mode sla
            set dst "all"
            set src "10.1.100.0"
            set sla-stickiness enable
            config sla
                edit "1"
                    set id 1
                next
            end
            set priority-members 1 2
        next
    end
end
```

<!-- page 1501 -->
**2.** Verify the SD-WAN configuration. **a.** Verify the health check status:

```
# diagnose sys sdwan health-check
Health Check(1):
Seq(1 spoke11-p1): state(alive), packet-loss(0.000%), latency(0.186), jitter(0.040), mos
(4.404), custom_profile(0.000), bandwidth-up(999999), bandwidth-dw(999996), bandwidth-bi
(1999995), sla_map=0x1
Seq(2 spoke12-p1): state(alive), packet-loss(0.000%), latency(0.131), jitter(0.018), mos
(4.404), custom_profile(0.000), bandwidth-up(999999), bandwidth-dw(999996), bandwidth-bi
(1999995), sla_map=0x1
```

**b.** Verify the service status:

```
# diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0xc200 use-shortcut-sla use-shortcut sla-stickiness
 Tie break: cfg
 Shortcut priority: 3
  Gen(1), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(sla), sla-compare-
order
  Members(2):
    1: Seq_num(1 spoke11-p1 virtual-wan-link), alive, sla(0x1), gid(0), cfg_order(0),
local cost(0), selected
    2: Seq_num(2 spoke12-p1 virtual-wan-link), alive, sla(0x1), gid(0), cfg_order(1),
local cost(0), selected
  Src address(1):
        10.1.100.0-10.1.100.255
  Dst address(1):
        0.0.0.0-255.255.255.255
```

The SD-WAN service rule prefers the primary parent tunnel (spoke11-p1) over the backup parent tunnel (spoke12-p1) before shortcuts are established. **3.** Send traffic from PC-1 to PC-2 to trigger the primary shortcut. Verify the diagnostics. **a.** Run a sniffer trace:

```
# diagnose sniffer packet any 'host 192.168.5.44' 4interfaces=[any]
filters=[host 192.168.5.44]
3.323508 port2 in 10.1.100.22 -> 192.168.5.44: icmp: echo request
3.323600 spoke11-p1 out 10.1.100.22 -> 192.168.5.44: icmp: echo request
3.324079 spoke11-p1 in 192.168.5.44 -> 10.1.100.22: icmp: echo reply
3.324246 port2 out 192.168.5.44 -> 10.1.100.22: icmp: echo reply
4.324515 port2 in 10.1.100.22 -> 192.168.5.44: icmp: echo request
4.324576 spoke11-p1_0 out 10.1.100.22 -> 192.168.5.44: icmp: echo request
4.325037 spoke11-p1_0 in 192.168.5.44 -> 10.1.100.22: icmp: echo reply
4.325066 port2 out 192.168.5.44 -> 10.1.100.22: icmp: echo reply
```

<!-- page 1502 -->
The SD-WAN service rule sends traffic to the parent tunnel (spoke11-p1) initially, and then switches to the primary shortcut tunnel (spoke11-p1_0) once it is established. **b.** Verify the service status:

```
# diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0xc200 use-shortcut-sla use-shortcut sla-stickiness
 Tie break: cfg
 Shortcut priority: 3
  Gen(27), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(sla), sla-compare-
order
  Member sub interface(3):
    2: seq_num(1), interface(spoke11-p1):
       1: spoke11-p1_0(82)
  Members(3):
    1: Seq_num(1 spoke11-p1_0 virtual-wan-link), alive, sla(0x1), gid(0), cfg_order(0),
local cost(0), selected
    2: Seq_num(1 spoke11-p1 virtual-wan-link), alive, sla(0x1), gid(0), cfg_order(0),
local cost(0), selected
    3: Seq_num(2 spoke12-p1 virtual-wan-link), alive, sla(0x1), gid(0), cfg_order(1),
local cost(0), selected
  Src address(1):
        10.1.100.0-10.1.100.255
  Dst address(1):
        0.0.0.0-255.255.255.255
```

The SD-WAN service rule prefers the primary shortcut tunnel (spoke11-p1_0) over other tunnels. **4.** Make the primary shortcut be out of SLA. The traffic will switch to the backup parent tunnel and trigger the backup shortcut. Verify the diagnostics. **a.** Run a sniffer trace:

```
# diagnose sniffer packet any 'host 192.168.5.44' 4
interfaces=[any]
filters=[host 192.168.5.44]
27.299268 port2 in 10.1.100.22 -> 192.168.5.44: icmp: echo request
27.299331 spoke12-p1 out 10.1.100.22 -> 192.168.5.44: icmp: echo request
27.299862 spoke12-p1 in 192.168.5.44 -> 10.1.100.22: icmp: echo reply
27.299889 port2 out 192.168.5.44 -> 10.1.100.22: icmp: echo reply
28.300301 port2 in 10.1.100.22 -> 192.168.5.44: icmp: echo request
28.300372 spoke12-p1_0 out 10.1.100.22 -> 192.168.5.44: icmp: echo request
28.300938 spoke12-p1_0 in 192.168.5.44 -> 10.1.100.22: icmp: echo reply
28.300970 port2 out 192.168.5.44 -> 10.1.100.22: icmp: echo reply
```

When the primary shortcut tunnel goes out of SLA (spoke11-p1_0, alive, sla(0x0)), traffic reroutes to the backup parent tunnel (spoke12-p1) and then to the backup shortcut tunnel (spoke12-p1_0) once established.

<!-- page 1503 -->

**b.** Verify the service status:

```
# diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0xc200 use-shortcut-sla use-shortcut sla-stickiness
 Tie break: cfg
 Shortcut priority: 3
  Gen(38), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(sla), sla-compare-
order
  Member sub interface(4):
    2: seq_num(1), interface(spoke11-p1):
       1: spoke11-p1_0(84)
    3: seq_num(2), interface(spoke12-p1):
       1: spoke12-p1_0(85)
  Members(4):
    1: Seq_num(2 spoke12-p1_0 virtual-wan-link), alive, sla(0x1), gid(0), cfg_order(1),
local cost(0), selected
    2: Seq_num(1 spoke11-p1 virtual-wan-link), alive, sla(0x1), gid(0), cfg_order(0),
local cost(0), selected
    3: Seq_num(2 spoke12-p1 virtual-wan-link), alive, sla(0x1), gid(0), cfg_order(1),
local cost(0), selected
    4: Seq_num(1 spoke11-p1_0 virtual-wan-link), alive, sla(0x0), gid(0), cfg_order(0),
local cost(0), selected
  Src address(1):
        10.1.100.0-10.1.100.255
  Dst address(1):
        0.0.0.0-255.255.255.255
```

The backup shortcut tunnel (spoke12-p1_0) is now preferred. **5.** After an idle timeout, the primary shortcut is torn down. The primary parent tunnel is now preferred, but traffic is still kept on the backup shortcut due to `sla-stickiness` being enabled. Verify the diagnostics. **a.** Verify the service status:

```
# diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0xc200 use-shortcut-sla use-shortcut sla-stickiness
 Tie break: cfg
 Shortcut priority: 3
  Gen(42), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(sla), sla-compare-
order
  Member sub interface(4):
    3: seq_num(1), interface(spoke11-p1):
       1: spoke11-p1_0(84)
    4: seq_num(2), interface(spoke12-p1):
       1: spoke12-p1_0(85)
  Members(4):
    1: Seq_num(1 spoke11-p1_0 virtual-wan-link), alive, sla(0x1), gid(0), cfg_order(0),
local cost(0), selected
    2: Seq_num(2 spoke12-p1_0 virtual-wan-link), alive, sla(0x1), gid(0), cfg_order(1),
local cost(0), selected
    3: Seq_num(1 spoke11-p1 virtual-wan-link), alive, sla(0x1), gid(0), cfg_order(0),
local cost(0), selected
    4: Seq_num(2 spoke12-p1 virtual-wan-link), alive, sla(0x1), gid(0), cfg_order(1),
local cost(0), selected
  Src address(1):
        10.1.100.0-10.1.100.255
  Dst address(1):
        0.0.0.0-255.255.255.255
```

<!-- page 1504 -->
**b.** Run a sniffer trace:

```
# diagnose sniffer packet any 'host 192.168.5.44' 4interfaces=[any]
filters=[host 192.168.5.44]
0.636838 port2 in 10.1.100.22 -> 192.168.5.44: icmp: echo request
0.636866 spoke12-p1_0 out 10.1.100.22 -> 192.168.5.44: icmp: echo request
0.637067 spoke12-p1_0 in 192.168.5.44 -> 10.1.100.22: icmp: echo reply
0.637082 port2 out 192.168.5.44 -> 10.1.100.22: icmp: echo reply
1.637876 port2 in 10.1.100.22 -> 192.168.5.44: icmp: echo request
1.637900 spoke12-p1_0 out 10.1.100.22 -> 192.168.5.44: icmp: echo request
1.638090 spoke12-p1_0 in 192.168.5.44 -> 10.1.100.22: icmp: echo reply
1.638105 port2 out 192.168.5.44 -> 10.1.100.22: icmp: echo reply
```

**6.** Send new traffic from PC1 to PC2 and run a sniffer trace. The traffic is routed to the primary shortcut.

```
# diagnose sniffer packet any 'host 192.168.5.4' 4interfaces=[any]
filters=[host 192.168.5.44]
2.792200 port2 in 10.1.100.22 -> 192.168.5.44: icmp: echo request
2.792302 spoke11-p1_0 out 10.1.100.22 -> 192.168.5.44: icmp: echo request
2.792612 spoke11-p1_0 in 192.168.5.44 -> 10.1.100.22: icmp: echo reply
2.792651 port2 out 192.168.5.44 -> 10.1.100.22: icmp: echo reply
3.793217 port2 in 10.1.100.22 -> 192.168.5.44: icmp: echo request
3.793273 spoke11-p1_0 out 10.1.100.22 -> 192.168.5.44: icmp: echo request
3.793522 spoke11-p1_0 in 192.168.5.44 -> 10.1.100.22: icmp: echo reply
3.793560 port2 out 192.168.5.44 -> 10.1.100.22: icmp: echo reply
```

### Using a single IKE selector in ADVPN to match all SD-WAN control plane traffic

In the SD-WAN with ADVPN use case, two spokes can communicate with each other on the control plane by an ADVPN shortcut. In order to separate the control traffic from data traffic, the IKE creates a dynamic selector for health check packets sent between the spokes. BGP traffic is also matched by this dynamic IKE selector. Therefore, when spokes establish BGP peering with other spokes, the BGP traffic does not count towards the data traffic and will not impact IPsec idle timeout and shortcut tunnel tear down.

### Example

In this example, SD-WAN with ADVPN is configured. The IPsec ADVPN shortcut tunnel is required to tear down when it is idle. SD-WAN health checks are configured, and BGP neighbors established between the spokes is required.

<!-- page 1505 -->

**To configure the Hub FortiGate:**

**1.** Configure the phase 1 interface:

```
config vpn ipsec phase1-interface
    edit "Hub"
        set type dynamic
        set interface "port2"
        set ike-version 2
        set peertype any
        set net-device disable
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set add-route disable
        set dpd on-idle
        set auto-discovery-sender enable
        set psksecret ************
        set dpd-retryinterval 60
    next
end
```

**2.** Configure the phase 2 interface:

```
config vpn ipsec phase2-interface
    edit "Hub"
        set phase1name "Hub"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm
chacha20poly1305
    next
end
```

**3.** Configure the VPN interface:

```
config system interface
    edit "Hub"
        set vdom "root"
        set ip 10.10.1.250 255.255.255.255
        set allowaccess ping
        set type tunnel
        set remote-ip 10.10.1.254 255.255.255.0
        set snmp-index 50
        set interface "port2"
    next
end
```

<!-- page 1506 -->
**4.** Configure the BGP settings:

```
config router bgp
    set as 65412
    config neighbor
        edit "10.10.1.1"
            set advertisement-interval 0
            set remote-as 65412
            set route-reflector-client enable
        next
        edit "10.10.1.2"
            set advertisement-interval 0
            set remote-as 65412
            set route-reflector-client enable
        next
    end
    config network
        edit 1
            set prefix 174.16.101.0 255.255.255.0
        next
    end
end
```

**To configure the Spoke1 FortiGate:**

**1.** Configure the phase 1 interface:

```
  config vpn ipsec phase1-interface
     edit "Spoke1"
         set interface "port1"
         set ike-version 2
         set peertype any
         set net-device enable
         set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
  chacha20poly1305-prfsha256
         set add-route disable
         set npu-offload disable
         set idle-timeout enable
         set idle-timeoutinterval 5
         set auto-discovery-receiver enable
         set remote-gw 172.16.200.4
         set psksecret ************
    next
end
```

<!-- page 1507 -->
**2.** Configure the phase 2 interface:

```
config vpn ipsec phase2-interface
    edit "Spoke1"
        set phase1name "Spoke1"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm
chacha20poly1305
    next
end
```

**3.** Configure the VPN interface:

```
config system interface
    edit "Spoke1"
        set vdom "root"
        set ip 10.10.1.1 255.255.255.255
        set allowaccess ping
        set type tunnel
        set remote-ip 10.10.1.254 255.255.255.0
        set snmp-index 28
        set interface "port1"
    next
end
```

**4.** Configure the BGP settings:

```
config router bgp
    set as 65412
    config neighbor
        edit "10.10.1.250"
            set advertisement-interval 0
            set remote-as 65412
        next
        edit "10.10.1.2"
            set remote-as 65412
        next
    end
    config network
        edit 1
            set prefix 10.1.100.0 255.255.255.0
        next
    end
end
```

**5.** Configure the SD-WAN settings:

```
config system sdwan
    set status enable
    config zone
        edit "virtual-wan-link"
        next
    end
    config members
        edit 1
            set interface "Spoke1"
        next
    end
    config health-check
        edit "1"
            set server "174.16.101.44"
            set members 0
        next
    end
end
```

<!-- page 1508 -->
**To configure the Spoke2 FortiGate:**

**1.** Configure the phase 1 interface:

```
config vpn ipsec phase1-interface
    edit "Spoke2"
        set interface "wan1"
        set ike-version 2
        set peertype any
        set net-device enable
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set add-route disable
        set npu-offload disable
        set idle-timeout enable
        set idle-timeoutinterval 5
        set auto-discovery-receiver enable
        set remote-gw 172.16.200.4
        set psksecret ************
    next
end
```

**2.** Configure the phase 2 interface:

```
config vpn ipsec phase2-interface
    edit "Spoke2"
        set phase1name "Spoke2"
        set proposal aes128-sha1 aes256-sha1 aes128-sha256 aes256-sha256 aes128gcm aes256gcm
chacha20poly1305
    next
end
```

**3.** Configure the VPN interface:

```
config system interface
    edit "Spoke2"
        set vdom "root"
        set ip 10.10.1.2 255.255.255.255
        set allowaccess ping
        set type tunnel
        set remote-ip 10.10.1.254 255.255.255.0
        set snmp-index 15
        set interface "wan1"
    next
end
```

<!-- page 1509 -->
**4.** Configure the BGP settings:

```
config router bgp
    set as 65412
    config neighbor
        edit "10.10.1.250"
            set advertisement-interval 0
            set remote-as 65412
        next
        edit "10.10.1.1"
            set remote-as 65412
        next
    end
    config network
        edit 1
            set prefix 192.168.4.0 255.255.255.0
        next
    end
end
```

**5.** Configure the SD-WAN settings:

```
config system sdwan
    set status enable
    config zone
        edit "virtual-wan-link"
        next
    end
    config members
        edit 1
            set interface "Spoke2"
        next
    end
    config health-check
        edit "1"
            set server "174.16.101.44"
            set members 0
        next
    end
end
```

<!-- page 1510 -->
**To verify the configuration:**

**1.** Send traffic between the spokes to establish the ADVPN shortcut. **2.** Verify the IPsec tunnel state on the Spoke1 FortiGate:

```
Spoke1 # diagnose vpn tunnel list
list all ipsec tunnel in vd 0
------------------------------------------------------
name=Spoke1_0 ver=2 serial=7 172.16.200.1:0->172.16.200.3:0 tun_id=10.10.1.2 tun_
id6=::10.0.0.3 dst_mtu=1500 dpd-link=on weight=1
bound_if=19 lgwy=static/1 tun=intf mode=dial_inst/3 encap=none/66224 options[102b0]=create_dev
rgwy-chg frag-rfc
                   role=primary accept_traffic=1 overlay_id=0
parent=Spoke1 index=0
proxyid_num=2 child_num=0 refcnt=6 ilast=0 olast=0 ad=r/2
stat: rxp=0 txp=1 rxb=0 txb=40
dpd: mode=on-demand on=1 idle=20000ms retry=3 count=0 seqno=1
natt: mode=none draft=0 interval=0 remote_port=0
fec: egress=0 ingress=0
proxyid=Spoke1 proto=0 sa=1 ref=5 serial=2 adr health-check
  src: 0:0.0.0.0-255.255.255.255:0
  dst: 0:10.10.1.2-10.10.1.2:0
  SA:
       ref=3 options=92626 type=00 soft=0 mtu=1438 expire=43055/0B replaywin=2048
       seqno=214 esn=0 replaywin_lastseq=00000213 qat=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=43189/43200
  dec: spi=17a473be esp=aes key=16 40dfada9532cefe5563de71ac5908aa1
       ah=sha1 key=20 36e967d9b6fce8807132c3923d0edfae6cb6c115
  enc: spi=75cde30a esp=aes key=16 9bf08196d6830455a75bc676e04c816f
       ah=sha1 key=20 638db13dc4db0a6e5f523047805d18413eea4d4d
  dec:pkts/bytes=1060/42958, enc:pkts/bytes=1062/77075
  npu_flag=00 npu_rgwy=172.16.200.3 npu_lgwy=172.16.200.1 npu_selid=c dec_npuid=0 enc_npuid=0
proxyid=Spoke1 proto=0 sa=1 ref=2 serial=1 adr
  src: 0:0.0.0.0-255.255.255.255:0
  dst: 0:0.0.0.0-255.255.255.255:0
  SA:
       ref=3 options=12226 type=00 soft=0 mtu=1438 expire=43055/0B replaywin=2048
       seqno=2 esn=0 replaywin_lastseq=00000000 qat=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=43189/43200
  dec: spi=17a473bd esp=aes key=16 c78e5085857d0c5842e394fc44b38822
       ah=sha1 key=20 0bb885a85f77aa491a1209e4d36b7cddd7caf152
  enc: spi=75cde309 esp=aes key=16 6717935721e4a25428d6a7a633da75a9
       ah=sha1 key=20 eaf092280cf5b9f9db09ac95258786ffbfacead0
  dec:pkts/bytes=0/0, enc:pkts/bytes=2/144
  npu_flag=00 npu_rgwy=172.16.200.3 npu_lgwy=172.16.200.1 npu_selid=b dec_npuid=0 enc_npuid=0
------------------------------------------------------
name=Spoke1 ver=2 serial=1 172.16.200.1:0->172.16.200.4:0 tun_id=172.16.200.4 tun_
id6=::172.16.200.4 dst_mtu=1500 dpd-link=on weight=1
bound_if=19 lgwy=static/1 tun=intf mode=auto/1 encap=none/560 options[0230]=create_dev frag-
rfc
     role=primary accept_traffic=1 overlay_id=0
proxyid_num=1 child_num=1 refcnt=5 ilast=0 olast=0 ad=r/2
stat: rxp=542 txp=553 rxb=22117 txb=22748
dpd: mode=on-demand on=1 idle=20000ms retry=3 count=0 seqno=0
natt: mode=none draft=0 interval=0 remote_port=0
fec: egress=0 ingress=0
proxyid=Spoke1 proto=0 sa=1 ref=4 serial=1 adr
  src: 0:0.0.0.0-255.255.255.255:0
  dst: 0:0.0.0.0-255.255.255.255:0
  SA:
       ref=3 options=12226 type=00 soft=0 mtu=1438 expire=42636/0B replaywin=2048
       seqno=22a esn=0 replaywin_lastseq=0000021f qat=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=42900/43200
  dec: spi=17a473bc esp=aes key=16 eff2dc03b48968bb55b9e3950ebde431
       ah=sha1 key=20 5db42a32aec15bc8a5fe392c256d1ae8ab3b4ef8
  enc: spi=bdc3bd80 esp=aes key=16 d0ec06b61ad572cc8813b599edde8c68
       ah=sha1 key=20 0306850f0184d957e9475da33d7971653a95c233
  dec:pkts/bytes=1084/44234, enc:pkts/bytes=1106/80932
  npu_flag=00 npu_rgwy=172.16.200.4 npu_lgwy=172.16.200.1 npu_selid=0 dec_npuid=0 enc_npuid=0
```

<!-- page 1511 -->
The dynamic selector is created (highlighted) for SD-WAN control traffic, SD-WAN health checks, and BGP between spokes traffic. **3.** Verify the BGP neighbors and check the routing table:

```
Spoke1 # get router info bgp summary
VRF 0 BGP router identifier 172.16.200.1, local AS number 65412
BGP table version is 8
1 BGP AS-PATH entries
0 BGP community entries
Neighbor
            V
                      AS MsgRcvd MsgSent
                                           TblVer
                                                  InQ OutQ Up/Down
                                                                    State/PfxRcd
10.10.1.2
            4
                   65412
                              52
                                      76
                                                7
                                                    0
                                                         0 00:06:27
                                                                           1
10.10.1.250 4
                   65412
                              70
                                      69
                                                1
                                                    0
                                                         0 00:58:44
                                                                           2
Total number of neighbors 2
```

**4.** Stop sending traffic between the spokes, and wait for a few minutes (idle timeout). **5.** Verify the IPsec tunnel state on the Spoke1 FortiGate:

```
Spoke1 # diagnose vpn tunnel list
list all ipsec tunnel in vd 0
------------------------------------------------------
name=Spoke1 ver=2 serial=1 172.16.200.1:0->172.16.200.4:0 tun_id=172.16.200.4 tun_
id6=::172.16.200.4 dst_mtu=1500 dpd-link=on weight=1
bound_if=19 lgwy=static/1 tun=intf mode=auto/1 encap=none/560 options[0230]=create_dev frag-
rfc
     role=primary accept_traffic=1 overlay_id=0
proxyid_num=1 child_num=0 refcnt=4 ilast=0 olast=0 ad=r/2
stat: rxp=1467 txp=1469 rxb=60190 txb=60214
dpd: mode=on-demand on=1 idle=20000ms retry=3 count=0 seqno=0
natt: mode=none draft=0 interval=0 remote_port=0
fec: egress=0 ingress=0
proxyid=Spoke1 proto=0 sa=1 ref=3 serial=1 adr
  src: 0:0.0.0.0-255.255.255.255:0
  dst: 0:0.0.0.0-255.255.255.255:0
  SA:
       ref=3 options=12226 type=00 soft=0 mtu=1438 expire=42199/0B replaywin=2048
       seqno=5be esn=0 replaywin_lastseq=000005bc qat=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=42903/43200
  dec: spi=76fdf7d1 esp=aes key=16 b26fd2dae76665f580d255b67f79df1e
       ah=sha1 key=20 14b0acc3c8c92a0af8ab43ff0437d2141b6d3f65
  enc: spi=bdc3bd85 esp=aes key=16 3eae3ad42aa32d7cdd972dfca286acd1
       ah=sha1 key=20 3655f67ee135f38e3f0790f1c7e3bd19c4a9285c
  dec:pkts/bytes=2934/120380, enc:pkts/bytes=2938/214606
  npu_flag=00 npu_rgwy=172.16.200.4 npu_lgwy=172.16.200.1 npu_selid=0 dec_npuid=0 enc_npuid=0
```

<!-- page 1512 -->
The shortcut tunnel between the spokes has been torn down. When data traffic is idle, the BGP traffic does not get sent on the data traffic selector, so the tunnel is not kept alive. This behavior is the expected, which consequently allows the shortcut tunnel to be torn down when idle. **6.** Verify the IKE debugs messages to confirm the ADVPN shortcut was torn down:

```
Spoke1 # diagnose debug enable
Spoke1 # diagnose debug application ike -1
...
ike 0:Spoke1_0: connection idle time-out
ike 0:Spoke1_0: deleting
ike 0:Spoke1_0: flushing
ike 0:Spoke1_0: deleting IPsec SA with SPI 75cde338
ike 0:Spoke1_0:Spoke1: deleted IPsec SA with SPI 75cde338, SA count: 0
ike 0:Spoke1_0: sending SNMP tunnel DOWN trap for Spoke1
ike 0:Spoke1_0: tunnel down event 0.0.0.0
ike 0:Spoke1_0:Spoke1: delete
ike 0:Spoke1_0: deleting IPsec SA with SPI 75cde337
ike 0:Spoke1_0:Spoke1: deleted IPsec SA with SPI 75cde337, SA count: 0
ike 0:Spoke1_0: sending SNMP tunnel DOWN trap for Spoke1
ike 0:Spoke1_0: tunnel down event 0.0.0.0
ike 0:Spoke1_0:Spoke1: delete
ike 0:Spoke1_0: flushed
ike 0:Spoke1_0:23:86: send informational
ike 0:Spoke1_0:23: sent IKE msg (INFORMATIONAL): 172.16.200.1:500->172.16.200.3:500, len=80,
vrf=0, id=0304e1284a432105/fa7d3fd75e7f481e:00000004
ike 0:Spoke1_0: delete connected route 10.10.1.1 -> 10.10.1.2
ike 0:Spoke1_0: delete dynamic
ike 0:Spoke1_0: deleted
ike 0:Spoke1: schedule auto-negotiate
ike 0: comes 172.16.200.3:500->172.16.200.1:500,ifindex=19,vrf=0....
ike 0: IKEv2 exchange=INFORMATIONAL_RESPONSE id=0304e1284a432105/fa7d3fd75e7f481e:00000004
len=80
```

### ADVPN in large scale deployments

Phase 2 selectors can be used to inject IKE routes on the ADVPN shortcut tunnel. When configuration method (`mode-cfg`) is enabled in IPsec phase 1 configuration, enabling `mode-cfg-allow-client-selector` allows custom phase 2 selectors to be configured. By also enabling the addition of a route to the peer destination selector (`add-route`) in the phase 1 configuration, IKE routes based on the phase 2 selectors can be injected. This means that routes do not need to be reflected on the hub to propagate them between spokes, avoiding possible BGP daemon process load issues and improving network scalability in a large-scale ADVPN network.

<!-- page 1513 -->

Route map rules can apply priorities to BGP routes. On the hub, priorities can be set in a route map's rules, and the route map can be applied on BGP routes. This allows the hub to mark the preferred path learned from the spokes with a priority value (lower priority is preferred), instead of using multiple SD-WAN policy routes on the hub. When a preferred outbound route map (`route-map-out-preferable`) is also configured in an SD-WAN neighbor on the spoke, deploying SD-WAN rules on the hub to steer traffic from the hub to a spoke is unnecessary.

SD-WAN members' local cost can be exchanged on the ADVPN shortcut tunnel so that spokes can use the remote cost as tiebreak to select a preferred shortcut. If multiple shortcuts originate from the same member to different members on the same remote spoke, then the remote cost on the shortcuts is used as the tiebreak to decide which shortcut is preferred.

In this example, SD-WAN is configured on an ADVPN network with a BGP neighbor per overlay.

Instead of reflecting BGP routes with the route-reflector on the hub, when the shortcuts are triggered, IKE routes on the shortcuts are directly injected based on the configured phase 2 selectors to allow routes to be exchanged between spokes.

Routes between the hub and the spokes are exchanged by BGP, and the spokes use the default route to send spoke-to-spoke traffic to the hub and trigger the shortcuts.

Instead of configuring SD-WAN rules on the hub, different priorities are configured on the BGP routes by matching different BGP communities to steer traffic from the hub to the spokes.

**To configure Spoke 1:**

**1.** Configure phase 1:

```
config vpn ipsec phase1-interface
    edit "spoke11-p1"
        ...
        set ike-version 2
        set net-device enable
        set add-route enable
        set mode-cfg enable
        set auto-discovery-receiver enable
        set mode-cfg-allow-client-selector enable
        set link-cost 11
        ...
    next
    edit "spoke12-p1"
       ...
        set ike-version 2
        set net-device enable
        set add-route enable
        set mode-cfg enable
        set auto-discovery-receiver enable
        set mode-cfg-allow-client-selector enable
        set link-cost 21
    next
end
```

<!-- page 1514 -->
**2.** Configure phase 2:

```
config vpn ipsec phase2-interface
    edit "spoke11-p2"
        ...
        set src-name "LAN_Net"
        set dst-name "all"
    next
    edit "spoke12-p2"
        ...
        set src-name "LAN_Net"
        set dst-name "all"
    next
end
```

**3.** Configure an address group: Spoke 1 uses LAN subnet 10.1-3.100.0/24.

```
config firewall addrgrp
    edit "LAN_Net"
        set member "10.1.100.0" "10.2.100.0" "10.3.100.0"
    next
end
```

**4.** Configure route maps:

- If overlay 1 to the hub is in SLA, attach "65000:1" to the BGP routes advertised to the hub over overlay 1.

- If overlay 2 to the hub is in SLA, attach "65000:2" to the BGP routes advertised to the hub over overlay 2.

- If any overlay to the hub is out of SLA, attach "65000:9999" to the BGP routes advertised to the hub over any overlay.

```
config router route-map
    edit "HUB_CARRIER1"
        config rule
            edit 1
                set set-community "65000:1"
                ...
            next
        end
        ...
    next
    edit "HUB_CARRIER2"
        config rule
            edit 1
                set set-community "65000:2"
                ...
            next
        end
        ...
    next
    edit "HUB_BAD"
        config rule
            edit 1
                set set-community "65000:9999"
                ...
            next
        end
        ...
    next
end
```

<!-- page 1515 -->
**5.** Configure BGP and SD-WAN members and neighbors:

```
config router bgp
    set as 65412
    config neighbor
        edit "10.10.15.253"
            set remote-as 65412
            set route-map-out "HUB_BAD"
            set route-map-out-preferable "HUB_CARRIER1"
            ...
        next
        edit "10.10.16.253"
            set remote-as 65412
            set route-map-out "HUB_BAD"
            set route-map-out-preferable "HUB_CARRIER2"
            ...
        next
    end
end
config system sdwan
    config members
        edit 1
            set interface "spoke11-p1"
            set cost 10
        next
        edit 2
            set interface "spoke12-p1"
            set cost 20
        next
    end
    config neighbor
        edit "10.10.15.253"
            set member 1
            set health-check "1"
            set sla-id 1
        next
        edit "10.10.16.253"
            set member 2
            set health-check "11"
            set sla-id 1
        next
    end
end
```

<!-- page 1516 -->
**To configure Spoke 2:**

**1.** Configure phase 1:

```
config vpn ipsec phase1-interface
    edit "spoke21-p1"
        ...
        set ike-version 2
        set net-device enable
        set add-route enable
        set mode-cfg enable
        set auto-discovery-receiver enable
        set mode-cfg-allow-client-selector enable
        set link-cost 101
        ...
    next
    edit "spoke22-p1"
       ...
        set ike-version 2
        set net-device enable
        set add-route enable
        set mode-cfg enable
        set auto-discovery-receiver enable
        set mode-cfg-allow-client-selector enable
        set link-cost 201
    next
end
```

**2.** Configure phase 2:

```
config vpn ipsec phase2-interface
    edit "spoke21-p2"
        ...
        set src-name "LAN_Net"
        set dst-name "all"
    next
    edit "spoke22-p2"
        ...
        set src-name "LAN_Net"
        set dst-name "all"
    next
end
```

<!-- page 1517 -->
**3.** Configure an address group: Spoke 2 uses LAN subnet 192.168.5-7.0/24.

```
config firewall addrgrp
    edit "LAN_Net"
        set member "192.168.5.0" "192.168.6.0" "192.168.7.0"
    next
end
```

**4.** Configure route maps:

- If overlay 1 to the hub is in SLA, attach "65000:1" to the BGP routes advertised to the hub over overlay 1.

- If overlay 2 to the hub is in SLA, attach "65000:2" to the BGP routes advertised to the hub over overlay 2.

- If any overlay to the hub is out of SLA, attach "65000:9999" to the BGP routes advertised to the hub over any overlay.

```
config router route-map
    edit "HUB_CARRIER1"
        config rule
            edit 1
                set set-community "65000:1"
                ...
            next
        end
        ...
    next
    edit "HUB_CARRIER2"
        config rule
            edit 1
                set set-community "65000:2"
                ...
            next
        end
        ...
    next
    edit "HUB_BAD"
        config rule
            edit 1
                set set-community "65000:9999"
                ...
            next
        end
        ...
    next
end
```

<!-- page 1518 -->
**5.** Configure BGP and SD-WAN members and neighbors:

```
config router bgp
    set as 65412
    config neighbor
        edit "10.10.15.253"
            set remote-as 65412
            set route-map-out "HUB_BAD"
            set route-map-out-preferable "HUB_CARRIER1"
            ...
        next
        edit "10.10.16.253"
            set remote-as 65412
            set route-map-out "HUB_BAD"
            set route-map-out-preferable "HUB_CARRIER2"
            ...
        next
    end
end
config system sdwan
    config members
        edit 1
            set interface "spoke21-p1"
            set cost 10
        next
        edit 2
            set interface "spoke22-p1"
            set cost 20
        next
    end
    config neighbor
        edit "10.10.15.253"
            set member 1
            set health-check "1"
            set sla-id 1
        next
        edit "10.10.16.253"
            set member 2
            set health-check "11"
            set sla-id 1
        next
    end
end
```

<!-- page 1519 -->
**To configure the hub:**

**1.** Configure the route maps:

- Set the priority to 100 for routes with community 65000:1, indicating that they are in SLA for overlay 1.

- Set the priority to 200 for routes with community 65000:2, indicating that they are in SLA for overlay 2.

- Set the priority to 9999 for routes with community 65000:9999, indicating that they are out of SLA for any overlay.

```
config router route-map
     edit "Set_Pri"
        config rule
            edit 1
                set match-community "comm_65000:1"
                set set-priority 100
            next
            edit 2
                set match-community "comm_65000:2"
                set set-priority 200
            next
            edit 3
                set match-community "comm_65000:9999"
                set set-priority 9999
            next
        end
    next
end
```

**2.** Configure BGP:

```
config router bgp
    set as 65412
    config neighbor-group
        edit "advpn"
            set remote-as 65412
            set route-map-in "Set_Pri"
            ...
        next
        edit "advpn2"
            set remote-as 65412
            set route-map-in "Set_Pri"
            ...
        next
    end
    config neighbor-range
        edit 1
            set prefix 10.10.15.0 255.255.255.0
            set neighbor-group "advpn"
        next
        edit 2
            set prefix 10.10.16.0 255.255.255.0
            set neighbor-group "advpn2"
        next
    end
end
```

<!-- page 1520 -->
**To test the configuration:**

**1.** Check the routing tables on the spokes: Spoke 1:

```
spoke-1 (root) # get router info routing-table all
B*
        0.0.0.0/0 [200/0] via 10.10.15.253 (recursive is directly connected, spoke11-p1),
00:01:17, [1/0]
                        // default route to hub
                         [200/0] via 10.10.16.253 (recursive is directly connected, spoke12-
p1), 00:01:17, [1/0]
B
        9.0.0.0/24 [200/0] via 10.10.15.253 (recursive is directly connected, spoke11-p1),
00:01:17, [1/0]
                       // route to the server behind hub
                          [200/0] via 10.10.16.253 (recursive is directly connected, spoke12-
p1), 00:01:17, [1/0]
C
        10.1.100.0/24 is directly connected, port2
                                                              // route to PC 1
C
        10.10.15.0/24 is directly connected, spoke11-p1
                                                              // overlay 1
C
        10.10.15.1/32 is directly connected, spoke11-p1
C
        10.10.16.0/24 is directly connected, spoke12-p1
                                                              // overlay 2
C
        10.10.16.1/32 is directly connected, spoke12-p1
```

Spoke 2:

```
spoke-2 (root) # get router info routing-table all
B*
        0.0.0.0/0 [200/0] via 10.10.15.253 (recursive is directly connected, spoke21-p1),
00:46:14, [1/0]
                        // default route to hub
                         [200/0] via 10.10.16.253 (recursive is directly connected, spoke22-
p1), 00:46:14, [1/0]
B
        9.0.0.0/24 [200/0] via 10.10.15.253 (recursive is directly connected, spoke21-p1),
00:46:18, [1/0]
                       // route to the server behind hub
                          [200/0] via 10.10.16.253 (recursive is directly connected, spoke22-
p1), 00:46:18, [1/0]
C
        10.10.15.0/24 is directly connected, spoke21-p1
                                                              // overlay 1
C
        10.10.15.2/32 is directly connected, spoke21-p1
C
        10.10.16.0/24 is directly connected, spoke22-p1
                                                              // overlay 2
C
        10.10.16.2/32 is directly connected, spoke22-p1
C
        192.168.5.0/24 is directly connected, port2
                                                              // route to PC 2
```

**2.** Send traffic from PC 1 to PC 2 and trigger the shortcut: The IKE routes on the shortcut are directly injected based on the phase 2 selectors, and spoke-to-spoke traffic then goes directly through the shortcut instead of going through the hub. Spoke 1:

```
spoke-1 (root) # get router info routing-table static
S
        192.168.5.0/24 [15/0] via spoke11-p1_0 tunnel 172.16.200.4 vrf 0, [1/0]
S
        192.168.6.0/24 [15/0] via spoke11-p1_0 tunnel 172.16.200.4 vrf 0, [1/0]
S
        192.168.7.0/24 [15/0] via spoke11-p1_0 tunnel 172.16.200.4 vrf 0, [1/0]
spoke-1 (root) # diagnose sniffer packet any 'host 192.168.5.44' 4
interfaces=[any]
filters=[host 192.168.5.44]
1.446306 port2 in 10.1.100.22 -> 192.168.5.44: icmp: echo request
1.446327 spoke11-p1_0 out 10.1.100.22 -> 192.168.5.44: icmp: echo request
1.446521 spoke11-p1_0 in 192.168.5.44 -> 10.1.100.22: icmp: echo reply
1.446536 port2 out 192.168.5.44 -> 10.1.100.22: icmp: echo reply
```

<!-- page 1521 -->
Spoke 2:

```
spoke-2 (root) # get router info routing-table static
S
        10.1.100.0/24 [15/0] via spoke21-p1_0 tunnel 10.10.15.1 vrf 0, [1/0]
S
        10.2.100.0/24 [15/0] via spoke21-p1_0 tunnel 10.10.15.1 vrf 0, [1/0]
S
        10.3.100.0/24 [15/0] via spoke21-p1_0 tunnel 10.10.15.1 vrf 0, [1/0]
```

**3.** Confirm that the overlays are in SLA on the spokes: Spoke 1:

```
spoke-1 (root) # diagnose sys sdwan
                                     neighbor
Neighbor(10.10.15.253): member(1)role(standalone)
        Health-check(1:1)
                           sla-pass selected alive
Neighbor(10.10.16.253): member(2)role(standalone)
        Health-check(11:1)
                            sla-pass selected alive
```

Spoke 2:

```
spoke-2 (root) # diagnose sys sdwan neighbor
Neighbor(10.10.15.253): member(1)role(standalone)
        Health-check(1:1)
                           sla-pass selected alive
Neighbor(10.10.16.253): member(2)role(standalone)
        Health-check(11:1)
                            sla-pass selected alive
```

**4.** On the hub, check that the routes received from the spokes have the expected priorities:

```
hub (root) # diagnose ip route list | grep proto=11
tab=254 vf=0 scope=0 type=1 proto=11 prio=100 0.0.0.0/0.0.0.0/0->10.1.100.0/24 pref=0.0.0.0
gwy=10.10.15.1 dev=101(hub-phase1)
tab=254 vf=0 scope=0 type=1 proto=11 prio=200 0.0.0.0/0.0.0.0/0->10.1.100.0/24 pref=0.0.0.0
gwy=10.10.16.1 dev=102(hub2-phase1)
tab=254 vf=0 scope=0 type=1 proto=11 prio=100 0.0.0.0/0.0.0.0/0->192.168.5.0/24 pref=0.0.0.0
gwy=10.10.15.2 dev=101(hub-phase1)
tab=254 vf=0 scope=0 type=1 proto=11 prio=200 0.0.0.0/0.0.0.0/0->192.168.5.0/24 pref=0.0.0.0
gwy=10.10.16.2 dev=102(hub2-phase1)
```

The priority set by the hub's route map is based on the community string received from the spoke. The route with a lower priority value is selected, so traffic to Spoke 1 goes out on the hub-phase1 tunnel:

```
hub (root) # diagnose sniffer packet any 'host 9.0.0.2' 4
interfaces=[any]
filters=[host 9.0.0.2]
2.735456 R190 in 9.0.0.2 -> 10.1.100.22: icmp: echo request
2.735508 hub-phase1 out 9.0.0.2 -> 10.1.100.22: icmp: echo request
2.735813 hub-phase1 in 10.1.100.22 -> 9.0.0.2: icmp: echo reply
2.735854 R190 out 10.1.100.22 -> 9.0.0.2: icmp: echo reply
```

<!-- page 1522 -->
**5.** If overlay 1 goes out of SLA, the priorities of the routes on the hub are updated and traffic from the hub to Spoke 1 goes through overlay 2: Spoke 1:

```
spoke-1 (root) # diagnose sys sdwan
                                     neighbor
Neighbor(10.10.15.253): member(1)role(standalone)
        Health-check(1:1)
                           sla-fail alive
Neighbor(10.10.16.253): member(2)role(standalone)
        Health-check(11:1)
                            sla-pass selected alive
```

Spoke 2:

```
spoke-2 (root) # diagnose sys sdwan neighbor
Neighbor(10.10.15.253): member(1)role(standalone)
        Health-check(1:1)
                           sla-fail alive
Neighbor(10.10.16.253): member(2)role(standalone)
        Health-check(11:1)
                            sla-pass selected alive
```

Hub:

```
hub (root) # diagnose ip route list | grep proto=11
tab=254 vf=0 scope=0 type=1 proto=11 prio=200 0.0.0.0/0.0.0.0/0->10.1.100.0/24 pref=0.0.0.0
gwy=10.10.16.1 dev=102(hub2-phase1)
tab=254 vf=0 scope=0 type=1 proto=11 prio=9999 0.0.0.0/0.0.0.0/0->10.1.100.0/24 pref=0.0.0.0
gwy=10.10.15.1 dev=101(hub-phase1)
tab=254 vf=0 scope=0 type=1 proto=11 prio=200 0.0.0.0/0.0.0.0/0->192.168.5.0/24 pref=0.0.0.0
gwy=10.10.16.2 dev=102(hub2-phase1)
tab=254 vf=0 scope=0 type=1 proto=11 prio=9999 0.0.0.0/0.0.0.0/0->192.168.5.0/24 pref=0.0.0.0
gwy=10.10.15.2 dev=101(hub-phase1)
hub (root) # diagnose sniffer packet any 'host 9.0.0.2' 4
interfaces=[any]
filters=[host 9.0.0.2]
3.550181 R190 in 9.0.0.2 -> 10.1.100.22: icmp: echo request
3.550234 hub2-phase1 out 9.0.0.2 -> 10.1.100.22: icmp: echo request
3.550713 hub2-phase1 in 10.1.100.22 -> 9.0.0.2: icmp: echo reply
3.550735 R190 out 10.1.100.22 -> 9.0.0.2: icmp: echo reply
```

**6.** Verify the service diagnostics on Spoke 1:

```
# diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x200 use-shortcut-sla
 Tie break: cfg
  Gen(4), TOS(0x0/0x0), Protocol(0: 1->65535), Mode(sla), sla-compare-order
  Members(2):
    1: Seq_num(1 spoke11-p1), alive, sla(0x1), gid(0), cfg_order(0), local cost(10), selected
    2: Seq_num(2 spoke12-p1), alive, sla(0x1), gid(0), cfg_order(1), local cost(20), selected
  Src address(1):
        10.1.100.0-10.1.100.255
  Dst address(1):
        0.0.0.0-255.255.255.255
```

<!-- page 1523 -->
**7.** Verify the service diagnostics on Spoke 2:

```
# diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x200 use-shortcut-sla
 Tie break: cfg
  Gen(2), TOS(0x0/0x0), Protocol(0: 1->65535), Mode(sla), sla-compare-order
  Members(2):
    1: Seq_num(1 spoke21-p1), alive, sla(0x1), gid(0), cfg_order(0), local cost(10), selected
    2: Seq_num(2 spoke22-p1), alive, sla(0x1), gid(0), cfg_order(1), local cost(20), selected
  Src address(1):
        192.168.5.0-192.168.5.255
  Dst address(1):
        0.0.0.0-255.255.255.255
```

**8.** Trigger shortcuts between Spoke 1 and Spoke 2:

- Shortcuts spoke11-p1_1 and spoke11-p1_0 originate from spoke11-p1.

- spoke11-p1_1 corresponds to spoke21-p1_0 on Spoke 2.

- spoke11-p1_0 corresponds to spoke22-p1_0 on Spoke 2. Spoke 1:

```
# diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x200 use-shortcut-sla
 Tie break: cfg
  Gen(11), TOS(0x0/0x0), Protocol(0: 1->65535), Mode(sla), sla-compare-order
  Member sub interface(4):
    3: seq_num(1), interface(spoke11-p1):
       1: spoke11-p1_0(80)
       2: spoke11-p1_1(81)
  Members(4):
    1: Seq_num(1 spoke11-p1_1), alive, sla(0x1), gid(0), remote cost(101), cfg_order(0), local
cost(10), selected
    2: Seq_num(1 spoke11-p1_0), alive, sla(0x1), gid(0), remote cost(201), cfg_order(0), local
cost(10), selected
    3: Seq_num(1 spoke11-p1), alive, sla(0x1), gid(0), cfg_order(0), local cost(10), selected
    4: Seq_num(2 spoke12-p1), alive, sla(0x1), gid(0), cfg_order(1), local cost(20), selected
  Src address(1):
        10.1.100.0-10.1.100.255
  Dst address(1):
        0.0.0.0-255.255.255.255
```

Spoke 2:

<!-- page 1524 -->

```
# diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x200 use-shortcut-sla
 Tie break: cfg
  Gen(15), TOS(0x0/0x0), Protocol(0: 1->65535), Mode(sla), sla-compare-order
  Member sub interface(4):
    2: seq_num(1), interface(spoke21-p1):
       1: spoke21-p1_0(75)
    4: seq_num(2), interface(spoke22-p1):
       1: spoke22-p1_0(74)
  Members(4):
    1: Seq_num(1 spoke21-p1_0), alive, sla(0x1), gid(0), remote cost(11), cfg_order(0), local
cost(10), selected
    2: Seq_num(1 spoke21-p1), alive, sla(0x1), gid(0), cfg_order(0), local cost(10), selected
    3: Seq_num(2 spoke22-p1_0), alive, sla(0x1), gid(0), remote cost(11), cfg_order(1), local
cost(20), selected
    4: Seq_num(2 spoke22-p1), alive, sla(0x1), gid(0), cfg_order(1), local cost(20), selected
  Src address(1):
        192.168.5.0-192.168.5.255
  Dst address(1):
        0.0.0.0-255.255.255.255
```

The spoke11-p1_1 shortcut on Spoke 1 is preferred over spoke11-p1_0 due to the lower remote link cost of 101 when they have the same local SD-WAN member cost of 10. **9.** Verify the policy route list on Spoke 1:

```
# diagnose firewall proute list
list route policy info(vf=root):
id=2131755009(0x7f100001) vwl_service=1(1) vwl_mbr_seq=1 1 1 2 dscp_tag=0xfc 0xfc flags=0x0
tos=0x00 tos_mask=0x00 protocol=0 sport=0-65535 iif=0(any) dport=1-65535 path(4) oif=81
(spoke11-p1_1) oif=80(spoke11-p1_0) oif=54(spoke11-p1) oif=55(spoke12-p1)
source(1): 10.1.100.0-10.1.100.255
destination(1): 0.0.0.0-255.255.255.255
hit_count=176 last_used=2022-07-12 11:56:08
```

### Deprioritizing the hub-to-hub backbone using IKE phase 1 priority

In a multi-hub SD-WAN deployment, each spoke builds IPsec tunnels to multiple hubs for redundancy, and the hubs are interconnected by a high-speed backbone link. This backbone link is intended for inter-datacenter replication traffic, not as a transit path for branch-to-branch (spoke-to-spoke) communication. ADVPN may be used in conjunction with this setting.

Without explicit route-preference control, a spoke may learn a route to a peer spoke through the backbone link and elect to transit it for spoke-to-spoke traffic. This is often undesirable and inferior to routing through just one hub.

The `priority` setting available under `config vpn ipsec phase1-interface` assigns a route priority to the routes that FortiGate dynamically installs for a tunnel through the `add-route` mechanism. A lower priority value is preferred; a higher value is less preferred. By assigning a high priority value (for example, `2000`) to the hub-to-

<!-- page 1525 -->

hub backbone phase1-interface, the routes installed through the backbone are deprioritized relative to the spoke tunnels (which retain the default priority). As a result:

- Spoke-to-spoke traffic prefers the direct spoke→hub→spoke path through the spoke tunnels.

- If a local ISP link degrades or a primary spoke tunnel fails, traffic fails over to a backup tunnel on the same hub rather than transiting across the inter-datacenter backbone link.

GUI configuration is not supported for this feature. All configuration is performed in the CLI.

### CLI syntax

The `priority` setting is configured on the IPsec phase1-interface that represents the hub-to-hub backbone tunnel:

```
config vpn ipsec phase1-interface
    edit <backbone-phase1-name>
        set interface <outgoing-interface>
        set ike-version 2
        set remote-gw <peer-hub-wan-ip>
        set auto-discovery-sender enable
        set priority <integer>
        set add-route enable
        ...
    next
end
```

| **Parameter** | **Type** | **Description** |
|---|---|---|
| `priority` | integer | Route priority assigned to routes dynamically installed by this tunnel. Lower values are preferred. |
| `auto-` `discovery-` `sender` | enable/disable | Enables ADVPN shortcut discovery on this tunnel. Set to `enable` so the backbone can participate in shortcut signaling while remaining deprioritized for routing. |
| `add-route` | enable/disable | Controls whether routes are dynamically installed when the tunnel negotiates. The `priority` value applies to routes installed through this mechanism. (Default: `enable`.) |

The spoke-to-hub tunnels and the spoke-to-hub dynamic (dialup) tunnels on the hubs are configured without an explicit `priority`, so they inherit the default priority and remain preferred over the backbone tunnel's routes.

### Example: Deprioritizing the hub-to-hub backbone in a dual-hub ADVPN topology

An enterprise has two core datacenter hubs and two manufacturing-plant spokes:

- **Hub_1** — WAN `172.16.200.3`, LAN `192.168.4.0/24`

- **Hub_2** — WAN `172.16.200.4`, LAN `192.168.5.0/24`

- **Spoke_1** — WAN `172.16.200.1`, LAN `10.1.100.0/24`

- **Spoke_2** — WAN `172.16.200.2`, LAN `173.1.1.0/24`

The normal spoke-to-spoke path is:

<!-- page 1526 -->

Spoke 1 →VPN1→Hub 1 →VPN3→Spoke 2

The failure event is that the primary tunnel (VPN3) on Spoke 2 goes down. Without the backbone tunnel's `priority` configured, Spoke_1 may find the route over the backbone to be equally preferred as the VPN2 route. Setting the priority on the backbone link to be greater than the route through VPN2 ensures the backbone is not used while VPN2 is a valid path.

**Topology**

Each spoke has a connection to each hub (spoke-side phase1s `s1_h1`/`s1_h2` on Spoke 1, `s2_h1`/`s2_h2` on Spoke 2). The hubs host dynamic dialup phase1s (`h1_s1`/`h1_s2` on HUB1, `h2_s1`/`h2_s2` on HUB2). The inter-hub backbone is a static IPsec tunnel `h1_h2` (HUB1) ↔`h2_h1` (HUB2). VPN tunnels from HUB2 to Spoke1 are not shown.

**Prerequisites**

- An IPsec backbone tunnel provisioned between the two hubs (HUB1 ↔HUB2).

- 2 VPN tunnels from each spoke to each hub.

**Configuration**

This feature is not configurable in the GUI. All steps are performed in the CLI.

### Step 1 - Review Spoke 1's VPN interface configuration and policy

```
config vpn ipsec phase1-interface
    edit "s1_h1"
        set interface "port1"
        set ike-version 2
        set peertype any
        set net-device disable
        set exchange-ip-addr4 192.168.255.2
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set dhgrp 20 21
        set auto-discovery-sender enable
        set remote-gw 172.16.200.3
        set psksecret *
    next
    edit "s1_h2"
        set interface "port1"
        set ike-version 2
        set peertype any
        set net-device disable
        set exchange-ip-addr4 192.168.255.2
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set dhgrp 20 21
        set auto-discovery-sender enable
        set remote-gw 172.16.200.4
        set psksecret *
    next
end
config vpn ipsec phase2-interface
    edit "s1_h1_t1"
        set phase1name "s1_h1"
        set proposal aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305
        set dhgrp 20 21
        set auto-negotiate enable
    next
    edit "s1_h1_t2"
        set phase1name "s1_h1"
        set proposal aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305
        set dhgrp 20 21
        set auto-negotiate enable
    next
    edit "s1_h2_t3"
        set phase1name "s1_h2"
        set proposal aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305
        set dhgrp 20 21
        set auto-negotiate enable
    next
    edit "s1_h2_t4"
        set phase1name "s1_h2"
        set proposal aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305
        set dhgrp 20 21
        set auto-negotiate enable
    next
end
config firewall policy
    edit 1
        set srcintf "any"
        set dstintf "any"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set srcaddr6 "all"
        set dstaddr6 "all"
        set schedule "always"
        set service "ALL"
    next
end
```

<!-- page 1528 -->
Spoke 2 is configured the same way for it's VPN tunnels and policy.

### Step 2 - Review Hub 1's VPN interface configuration and policy

The hubs host dynamic phase1-interfaces to accept connections from the spokes. These are configured without an explicit `priority`, so they keep the default priority and remain preferred for spoke traffic.

```
config vpn ipsec phase1-interface
    edit "h1_s1"
        set type dynamic
        set interface "port1"
        set ike-version 2
        set peertype any
        set net-device disable
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set dpd on-idle
        set dhgrp 20 21
        set psksecret *
        set dpd-retryinterval 60
    next
    edit "h1_s2"
        set type dynamic
        set interface "port1"
        set ike-version 2
        set peertype any
        set net-device disable
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set dpd on-idle
        set dhgrp 20 21
        set psksecret *
        set dpd-retryinterval 60
    next
end
config vpn ipsec phase2-interface
    edit "h1_s1_t1"
        set phase1name "h1_s1"
        set proposal aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305
        set dhgrp 20 21
    next
    edit "h1_s1_t2"
        set phase1name "h1_s1"
        set proposal aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305
        set dhgrp 20 21
    next
    edit "h1_s2_t3"
        set phase1name "h1_s2"
        set proposal aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305
        set dhgrp 20 21
    next
    edit "h1_s2_t4"
        set phase1name "h1_s2"
        set proposal aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305
        set dhgrp 20 21
    next
end
config firewall policy
    edit 1
        set srcintf "any"
        set dstintf "any"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set srcaddr6 "all"
        set dstaddr6 "all"
        set schedule "always"
        set service "ALL"
    next
end
```

<!-- page 1529 -->
### Step 3 - Review Hub 1 and Hub 2's backbone VPN configuration

```
config vpn ipsec phase1-interface
    edit "h1_h2"
        set interface "port1"
        set ike-version 2
        set peertype any
        set net-device disable
        set exchange-ip-addr4 192.168.255.5
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set dhgrp 20 21
        set auto-discovery-sender enable
        set remote-gw 172.16.200.4
        set psksecret *
        set priority 2000
    next
end
config vpn ipsec phase2-interface
    edit "h1_h2_t5"
        set phase1name "h1_h2"
        set proposal aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305
        set dhgrp 20 21
    next
end
```

<!-- page 1530 -->
### Step 4 - Verify tunnels status, routing table, and kernel table on Hub 1

```
# diagnose vpn ike gateway list
vd: root/0
name: h1_s2_0
version: 2
interface: port1 7
addr: 172.16.200.3:500 -> 172.16.200.2:500
tun_id: 192.168.255.3/::10.0.51.220
remote_location: 0.0.0.0
network-id: 0
transport: UDP
created: 2106s ago
peer-id: 172.16.200.2
peer-id-auth: no
pending-queue: 0
PPK: no
IKE SA: created 1/1
                     established 1/1
                                      time 0/0/0 ms
IPsec SA: created 2/2
                       established 2/2
                                        time 0/0/0 ms
  id/spi: 14634 0de5992d05c99573/d8d35914bdf25c71
  direction: responder
  status: established 2106-2106s ago = 0ms
  proposal: aes128-sha256-ecp384
  child: no
  SK_ei: c2d03e1f0d67cc13-20da0a91b0e8c209
  SK_er: bb7a73d7283e3711-a0270bfd954dd255
  SK_ai: 73cfebdd8464c873-41b30f6bf681828e-ba5d1182216017d0-2ec5ca8bb06b7003
  SK_ar: 55ec4efbf0e037d7-fab58cc6f51f5637-d68d5dbf3b572c7a-8d5a288c55a2967c
  PPK: no
  message-id sent/recv: 35/3
  QKD: no
  PQC-KEM (IKE): no
  PQC-KEM (all IPsec): no
  lifetime/rekey: 86400/84023
  DPD sent/recv: 00000024/00000024
  peer-id: 172.16.200.2
vd: root/0
name: h1_s1_0
version: 2
interface: port1 7
addr: 172.16.200.3:500 -> 172.16.200.1:500
tun_id: 192.168.255.2/::10.0.51.221
remote_location: 0.0.0.0
network-id: 0
transport: UDP
created: 2106s ago
peer-id: 172.16.200.1
peer-id-auth: no
pending-queue: 0
PPK: no
IKE SA: created 1/1
                     established 1/1
                                      time 0/0/0 ms
IPsec SA: created 2/2
                       established 2/2
                                        time 0/0/0 ms
  id/spi: 14635 8e2ef521e41f4fd6/6583b8fd94ee2d26
  direction: responder
  status: established 2106-2106s ago = 0ms
  proposal: aes128-sha256-ecp384
  child: no
  SK_ei: 227616d2cc305fc1-8365ed1c72694a9d
  SK_er: c4a850b1e86b5b01-d123e7a5d4114ca8
  SK_ai: 7ffe2b17bc117e12-0d0b0b1fd67e1492-1285b3dc733674fc-4304a56ee87bac00
  SK_ar: c85a3029258a0623-ebfdb722e1d7e2e1-fa5f041d5704f8a1-0aa4e09adda158a0
  PPK: no
  message-id sent/recv: 35/3
  QKD: no
  PQC-KEM (IKE): no
  PQC-KEM (all IPsec): no
  lifetime/rekey: 86400/84023
  DPD sent/recv: 00000024/00000024
  peer-id: 172.16.200.1
vd: root/0
name: h1_h2
version: 2
interface: port1 7
addr: 172.16.200.3:500 -> 172.16.200.4:500
tun_id: 172.16.200.4/::172.16.200.4
remote_location: 0.0.0.0
network-id: 0
transport: UDP
virtual-interface-addr: remote: 192.168.255.5
created: 2105s ago
peer-id: 172.16.200.4
peer-id-auth: no
pending-queue: 0
PPK: no
IKE SA: created 1/1
                     established 1/1
                                      time 0/0/0 ms
IPsec SA: created 1/1
                       established 1/1
                                        time 0/0/0 ms
  id/spi: 14636 eb5914ea6c29e0d1/14adeab8b3750a4e
  direction: initiator
  status: established 2105-2105s ago = 0ms
  proposal: aes128-sha256-ecp384
  child: no
  SK_ei: ca1822ce7e71c0a4-9cfff7cea0f49ec8
  SK_er: e39644034f3001d2-d4673304dd3ca50d
  SK_ai: ec22f9eb9c6ad4c4-3a5102099ce81ab2-8e3f4b2e2fb3e039-ba759be2c319e362
  SK_ar: b43c0692c56dbee9-f25ff87c1b198efc-44ac36222f57fb3d-098c273cec665818
  PPK: no
  message-id sent/recv: 2/0
  QKD: no
  PQC-KEM (IKE): no
  PQC-KEM (all IPsec): no
  lifetime/rekey: 86400/83994
  DPD sent/recv: 00000000/00000000
  peer-id: 172.16.200.4
```

<!-- page 1532 -->
All three tunnels are up.

### Step 5 - Verify the routing table and kernel reflect the configured priority

```
# get router info routing-table all
Codes: K - kernel, C - connected, S - static, R - RIP, B - BGP
       O - OSPF, IA - OSPF inter area
       N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
       E1 - OSPF external type 1, E2 - OSPF external type 2
       i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area
       V - BGP VPNv4, E - BGP EVPN, L - Leaked, D - Directly leaked
       * - candidate default
Routing table for VRF=default(0)
S
        10.1.100.0/24 [15/0] via h1_s1 tunnel 192.168.255.2, 00:33:25, [1/0]
C
        22.202.2.0/24 is directly connected, port9, 3d18h32m
C
        172.16.200.0/24 is directly connected, port1, 01w1d01h
S
        173.1.1.0/24 [15/0] via h1_s2 tunnel 192.168.255.3, 00:33:25, [1/0]
C
        192.168.4.0/24 is directly connected, port2, 01w0d19h
C
        192.168.255.4/32 is directly connected, SDWAN-Loopback, 00:38:49
S
        192.168.255.5/32 [15/0] via h1_h2 tunnel 172.16.200.4, 00:33:24, [2000/0]
```

Note the priority on the last routing entry: 2000.

```
# get router info kernel | grep 192.168.255. -A 1
FGT-C (Interim)# get router info kernel | grep 192.168.255. -A 1
tab=65535 vf=0 vrf=0 scope=254 type=2(local) proto=2(kernel) prio=0 0.0.0.0/0.0.0.0/0-
>192.168.255.4/32 pref=192.168.255.4 gwy=0.0.0.0 dev=61(SDWAN-Loopback)
tab=65534 vf=0 vrf=0 scope=0 type=1(unicast) proto=11(zebra) prio=1 0.0.0.0/0.0.0.0/0-
>10.1.100.0/24 pref=0.0.0.0 gwy=192.168.255.2 dev=59(h1_s1)
tab=65534 vf=0 vrf=0 scope=0 type=1(unicast) proto=11(zebra) prio=1 0.0.0.0/0.0.0.0/0-
>173.1.1.0/24 pref=0.0.0.0 gwy=192.168.255.3 dev=59(h1_s2)
tab=65534 vf=0 vrf=0 scope=0 type=1(unicast) proto=11(zebra) prio=2000 0.0.0.0/0.0.0.0/0-
>192.168.255.5/32 pref=0.0.0.0 gwy=172.16.200.4 dev=56(h1_h2)
```

The last entry shows `prio=2000`.

<!-- page 1533 -->

## ADVPN 2.0

The SD-WAN with ADVPN solution has evolved to version 2.0 with major changes to ADVPN design and operation, including the introduction of edge discovery and path management for ADVPN spokes.

ADVPN 2.0 incorporates intelligence into the spokes to ensure shortcut tunnels (also known as shortcuts) are established using underlays available on both spokes and chosen based on matching certain link health criteria. In unique circumstances where spokes use different transports than the hub, ADVPN 2.0 can use overlay placeholders to trigger shortcuts between spokes over transports to which hubs are not connected.

ADVPN 2.0 provides a more flexible SD-WAN solution than the original ADVPN to achieve resiliency against underlay outages or degraded underlay performance because it no longer depends on specific BGP routing designs or mechanisms, including route reflection, BGP next hop recursive resolution, BGP per overlay, and BGP on loopback.

Currently, ADVPN 2.0 only supports IPv4.

The following topics describe further details about ADVPN 2.0:

- SD-WAN with ADVPN 2.0 versus previous ADVPN on page 1533

- SD-WAN CLI configuration on page 1534

- Example SD-WAN configurations using ADVPN 2.0 on page 1536

### SD-WAN with ADVPN 2.0 versus previous ADVPN

With the previous version of ADVPN and SD-WAN, shortcut path selection relied entirely on the overlays between the spokes. The hub and overlays were used to exchange IKE shortcut messages, and policy routes were configured on the hub to ensure shortcuts were established on the same overlay. In addition, user traffic was needed to trigger the process of establishing shortcuts.

With the latest version of ADVPN and SD-WAN, shortcut path selection is achieved through edge discovery and path management functionality on the ADVPN spokes.

**1.** Edge discovery:

- Expand IKE Shortcut-Reply message to allow the local spoke (spoke where user traffic is initiated) to obtain the remote spoke (destination spoke for user traffic) WAN link information, which includes IP address, transport group, link quality, link cost, and member configuration order.

- After shortcut establishment, WAN link information can be exchanged on the shortcut regularly every 5 seconds through UDP traffic. The path management function on the local spoke is regularly updated to pick up changes to remote or local overlays and select the best shortcut path accordingly. **2.** Path management: The local spoke handles the remote spoke WAN link information, calculates the best shortcut path per SD-WAN service or rule, and then advises IKE to establish a shortcut using the selected path.

- The local spoke directly sends a shortcut-query to a remote spoke to trigger a shortcut after path management chooses a path.

- Path management can trigger multiple shortcuts for load balancing SD-WAN rules. All created shortcuts use unique underlay paths. Traffic can be load balanced over these multiple shortcuts to use as much of the available WAN bandwidth as possible without wasting idle links if they are healthy. The

<!-- page 1534 -->

algorithm to calculate multiple shortcuts for the load balancing service will consider transport group and in-SLA status for local overlays.

- Spokes can automatically deactivate all shortcuts connecting to the same spoke when user traffic is not observed for a specified time interval. This is achieved by enabling a shared idle timeout setting in the IPsec VPN Phase 1 interface settings for associated overlays.

- When overlay placeholders are enabled, spokes can use overlay placeholders to trigger shortcuts between spokes over transports to which hubs are not connected.

Currently, ADVPN 2.0 only supports IPv4.

### SD-WAN CLI configuration

The `config system sdwan` command is used to configure ADVPN 2.0 on the spokes:

```
config system sdwan
    config zone
        edit <zone-name>
            set advpn-select {enable | disable}
            set advpn-health-check <health-check name>
        next
    end
    config members
        edit <integer>
            set transport-group <integer>
        next
    end
    config service
        edit <integer>
            set shortcut-priority {enable | disable | auto}
        next
    end
end
```

| **Command** | **Description** |
|---|---|
| `advpn-select {enable \|` `disable}` | Enable or disable SDWAN/ADVPN-2.0 (default=disabled). |
| `advpn-health-check <health-` `check name>` | Specify the health check for the spoke whose info will be sent to the peer spoke. |
| `transport-group <integer>` | Specify different group ID between (1 -255) to differentiate link-type, such as Internet, MPLS, LTE, Satellite. |
| `shortcut-priority {enable \|` `disable \| auto}` | Enable or disable making ADVPN shortcut a high priority over overlay parent interfaces, if SLA mode or link cost factor mode conditions are met: • `enable`: enable a high priority of ADVPN shortcut for this service. • `disable`: disable a high priority of ADVPN shortcut for this service. • `auto`: automatically enable a high priority of ADVPN shortcut for this service if ADVPN2.0 is enabled. |
| **Command** | **Description** |
| `diagnose sys sdwan advpn-` `session` | Diagnostic command run on local spoke to view remote spoke WAN link information and path manager shortcut path selection. The displayed name is the hostname or HA group name, if in HA. |

<!-- page 1535 -->

As with the previous version of ADVPN, on the hub, you must enable ADVPN and configure firewall policies between spokes.

The `config vpn ipsec phase1-interface` command is used to configure the shared idle timeout for overlays used by ADVPN.

```
config vpn ipsec phase1-interface
   edit <phase1-interface name>
      set idle-timeout {enable | disable}
      set shared-idle-timeout {enable | disable}
      set idle-timeoutinterval <integer>
   next
end
```

| **Command** | **Description** |
|---|---|
| `idle-timeout {enable \|` `disable}` | Enable/disable IPsec tunnel idle timeout (default = `disable`). Must be set to `enable` when `shared-idle-timeout` is enabled. |
| `shared-idle-timeout {enable` `\| disable}` | Enable/disable `shared-idle-timeout` on involved overlays (default = `disable`). |
| `idle-timeoutinterval` `<integer>` | IPsec tunnel idle timeout, in minutes (5 - 43200, default = 5). |

The `config vpn ipsec phase1-interface` command is used to configure overlay placeholders, and shortcut tunnels require each spoke to be configured with these settings:

```
config vpn ipsec phase1-interface
    edit <placeholder_phase1_interface_name>
        set type dynamic
        ...
        set net-device enable
        ...
        set auto-discovery-dialup-placeholder {enable | disable}
    next
end
```

| **Command** | **Description** |
|---|---|
| `auto-discovery-dialup-` `placeholder {enable \|` `disable}` | Enable/disable overlay placeholder tunnels (default = disable). |

Currently, ADVPN 2.0 only supports IPv4.

<!-- page 1536 -->

### Example SD-WAN configurations using ADVPN 2.0

The configuration example illustrates the edge discovery and path management processes for a typical hub and spoke topology. This example focuses on SD-WAN configuration for steering traffic and establishing shortcuts in the direction from Spoke 1 to Spoke 2.

- Network Topology on page 1536

- SD-WAN configuration and health check status on page 1537

- Scenario 1: Traffic matching SD-WAN rule 1 on page 1540

- Scenario 2: Traffic matching SD-WAN rule 2 on page 1541

- Scenario 3: Traffic matching SD-WAN rule 3 on page 1543

- Scenario 4: Spoke 2 H1_T22 overlay link out-of-SLA on page 1545

- Scenario 5: Traffic matching SD-WAN rule configured for load balancing on page 1548

Currently, ADVPN 2.0 only supports IPv4.

### Network Topology

In this example, BGP per overlay was used for dynamic routing to distribute the LAN routes behind each spoke to the other spoke. However, this was a design choice. You can also use BGP on loopback for this example.

Spokes 1 and 2 have the following VPN overlays between themselves and the hub:

| **VPN Overlays** | **IP address on Spoke 1** | **IP address on Spoke 2** |
|---|---|---|
| H1_T11 | 172.31.80.1/32 | 172.31.80.2/32 |
| **VPN Overlays** | **IP address on Spoke 1** | **IP address on Spoke 2** |
| H1_T22 | 172.31.81.1/32 | 172.31.81.2/32 |
| H1_T33 | 172.31.82.1/32 | 172.31.82.2/32 |

<!-- page 1537 -->

SD-WAN Rules/Services defined on Spoke 1:

| **SD-WAN Rule/Service** **1** | **SD-WAN Rule/Service** **2** | **SD-WAN Rule/Service** **3** |
|---|---|---|
| H1_T11 | H1_T22 | H1_T33 |

| H1_T22 | H1_T11 | H1_T11 |
|---|---|---|
| H1_T33 | H1_T33 | H1_T22 |

| Strategy for choosing outgoing interfaces | Lowest cost (SLA) | Lowest cost (SLA) | Best quality, link cost factor: packet loss |
|---|---|---|---|

Throughout this example, transport group 1 is used for VPN overlays over Internet links while transport group 2 is used for the VPN overlay over an MPLS link.

In this example, user traffic is initiated behind Spoke 1 and destined to Spoke 2. Because of this, Spoke 1 is considered the local spoke, and Spoke 2 is considered the remote spoke.

### SD-WAN configuration and health check status

This section includes:

- SD-WAN configuration and health check status on Spoke 1: on page 1537

- SD-WAN configuration and health check status on Spoke 2: on page 1539

**SD-WAN configuration and health check status on Spoke 1:**

```
config system sdwan
    set status enable
    config zone
        edit "virtual-wan-link"
        next
        edit "overlay"
            set advpn-select enable
            set advpn-health-check "HUB"
        next
    end
    config members
        edit 1
            set interface "H1_T11"
            set zone "overlay"
            set transport-group 1
        next
        edit 2
            set interface "H1_T22"
            set zone "overlay"
            set transport-group 1
        next
        edit 3
            set interface "H1_T33"
            set zone "overlay"
            set transport-group 2
        next
    end
    config health-check
        edit "HUB"
            set server "172.31.100.100"
            set members 1 2 3
            config sla
                edit 1
                    set link-cost-factor latency
                    set latency-threshold 100
                next
            end
        next
    end
    config service
        edit 1
            set name "1"
            set mode sla
            set shortcut-priority enable
            set dst "spoke-2_LAN-1" "Tunnel_IPs"
            set src "spoke-1_LAN-1" "Tunnel_IPs"
            config sla
                edit "HUB"
                    set id 1
                next
            end
            set priority-members 1 2 3
        next
        edit 2
            set name "2"
            set mode sla
            set shortcut-priority enable
            set dst "spoke-2_LAN-2" "Tunnel_IPs"
            set src "spoke-1_LAN-1" "Tunnel_IPs"
            config sla
                edit "HUB"
                    set id 1
                next
            end
            set priority-members 2 1 3
        next
        edit 3
            set name "3"
            set mode priority
            set dst "spoke-2_LAN-3" "Tunnel_IPs"
            set src "spoke-1_LAN-1" "Tunnel_IPs"
            set health-check "HUB"
            set link-cost-factor packet-loss
            set priority-members 3 1 2
        next
    end
end
# diagnose sys sdwan health-check
Health Check(HUB):
Seq(1 H1_T11): state(alive), packet-loss(0.000%) latency(0.231), jitter(0.029), mos(4.404),
bandwidth-up(999999), bandwidth-dw(999997), bandwidth-bi(1999996) sla_map=0x1
Seq(2 H1_T22): state(alive), packet-loss(0.000%) latency(0.193), jitter(0.010), mos(4.404),
bandwidth-up(999994), bandwidth-dw(999997), bandwidth-bi(1999991) sla_map=0x1
Seq(3 H1_T33): state(alive), packet-loss(0.000%) latency(0.144), jitter(0.007), mos(4.404),
bandwidth-up(999999), bandwidth-dw(999997), bandwidth-bi(1999996) sla_map=0x1
```

<!-- page 1539 -->
**SD-WAN configuration and health check status on Spoke 2:**

```
config system sdwan
    set status enable
    config zone
        edit "virtual-wan-link"
        next
        edit "overlay"
            set advpn-select enable
            set advpn-health-check "HUB"
        next
    end
    config members
        edit 1
            set interface "H1_T11"
            set zone "overlay"
            set cost 100
            set transport-group 1
        next
        edit 2
            set interface "H1_T22"
            set zone "overlay"
            set transport-group 1
        next
        edit 3
            set interface "H1_T33"
            set zone "overlay"
            set transport-group 2
        next
    end
    config health-check
        edit "HUB"
            set server "172.31.100.100"
            set members 3 1 2
            config sla
                edit 1
                    set link-cost-factor latency
                    set latency-threshold 100
                next
            end
        next
    end
end
# diagnose sys sdwan health-check
Health Check(HUB):
Seq(3 H1_T33): state(alive), packet-loss(0.000%) latency(0.124), jitter(0.009), mos(4.404),
bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997) sla_map=0x1
Seq(1 H1_T11): state(alive), packet-loss(0.000%) latency(0.216), jitter(0.043), mos(4.404),
bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997) sla_map=0x1
Seq(2 H1_T22): state(alive), packet-loss(0.000%) latency(0.184), jitter(0.012), mos(4.404),
bandwidth-up(999994), bandwidth-dw(999998), bandwidth-bi(1999992) sla_map=0x1
```

<!-- page 1540 -->
### Scenario 1: Traffic matching SD-WAN rule 1

In this scenario, PC1 connected to Spoke 1 initiates an ICMP ping destined for PC1 connected to Spoke 2. Therefore, this user traffic matches SD-WAN rule 1 and triggers shortcut path selection and establishment.

The Path Manager of Spoke 1 calculates the best shortcut path by comparing transport group, link quality (for SLA mode), link cost, and member configuration order between Spoke 1 and Spoke 2.

For an SLA mode service, the following algorithm is used to consider endpoints of the best shortcut path:

**1.** Overlays with the same transport group **2.** In-SLA overlays **3.** Lowest link-cost overlays **4.** Member configuration order as a final tiebreaker

Based on this algorithm, the Path Manager on Spoke 1 selects Spoke 1 H1_T11 because it is first in the priority-members order for SD-WAN rule 1, it has the lowest link cost, and it is within SLA. Likewise, the Path Manager on Spoke 1 selects Spoke 2 H1_T22 since it has the lowest link cost compared to Spoke 2 H1_T11 (which has a cost of 100), it is within SLA, and has the same transport group as Spoke 1 H1_T11. Therefore, the Path Manager of Spoke 1 calculates the best shortcut path as Spoke 1 H1_T11 to Spoke 2 H1_T22.

The Path Manager will advise IKE to establish the best shortcut and add it to SD-WAN rule 1 as follows:

```
Branch1_FGT# diagnose sys sdwan service4
 Service(1): Address Mode(IPV4) flags=0x4200 use-shortcut-sla use-shortcut
  Tie break: cfg
  Shortcut priority: 1
   Gen(11), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(sla), sla-compare-order
   Member sub interface(4):
     2: seq_num(1), interface(H1_T11):
        1: H1_T11_0(71)
   Members(4):
     1: Seq_num(1 H1_T11_0 overlay), alive, sla(0x1), gid(0), cfg_order(0), local cost(0),
selected
             2: Seq_num(1 H1_T11 overlay), alive, sla(0x1), gid(0), cfg_order(0), local cost(0),
selected
     3: Seq_num(2 H1_T22 overlay), alive, sla(0x1), gid(0), cfg_order(1), local cost(0), selected
     4: Seq_num(3 H1_T33 overlay), alive, sla(0x1), gid(0), cfg_order(2), local cost(0), selected
   Src address(2):
         172.31.0.0-172.31.255.255
         10.0.3.0-10.0.3.255
   Dst address(2):
         172.31.0.0-172.31.255.255
         10.0.4.0-10.0.4.255 …
```

<!-- page 1541 -->
Since shortcut-priority is enabled, we observe that the shortcut is formed over the selected overlay path and prioritized over the parent overlay.

From the diagnostic command on Spoke 1, we observe the selected shortcut path in **bold**. (Note that the remote IP matches Spoke 2 H1_T22 in the corresponding table above.)

```
Branch1_FGT# diagnose sys sdwan advpn-session
 Session head(Branch2_FGT-0-overlay:1)
 (1) Service ID(1), last access(7809088), remote health check info(3) Selected path: local(H1_T11,
port1) gw: 172.31.3.1 remote IP: 172.31.3.105(172.31.81.2)
 Remote information:
 1: latency: 0.176267 jitter: 0.005733 pktloss: 0.000000 mos: 4.404302 sla: 0x1 cost: 0 transport_
group: 1 bandwidth up: 999994 down: 999997 bidirection: 1999991
 ipv4: 172.31.3.105(172.31.81.2) ipv6 2000:172:31:3::105(::)
 2: latency: 0.119133 jitter: 0.004800 pktloss: 0.000000 mos: 4.404331 sla: 0x1 cost: 0 transport_
group: 2 bandwidth up: 999999 down: 999997 bidirection: 1999996
 ipv4: 172.31.4.101(172.31.82.2) ipv6 1410:4b02::f088:93ee:7f00:0(c010:4b02::788a:93ee:7f00:0)
 3: latency: 0.182400 jitter: 0.008800 pktloss: 0.000000 mos: 4.404295 sla: 0x1 cost: 100
transport_group: 1 bandwidth up: 999999 down: 999997 bidirection: 1999996
 ipv4: 172.31.3.101(172.31.80.2) ipv6 2000:172:31:3::101(d88a:93ee:7f00:0:d88a:93ee:7f00:0)
```

From the diagnostic command on Spoke 2, we observe the selected shortcut in **bold**:

```
Branch2_FGT# diagnose sys sdwan health-check
 Health Check(HUB):
 Seq(3 H1_T33): state(alive), packet-loss(0.000%) latency(0.122), jitter(0.004), mos(4.404),
bandwidth-up(999999), bandwidth-dw(999997), bandwidth-bi(1999996) sla_map=0x1
 Seq(1 H1_T11): state(alive), packet-loss(0.000%) latency(0.186), jitter(0.011), mos(4.404),
bandwidth-up(999999), bandwidth-dw(999997), bandwidth-bi(1999996) sla_map=0x1
 Seq(2 H1_T22): state(alive), packet-loss(0.000%) latency(0.180), jitter(0.005), mos(4.404),
bandwidth-up(999994), bandwidth-dw(999997), bandwidth-bi(1999991) sla_map=0x1
 Seq(2 H1_T22_0): state(alive), packet-loss(0.000%) latency(0.265), jitter(0.011), mos(4.404),
bandwidth-up(999999), bandwidth-dw(999999), bandwidth-bi(1999998) sla_map=0x1
```

### Scenario 2: Traffic matching SD-WAN rule 2

In this scenario, PC1 connected to Spoke 1 initiates an ICMP ping destined for PC2 connected to Spoke 2. Therefore, this user traffic matches SD-WAN rule 2, and traffic will go through shortcut H1_T11_0 of Spoke 1 previously established in Scenario 1 above.

The local spoke sends a shortcut-query to the remote spoke to trigger a shortcut after ADVPN 2.0 path management makes a path decision with updated remote spoke WAN link information, which is received periodically (5 seconds) on the established shortcuts.

<!-- page 1542 -->

For an SLA mode service, the following algorithm is followed for considering endpoints of the best shortcut path:

**1.** Overlays with the same transport group **2.** In-SLA overlays **3.** Lowest link-cost overlays **4.** Member configuration order as a final tiebreaker

Based on this algorithm, the Path Manager on Spoke 1 selects Spoke 1 H1_T22 because it is the first in the priority-members order for SD-WAN rule 2, it has the lowest link cost, and it is within SLA. Likewise, the Path Manager on Spoke 1 selects Spoke 2 H1_T22 since it has the lowest link cost compared to Spoke 2 H1_T11 (which has a cost of 100), it is within SLA, and has the same transport group as Spoke 1 H1_T11. Therefore, the Path Manager of Spoke 1 calculates the best shortcut path as Spoke 1 H1_T22 to Spoke 2 H1_T22.

The Path Manager will advise IKE to establish the best shortcut and add it to SD-WAN rule 2 as follows:

```
Branch1_FGT# diagnose sys sdwan service4
…
Service(2): Address Mode(IPV4) flags=0x4200 use-shortcut-sla use-shortcut
 Tie break: cfg
 Shortcut priority: 1
  Gen(12), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(sla), sla-compare-order
  Member sub interface(5):
    3: seq_num(2), interface(H1_T22):
       1: H1_T22_0(72)
    4: seq_num(1), interface(H1_T11):
       1: H1_T11_0(71)
  Members(5):
    1: Seq_num(2 H1_T22_0 overlay), alive, sla(0x1), gid(0), cfg_order(0), local cost(0), selected
    2: Seq_num(1 H1_T11_0 overlay), alive, sla(0x1), gid(0), cfg_order(1), local cost(0),
selected, last_used=2023-12-05 14:34:07
    3: Seq_num(2 H1_T22 overlay), alive, sla(0x1), gid(0), cfg_order(0), local cost(0), selected
    4: Seq_num(1 H1_T11 overlay), alive, sla(0x1), gid(0), cfg_order(1), local cost(0), selected
    5: Seq_num(3 H1_T33 overlay), alive, sla(0x1), gid(0), cfg_order(2), local cost(0), selected
  Src address(2):
        172.31.0.0-172.31.255.255
        10.0.3.0-10.0.3.255
  Dst address(2):
        172.31.0.0-172.31.255.255
        10.0.40.0-10.0.40.255
…
```

The newly selected shortcut is prioritized over the previously selected shortcut as seen in the **bolded** output above.

From the diagnostic command on Spoke 1, we observe the selected shortcut path in **bold**. (Note that the remote IP matches Spoke 2 H1_T22 in the corresponding table above.)

```
Branch1_FGT# diagnose sys sdwan advpn-session
Session head(Branch2_FGT-0-overlay:2)
(1) Service ID(1), last access(8024725), remote health check info(3)
Selected path: local(H1_T11, port1) gw: 172.31.3.1
                                                   remote IP: 172.31.3.105(172.31.81.2)
Remote information:
1: latency: 0.118267 jitter: 0.004633 pktloss: 0.000000 mos: 4.404331 sla: 0x1 cost: 0 transport_
group: 2 bandwidth up: 999999 down: 999997 bidirection: 1999996
ipv4: 172.31.4.101(172.31.82.2) ipv6 180:adfb::d88a:93ee:7f00:0(d88a:93ee:7f00:0:d88a:93ee:7f00:0)
2: latency: 0.176067 jitter: 0.006567 pktloss: 0.000000 mos: 4.404301 sla: 0x1 cost: 0 transport_
group: 1 bandwidth up: 999994 down: 999997 bidirection: 1999991
ipv4: 172.31.3.105(172.31.81.2) ipv6 2000:172:31:3::105(::)
3: latency: 0.170333 jitter: 0.008133 pktloss: 0.000000 mos: 4.404302 sla: 0x1 cost: 100
transport_group: 1 bandwidth up: 999999 down: 999997 bidirection: 1999996
ipv4: 172.31.3.101(172.31.80.2) ipv6 2000:172:31:3::101(c010:4b02::788a:93ee:7f00:0)
(1) Service ID(2), last access(8024725), remote health check info(3)
Selected path: local(H1_T22, port2) gw: 172.31.3.5
                                                   remote IP: 172.31.3.105(172.31.81.2)
Remote information:
1: latency: 0.118267 jitter: 0.004633 pktloss: 0.000000 mos: 4.404331 sla: 0x1 cost: 0 transport_
group: 2 bandwidth up: 999999 down: 999997 bidirection: 1999996
ipv4: 172.31.4.101(172.31.82.2) ipv6 180:adfb::d88a:93ee:7f00:0(d88a:93ee:7f00:0:d88a:93ee:7f00:0)
2: latency: 0.176067 jitter: 0.006567 pktloss: 0.000000 mos: 4.404301 sla: 0x1 cost: 0 transport_
group: 1 bandwidth up: 999994 down: 999997 bidirection: 1999991
ipv4: 172.31.3.105(172.31.81.2) ipv6 2000:172:31:3::105(::)
3: latency: 0.170333 jitter: 0.008133 pktloss: 0.000000 mos: 4.404302 sla: 0x1 cost: 100
transport_group: 1 bandwidth up: 999999 down: 999997 bidirection: 1999996
ipv4: 172.31.3.101(172.31.80.2) ipv6 2000:172:31:3::101(c010:4b02::788a:93ee:7f00:0)
…
```

<!-- page 1543 -->
From the diagnostic command on Spoke 2, we observe the selected shortcut in **bold**:

```
Branch2_FGT# diagnose sys sdwan health-check
Health Check(HUB):
Seq(3 H1_T33): state(alive), packet-loss(0.000%) latency(0.118), jitter(0.005), mos(4.404),
bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997) sla_map=0x1
Seq(1 H1_T11): state(alive), packet-loss(0.000%) latency(0.171), jitter(0.005), mos(4.404),
bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997) sla_map=0x1
Seq(2 H1_T22): state(alive), packet-loss(0.000%) latency(0.175), jitter(0.006), mos(4.404),
bandwidth-up(999994), bandwidth-dw(999998), bandwidth-bi(1999992) sla_map=0x1
Seq(2 H1_T22_0): state(alive), packet-loss(0.000%) latency(0.240), jitter(0.009), mos(4.404),
bandwidth-up(1000000), bandwidth-dw(1000000), bandwidth-bi(2000000) sla_map=0x1
Seq(2 H1_T22_1): state(alive), packet-loss(0.000%) latency(0.259), jitter(0.019), mos(4.404),
bandwidth-up(1000000), bandwidth-dw(1000000), bandwidth-bi(2000000) sla_map=0x1
```

### Scenario 3: Traffic matching SD-WAN rule 3

In this scenario, PC1 connected to Spoke 1 initiates an ICMP ping destined for PC3 connected to Spoke 2. Therefore, this user traffic matches SD-WAN rule 3, and traffic will go through shortcut H1_T11_0 of Spoke 1 previously established in Scenario 1 above.

The local spoke sends a shortcut-query to the remote spoke to trigger a shortcut after ADVPN 2.0 path management makes a path decision with updated remote spoke WAN link information, which is received periodically (5 seconds) on the established shortcuts.

For a best quality mode service, the following algorithm is followed for considering endpoints of the best shortcut path:

**1.** Overlays with the same transport group **2.** Best quality overlays (link cost factor of packet loss, in this scenario)

<!-- page 1544 -->

**3.** Member configuration order as a final tiebreaker

Based on this algorithm, the Path Manager on Spoke 1 selects Spoke 1 H1_T33 because it is the first in the priority-members order for SD-WAN rule 3, and it has the best quality link. Likewise, the Path Manager on Spoke 1 selects Spoke 2 H1_T33 since it has the same transport group as Spoke 1 H1_T33. Therefore, the Path Manager of Spoke 1 calculates the best shortcut path as Spoke 1 H1_T33 to Spoke 2 H1_T33.

The Path Manager will advise IKE to establish the best shortcut and add it to SD-WAN rule 3 as follows:

```
Branch1_FGT# diagnose sys sdwan service4
…
Service(3): Address Mode(IPV4) flags=0x4200 use-shortcut-sla use-shortcut
 Tie break: cfg
 Shortcut priority: 3
  Gen(13), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(priority), link-cost-
factor(packet-loss), link-cost-threshold(10), health-check(HUB)
  Member sub interface(6):
    4: seq_num(3), interface(H1_T33):
       1: H1_T33_0(73)
    5: seq_num(1), interface(H1_T11):
       1: H1_T11_0(71)
    6: seq_num(2), interface(H1_T22):
       1: H1_T22_0(72)
  Members(6):
    1: Seq_num(3 H1_T33_0 overlay), alive, packet loss: 0.000%, selected
    2: Seq_num(1 H1_T11_0 overlay), alive, packet loss: 0.000%, selected, last_used=2023-12-05
14:38:02
    3: Seq_num(2 H1_T22_0 overlay), alive, packet loss: 0.000%, selected
    4: Seq_num(3 H1_T33 overlay), alive, packet loss: 0.000%, selected
    5: Seq_num(1 H1_T11 overlay), alive, packet loss: 0.000%, selected
    6: Seq_num(2 H1_T22 overlay), alive, packet loss: 0.000%, selected
  Src address(2):
        172.31.0.0-172.31.255.255
        10.0.3.0-10.0.3.255
  Dst address(2):
        172.31.0.0-172.31.255.255
        10.0.41.0-10.0.41.255
```

From the diagnostic command on Spoke 1, we observe the selected shortcut path in **bold**. (Note that the remote IP matches Spoke 2 H1_T33 in the corresponding table above.)

```
  Branch1_FGT# diagnose sys sdwan advpn-session
  Session head(Branch2_FGT-0-overlay:3)
  (1) Service ID(3), last access(8047297), remote health check info(3)
  Selected path: local(H1_T33, port3) gw: 172.31.4.1
                                                     remote IP: 172.31.4.101(172.31.82.2)
  Remote information:
  1: latency: 0.116600 jitter: 0.004600 pktloss: 0.000000 mos: 4.404332 sla: 0x1 cost: 0 transport_
  group: 2 bandwidth up: 999999 down: 999998 bidirection: 1999997
  ipv4: 172.31.4.101(172.31.82.2) ipv6 180:adfb::d88a:93ee:7f00:0(d88a:93ee:7f00:0:d88a:93ee:7f00:0)
  2: latency: 0.174767 jitter: 0.005533 pktloss: 0.000000 mos: 4.404303 sla: 0x1 cost: 0 transport_
  group: 1 bandwidth up: 999994 down: 999998 bidirection: 1999992
  ipv4: 172.31.3.105(172.31.81.2) ipv6 2000:172:31:3::105(c010:4b02::788a:93ee:7f00:0)
  3: latency: 0.172900 jitter: 0.005167 pktloss: 0.000000 mos: 4.404304 sla: 0x1 cost: 100
transport_group: 1 bandwidth up: 999999 down: 999998 bidirection: 1999997
ipv4: 172.31.3.101(172.31.80.2) ipv6 2000:172:31:3::101(::)
```

<!-- page 1545 -->
From the diagnostic command on Spoke 2, we observe the selected shortcut in **bold**:

```
Branch2_FGT# diagnose sys sdwan
                                 health-check
Health Check(HUB):
Seq(3 H1_T33): state(alive), packet-loss(0.000%) latency(0.116), jitter(0.005), mos(4.404),
bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997) sla_map=0x1
Seq(3 H1_T33_0): state(alive), packet-loss(0.000%) latency(0.113), jitter(0.005), mos(4.404),
bandwidth-up(1000000), bandwidth-dw(1000000), bandwidth-bi(2000000) sla_map=0x1
Seq(1 H1_T11): state(alive), packet-loss(0.000%) latency(0.171), jitter(0.004), mos(4.404),
bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997) sla_map=0x1
Seq(2 H1_T22): state(alive), packet-loss(0.000%) latency(0.174), jitter(0.008), mos(4.404),
bandwidth-up(999994), bandwidth-dw(999998), bandwidth-bi(1999992) sla_map=0x1
Seq(2 H1_T22_0): state(alive), packet-loss(0.000%) latency(0.239), jitter(0.007), mos(4.404),
bandwidth-up(999999), bandwidth-dw(999999), bandwidth-bi(1999998) sla_map=0x1
Seq(2 H1_T22_1): state(alive), packet-loss(0.000%) latency(0.260), jitter(0.014), mos(4.404),
bandwidth-up(1000000), bandwidth-dw(1000000), bandwidth-bi(2000000) sla_map=0x1
```

### Scenario 4: Spoke 2 H1_T22 overlay link out-of-SLA

In this scenario, we place remote Spoke 2 H1_T22 out-of-SLA and observe that this link quality change is sensed by the local spoke through regular WAN link information updates on shortcuts. Because service 1 and 2 are the only rules that have new best shortcut paths when Spoke 2 H1_T22 is out-of-SLA, the local Spoke 1 will directly send shortcut-queries to the remote Spoke 2 to trigger shortcuts for service 1 and 2 after ADVPN 2.0 path management makes path decisions with updated remote spoke WAN link information.

For an SLA mode service, the following algorithm is followed for considering endpoints of the best shortcut path:

**1.** Overlays with the same transport group **2.** In-SLA overlays **3.** Lowest link-cost overlays **4.** Member configuration order as a final tiebreaker

Based on this algorithm, the Path Manager on Spoke 1 still selects these Spoke 1 interfaces:

- SD-WAN Rule 1: H1_T11

- SD-WAN Rule 2: H1_T22

These are the first in the priority-members order for SD-WAN rules 1 and 2, respectively.

Based on the updated WAN link information, the Path Manager on Spoke 1 selects these Spoke 2 interfaces because they are the only remaining in-SLA VPN overlays over Internet links (transport group 1):

- SD-WAN Rule 1: H1_T11

- SD-WAN Rule 2: H1_T11

Therefore, the Path Manager of Spoke 1 calculates the best shortcut paths as follows:

- SD-WAN Rule 1: Spoke 1 H1_T11 to Spoke 2 H1_T11

- SD-WAN Rule 2: Spoke 1 H1_T22 to Spoke 2 H1_T11

<!-- page 1546 -->

The Path Manager will advise IKE to establish the best shortcuts and add them to SD-WAN rules 1 and 2 as follows:

- For SD-WAN Rule 1, H1_T11_1 is the new best shortcut.

- For SD-WAN Rule 2, H1_T22_1 is the new best shortcut.

```
# diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x4200 use-shortcut-sla use-shortcut
 Tie break: cfg
 Shortcut priority: 1
  Gen(17), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(sla), sla-compare-order
  Member sub interface(8):
    6: seq_num(1), interface(H1_T11):
       1: H1_T11_0(74)
       2: H1_T11_1(75)
    7: seq_num(2), interface(H1_T22):
       1: H1_T22_0(72)
       2: H1_T22_1(76)
    8: seq_num(3), interface(H1_T33):
       1: H1_T33_0(73)
  Members(8):
    1: Seq_num(1 H1_T11_0 overlay), alive, sla(0x1), gid(0), cfg_order(0), local cost(0), selected
    2: Seq_num(1 H1_T11_1 overlay), alive, sla(0x1), gid(0), cfg_order(0), local cost(0), selected
    3: Seq_num(2 H1_T22_0 overlay), alive, sla(0x1), gid(0), cfg_order(1), local cost(0), selected
    4: Seq_num(2 H1_T22_1 overlay), alive, sla(0x1), gid(0), cfg_order(1), local cost(0), selected
    5: Seq_num(3 H1_T33_0 overlay), alive, sla(0x1), gid(0), cfg_order(2), local cost(0), selected
    6: Seq_num(1 H1_T11 overlay), alive, sla(0x1), gid(0), cfg_order(0), local cost(0), selected
    7: Seq_num(2 H1_T22 overlay), alive, sla(0x1), gid(0), cfg_order(1), local cost(0), selected
    8: Seq_num(3 H1_T33 overlay), alive, sla(0x1), gid(0), cfg_order(2), local cost(0), selected
  Src address(2):
        172.31.0.0-172.31.255.255
        10.0.3.0-10.0.3.255
  Dst address(2):
        172.31.0.0-172.31.255.255
        10.0.4.0-10.0.4.255
Service(2): Address Mode(IPV4) flags=0x4200 use-shortcut-sla use-shortcut
 Tie break: cfg
 Shortcut priority: 1
  Gen(17), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(sla), sla-compare-order
  Member sub interface(8):
    6: seq_num(2), interface(H1_T22):
       1: H1_T22_0(72)
       2: H1_T22_1(76)
    7: seq_num(1), interface(H1_T11):
       1: H1_T11_0(74)
       2: H1_T11_1(75)
    8: seq_num(3), interface(H1_T33):
       1: H1_T33_0(73)
  Members(8):
    1: Seq_num(2 H1_T22_0 overlay), alive, sla(0x1), gid(0), cfg_order(0), local cost(0), selected
    2: Seq_num(2 H1_T22_1 overlay), alive, sla(0x1), gid(0), cfg_order(0), local cost(0), selected
    3: Seq_num(1 H1_T11_1 overlay), alive, sla(0x1), gid(0), cfg_order(1), local cost(0), selected
    4: Seq_num(1 H1_T11_0 overlay), alive, sla(0x1), gid(0), cfg_order(1), local cost(0), selected
    5: Seq_num(3 H1_T33_0 overlay), alive, sla(0x1), gid(0), cfg_order(2), local cost(0), selected
    6: Seq_num(2 H1_T22 overlay), alive, sla(0x1), gid(0), cfg_order(0), local cost(0), selected
    7: Seq_num(1 H1_T11 overlay), alive, sla(0x1), gid(0), cfg_order(1), local cost(0), selected
    8: Seq_num(3 H1_T33 overlay), alive, sla(0x1), gid(0), cfg_order(2), local cost(0), selected
  Src address(2):
        172.31.0.0-172.31.255.255
        10.0.3.0-10.0.3.255
  Dst address(2):
        172.31.0.0-172.31.255.255
        10.0.40.0-10.0.40.255
…
```

<!-- page 1547 -->
From the diagnostic command on Spoke 1, we observe the newly selected shortcut paths in **bold**. (Note that the remote IP 172.31.80.2 matches Spoke 2 H1_T11, which is the VPN overlay over the Internet link with cost 100 in the corresponding table above.)

```
# diagnose sys sdwan advpn-session
Session head(Branch2_FGT-0-overlay:3)
(1) Service ID(1), last access(8293060), remote health check info(3)
Selected path: local(H1_T11, port1) gw: 172.31.3.1
                                                   remote IP: 172.31.3.101(172.31.80.2)
Remote information:
1: latency: 0.119500 jitter: 0.006067 pktloss: 0.000000 mos: 4.404329 sla: 0x1 cost: 0 transport_
group: 2 bandwidth up: 999999 down: 999997 bidirection: 1999996
ipv4: 172.31.4.101(172.31.82.2) ipv6 180:adfb::d88a:93ee:7f00:0(d88a:93ee:7f00:0:d88a:93ee:7f00:0)
2: latency: 250.170761 jitter: 0.011500 pktloss: 0.000000 mos: 3.992655 sla: 0x0 cost: 0
transport_group: 1 bandwidth up: 999994 down: 999997 bidirection: 1999991
ipv4: 172.31.3.105(172.31.81.2) ipv6 2000:172:31:3::105(c010:4b02::788a:93ee:7f00:0)
3: latency: 0.182200 jitter: 0.012000 pktloss: 0.000000 mos: 4.404292 sla: 0x1 cost: 100
transport_group: 1 bandwidth up: 999999 down: 999997 bidirection: 1999996
ipv4: 172.31.3.101(172.31.80.2) ipv6 2000:172:31:3::101(::)
(1) Service ID(2), last access(8293060), remote health check info(3)
Selected path: local(H1_T22, port2) gw: 172.31.3.5
                                                   remote IP: 172.31.3.101(172.31.80.2)
Remote information:
1: latency: 0.119500 jitter: 0.006067 pktloss: 0.000000 mos: 4.404329 sla: 0x1 cost: 0 transport_
group: 2 bandwidth up: 999999 down: 999997 bidirection: 1999996
ipv4: 172.31.4.101(172.31.82.2) ipv6 180:adfb::d88a:93ee:7f00:0(d88a:93ee:7f00:0:d88a:93ee:7f00:0)
2: latency: 250.170761 jitter: 0.011500 pktloss: 0.000000 mos: 3.992655 sla: 0x0 cost: 0
transport_group: 1 bandwidth up: 999994 down: 999997 bidirection: 1999991
ipv4: 172.31.3.105(172.31.81.2) ipv6 2000:172:31:3::105(c010:4b02::788a:93ee:7f00:0)
3: latency: 0.182200 jitter: 0.012000 pktloss: 0.000000 mos: 4.404292 sla: 0x1 cost: 100
transport_group: 1 bandwidth up: 999999 down: 999997 bidirection: 1999996
ipv4: 172.31.3.101(172.31.80.2) ipv6 2000:172:31:3::101(::)
```

From the diagnostic command on Spoke 2, we observe the selected shortcuts in **bold**:

```
Branch2_FGT# diagnose sys sdwan
                                 health-check
Health Check(HUB):
Seq(3 H1_T33): state(alive), packet-loss(0.000%) latency(0.120), jitter(0.007), mos(4.404),
bandwidth-up(999999), bandwidth-dw(999997), bandwidth-bi(1999996) sla_map=0x1
Seq(3 H1_T33_0): state(alive), packet-loss(0.000%) latency(0.128), jitter(0.003), mos(4.404),
bandwidth-up(1000000), bandwidth-dw(1000000), bandwidth-bi(2000000) sla_map=0x1
Seq(1 H1_T11): state(alive), packet-loss(0.000%) latency(0.180), jitter(0.008), mos(4.404),
bandwidth-up(999999), bandwidth-dw(999997), bandwidth-bi(1999996) sla_map=0x1
Seq(1 H1_T11_0): state(alive), packet-loss(0.000%) latency(0.259), jitter(0.023), mos(4.404),
bandwidth-up(1000000), bandwidth-dw(1000000), bandwidth-bi(2000000) sla_map=0x1
Seq(1 H1_T11_1): state(alive), packet-loss(0.000%) latency(0.257), jitter(0.014), mos(4.404),
bandwidth-up(1000000), bandwidth-dw(1000000), bandwidth-bi(2000000) sla_map=0x1
Seq(2 H1_T22): state(alive), packet-loss(0.000%) latency(250.169), jitter(0.009), mos(3.993),
bandwidth-up(999994), bandwidth-dw(999997), bandwidth-bi(1999991) sla_map=0x0
Seq(2 H1_T22_1): state(alive), packet-loss(0.000%) latency(0.245), jitter(0.013), mos(4.404),
bandwidth-up(1000000), bandwidth-dw(1000000), bandwidth-bi(2000000) sla_map=0x1
Seq(2 H1_T22_0): state(alive), packet-loss(0.000%) latency(0.223), jitter(0.005), mos(4.404),
bandwidth-up(1000000), bandwidth-dw(1000000), bandwidth-bi(2000000) sla_map=0x1
```

<!-- page 1548 -->
### Scenario 5: Traffic matching SD-WAN rule configured for load balancing

This example relies on the same Network Topology on page 1536 used above, except Spoke 1 has a single SD-WAN rule/service that uses the load balancing strategy with SLA targets. For details, see Load balancing strategy with SLA targets on page 1292.

This section shows the SD-WAN configuration, selected IPsec configuration, and health check status on Spoke 1: on page 1548 and Spoke 2: on page 1550:

**Spoke 1:**

```
config system sdwan
    set status enable
    config zone
        edit "virtual-wan-link"
        next
        edit "overlay"
            set advpn-select enable
            set advpn-health-check "HUB"
        next
    end
    config members
        edit 1
            set interface "H1_T11"
            set zone "overlay"
            set transport-group 1
        next
        edit 2
            set interface "H1_T22"
            set zone "overlay"
            set transport-group 1
        next
        edit 3
            set interface "H1_T33"
            set zone "overlay"
            set transport-group 2
        next
    end
    config health-check
        edit "HUB"
            set server "172.31.100.100"
            set members 1 2 3
            config sla
                edit 1
                    set link-cost-factor latency
                    set latency-threshold 100
                next
            end
        next
    end
    config service
        edit 1
            set name "1"
            set load-balance enable
            set mode sla
            set dst "CORP_LAN"
            set src "CORP_LAN"
            config sla
                edit "HUB"
                    set id 1
                next
            end
            set priority-members 1 2 3
        next
    end
end
config vpn ipsec phase1-interface
    edit "H1_T11"
        ...
        set idle-timeout enable
        set shared-idle-timeout enable
        set idle-timeoutinterval 5
        ...
    next
end
config vpn ipsec phase1-interface
    edit "H1_T22"
        ...
        set idle-timeout enable
        set shared-idle-timeout enable
        set idle-timeoutinterval 5
        ...
    next
end
config vpn ipsec phase1-interface
    edit "H1_T33"
        ...
        set idle-timeout enable
        set shared-idle-timeout enable
        set idle-timeoutinterval 5
        ...
    next
end
# diagnose sys sdwan health-check
Health Check(HUB):
Seq(1 H1_T11): state(alive), packet-loss(0.000%) latency(0.223), jitter(0.018), mos(4.404),
bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997) sla_map=0x1
Seq(2 H1_T22): state(alive), packet-loss(0.000%) latency(0.191), jitter(0.009), mos(4.404),
bandwidth-up(999993), bandwidth-dw(999998), bandwidth-bi(1999991) sla_map=0x1
Seq(3 H1_T33): state(alive), packet-loss(0.000%) latency(0.139), jitter(0.007), mos(4.404),
bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997) sla_map=0x1
```

<!-- page 1550 -->
**Spoke 2:**

```
config system sdwan
    set status enable
    config zone
        edit "virtual-wan-link"
        next
        edit "overlay"
            set advpn-select enable
            set advpn-health-check "HUB"
        next
    end
    config members
        edit 1
            set interface "H1_T11"
            set zone "overlay"
            set transport-group 1
        next
        edit 2
            set interface "H1_T22"
            set zone "overlay"
            set transport-group 1
        next
        edit 3
            set interface "H1_T33"
            set zone "overlay"
            set transport-group 2
        next
    end
    config health-check
        edit "HUB"
            set server "172.31.100.100"
            set members 3 1 2
            config sla
                edit 1
                    set link-cost-factor latency
                    set latency-threshold 100
                next
            end
        next
    end
end
config vpn ipsec phase1-interface
    edit "H1_T11"
        ...
        set idle-timeout enable
        set shared-idle-timeout enable
        set idle-timeoutinterval 5
        ...
    next
end
config vpn ipsec phase1-interface
    edit "H1_T22"
        ...
        set idle-timeout enable
        set shared-idle-timeout enable
        set idle-timeoutinterval 5
        ...
    next
end
config vpn ipsec phase1-interface
    edit "H1_T33"
        ...
        set idle-timeout enable
        set shared-idle-timeout enable
        set idle-timeoutinterval 5
        ...
    next
end
# diagnose sys sdwan health-check
Health Check(HUB):
Seq(3 H1_T33): state(alive), packet-loss(0.000%) latency(0.148), jitter(0.021), mos(4.404),
bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997) sla_map=0x1
Seq(1 H1_T11): state(alive), packet-loss(0.000%) latency(0.183), jitter(0.010), mos(4.404),
bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997) sla_map=0x1
Seq(2 H1_T22): state(alive), packet-loss(0.000%) latency(0.163), jitter(0.005), mos(4.404),
bandwidth-up(999994), bandwidth-dw(999998), bandwidth-bi(1999992) sla_map=0x1
```

<!-- page 1551 -->
In this scenario, PC1 connected to Spoke 1 initiates an ICMP ping destined for PC1 connected to Spoke 2. Therefore, this user traffic matches SD-WAN rule 1 and triggers shortcut path selection and establishment.

On Spoke 1, in the IKE debug (diagnose debug application ike -1), debug messages indicate that multiple direct shortcut-query packets are being sent to Spoke 2:

<!-- page 1552 -->

```
ike :VWL_ADVPN_MSG_T_TRIGGER
ike V=root:0 looking up shortcut by addr 172.31.80.2, resp-name:H1_T11, name H1_T22, peer-addr
172.31.3.101:0
ike V=root:0:H1_T22: send shortcut-query
...
ike :VWL_ADVPN_MSG_T_TRIGGER
ike V=root:0 looking up shortcut by addr 172.31.81.2, resp-name:H1_T22, name H1_T22, peer-addr
172.31.3.105:0
ike V=root:0:H1_T22: send shortcut-query
...
ike :VWL_ADVPN_MSG_T_TRIGGER
ike V=root:0 looking up shortcut by addr 172.31.82.2, resp-name:H1_T33, name H1_T33, peer-addr
172.31.4.101:0
ike V=root:0:H1_T33: send shortcut-query
...
```

From the diagnostic command on Spoke 1, observe that multiple shortcuts are triggered in **bold** based on the ADVPN 2.0 path management calculation where in-SLA overlays within the same transport group were selected.

```
Branch1_FGT# diagnose system sdwan service4
Service(1): Address Mode(IPV4) flags=0x24200 use-shortcut-sla use-shortcut
 Tie break: cfg
 Shortcut priority: 3
  Gen(69), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(sla
                                                                            hash-mode=round-
robin)
  Member sub interface(8):
    1: seq_num(1), interface(H1_T11):
       1: H1_T11_0(103)
       2: H1_T11_1(104)
    2: seq_num(2), interface(H1_T22):
       1: H1_T22_0(105)
       2: H1_T22_1(106)
    3: seq_num(3), interface(H1_T33):
       1: H1_T33_0(100)
  Members(8):
    1: Seq_num(1 H1_T11 overlay), alive, sla(0x1), gid(2), num of pass(1), selected
    2: Seq_num(2 H1_T22 overlay), alive, sla(0x1), gid(2), num of pass(1), selected
    3: Seq_num(3 H1_T33 overlay), alive, sla(0x1), gid(2), num of pass(1), selected
    4: Seq_num(3 H1_T33_0 overlay), alive, sla(0x1), gid(2), num of pass(1), selected
    5: Seq_num(1 H1_T11_0 overlay), alive, sla(0x1), gid(2), num of pass(1), selected
    6: Seq_num(1 H1_T11_1 overlay), alive, sla(0x1), gid(2), num of pass(1), selected
    7: Seq_num(2 H1_T22_0 overlay), alive, sla(0x1), gid(2), num of pass(1), selected
    8: Seq_num(2 H1_T22_1 overlay), alive, sla(0x1), gid(2), num of pass(1), selected
  Src address(1):
        10.0.0.0-10.255.255.255
  Dst address(1):
        10.0.0.0-10.255.255.255
```

From the diagnostic command on Spoke 2, observe the shortcuts in **bold**:

```
Branch2_FGT# diagnose sys sdwan
                                 health-check
 Health Check(HUB):
 Seq(3 H1_T33): state(alive), packet-loss(0.000%) latency(0.120), jitter(0.007), mos(4.404),
bandwidth-up(999999), bandwidth-dw(999997), bandwidth-bi(1999996) sla_map=0x1
 Seq(3 H1_T33_0): state(alive), packet-loss(0.000%) latency(0.128), jitter(0.003), mos(4.404),
bandwidth-up(1000000), bandwidth-dw(1000000), bandwidth-bi(2000000) sla_map=0x1
 Seq(1 H1_T11): state(alive), packet-loss(0.000%) latency(0.180), jitter(0.008), mos(4.404),
bandwidth-up(999999), bandwidth-dw(999997), bandwidth-bi(1999996) sla_map=0x1
 Seq(1 H1_T11_0): state(alive), packet-loss(0.000%) latency(0.259), jitter(0.023), mos(4.404),
bandwidth-up(1000000), bandwidth-dw(1000000), bandwidth-bi(2000000) sla_map=0x1
 Seq(1 H1_T11_1): state(alive), packet-loss(0.000%) latency(0.257), jitter(0.014), mos(4.404),
bandwidth-up(1000000), bandwidth-dw(1000000), bandwidth-bi(2000000) sla_map=0x1
 Seq(2 H1_T22): state(alive), packet-loss(0.000%) latency(250.169), jitter(0.009), mos(3.993),
bandwidth-up(999994), bandwidth-dw(999997), bandwidth-bi(1999991) sla_map=0x0
 Seq(2 H1_T22_1): state(alive), packet-loss(0.000%) latency(0.245), jitter(0.013), mos(4.404),
bandwidth-up(1000000), bandwidth-dw(1000000), bandwidth-bi(2000000) sla_map=0x1
 Seq(2 H1_T22_0): state(alive), packet-loss(0.000%) latency(0.223), jitter(0.005), mos(4.404),
bandwidth-up(1000000), bandwidth-dw(1000000), bandwidth-bi(2000000) sla_map=0x1
```

<!-- page 1553 -->
At this point, PC1 connected to Spoke 1 initiated multiple ICMP pings destined for PC1 connected to Spoke 2. The packet capture diagnostic command on Spoke 1 demonstrates that these ICMP pings have been load balanced over all shortcuts:

```
Branch1_FGT# diagnose sniffer packet any 'host 10.0.4.2' 4
interfaces=[any]
filters=[host 10.0.4.2]
3.481994 port4 in 10.0.3.2 -> 10.0.4.2: icmp: echo request
3.482103 H1_T11_1 out 10.0.3.2 -> 10.0.4.2: icmp: echo request
3.482799 H1_T11_1 in 10.0.4.2 -> 10.0.3.2: icmp: echo reply
3.482928 port4 out 10.0.4.2 -> 10.0.3.2: icmp: echo reply
4.614480 port4 in 10.0.3.2 -> 10.0.4.2: icmp: echo request
4.614580 H1_T33_0 out 10.0.3.2 -> 10.0.4.2: icmp: echo request
4.615122 H1_T33_0 in 10.0.4.2 -> 10.0.3.2: icmp: echo reply
4.615152 port4 out 10.0.4.2 -> 10.0.3.2: icmp: echo reply
5.286394 port4 in 10.0.3.2 -> 10.0.4.2: icmp: echo request
5.286497 H1_T22_0 out 10.0.3.2 -> 10.0.4.2: icmp: echo request
5.287129 H1_T22_0 in 10.0.4.2 -> 10.0.3.2: icmp: echo reply
5.287155 port4 out 10.0.4.2 -> 10.0.3.2: icmp: echo reply
6.079759 port4 in 10.0.3.2 -> 10.0.4.2: icmp: echo request
6.079883 H1_T22_1 out 10.0.3.2 -> 10.0.4.2: icmp: echo request
6.080496 H1_T22_1 in 10.0.4.2 -> 10.0.3.2: icmp: echo reply
6.080537 port4 out 10.0.4.2 -> 10.0.3.2: icmp: echo reply
7.983357 port4 in 10.0.3.2 -> 10.0.4.2: icmp: echo request
7.983447 H1_T11_0 out 10.0.3.2 -> 10.0.4.2: icmp: echo request
7.984078 H1_T11_0 in 10.0.4.2 -> 10.0.3.2: icmp: echo reply
7.984120 port4 out 10.0.4.2 -> 10.0.3.2: icmp: echo reply
```

Without user traffic traversing the shortcut during the idle interval time, from the diagnostic command on Spoke 1, observe that all shortcuts have been removed:

Shared idle timeout keeps all tunnels up if any tunnel is passing traffic. Without shared idle timeout, tunnels are torn down individually when no traffic is observed on the specific tunnel and rebuilt at the start of the next cycle if a single tunnel remains active.

<!-- page 1554 -->

```
Branch1_FGT# diagnose system sdwan service4
Service(1): Address Mode(IPV4) flags=0x24200 use-shortcut-sla use-shortcut
 Tie break: cfg
 Shortcut priority: 3
  Gen(16), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(sla
                                                                            hash-mode=round-
robin)
  Members(3):
    1: Seq_num(1 H1_T11 overlay), alive, sla(0x1), gid(2), num of pass(1), selected
    2: Seq_num(2 H1_T22 overlay), alive, sla(0x1), gid(2), num of pass(1), selected
    3: Seq_num(3 H1_T33 overlay), alive, sla(0x1), gid(2), num of pass(1), selected
  Src address(1):
        10.0.0.0-10.255.255.255
  Dst address(1):
        10.0.0.0-10.255.255.255
```

### Example SD-WAN overlay placeholders using ADVPN 2.0

In a typical hub and spoke SD-WAN configuration, the hub uses the same underlay transports as the spokes. However, in unique circumstances, spokes may use different transports than the hub. For example, spokes may have direct MPLS connections that are not connected to the hub. Hubs are not necessarily connected to all the same underlay transports as spokes. In these instances, ADVPN 2.0 can use overlay placeholders to trigger shortcuts between spokes over transports to which hubs are not connected. Once the regular shortcut and placeholder shortcuts are established, SD-WAN will steer traffic based on the service rule, such as which link has the best quality.

In this SD-WAN example, the Hub, Spoke-1, and Spoke-2 all have broadband WAN connections. However, Spoke-1 and Spoke-2 have an additional MPLS connection between them. With ADVPN 2.0 enabled, Spoke-1 and Spoke-2 have regular parent tunnels (H1_T11) to the Hub. Spoke-1 and Spoke-2 also have placeholder parent tunnels configured (Placeholder_MPLS_1), where `auto-discovery-dialup-placeholder` is enabled and `remote-gateway` isn't statically specified. As a placeholder tunnel, no connection is established between the spoke and the hub. Instead, the tunnel interface is utilized in the SD-WAN configurations as if it were a regular overlay because shortcuts can be established between spokes in a placeholder overlay.

Traffic is sent from PC-1 to PC-2. This traffic matches an SD-WAN rule that include two interfaces: a VPN tunnel to the Hub, and a placeholder tunnel. As only the first tunnel is alive, the first bit of traffic goes through this tunnel to the Hub and triggers `SHORTCUT_QUERY/SHORTCUT_REPLY` exchange with the Hub. When Spoke-1 receives `SHORTCUT_REPLY` message, which includes WAN and SD-WAN information about Spoke-2's eligible shortcut interfaces, Spoke-1 calculates and creates the shortcut between regular parent tunnels and triggers a shortcut between the placeholder parent tunnels too.

As the `SHORTCUT_REPLY` from the Hub contains additional information for a second WAN interface on Spoke-2, a `SHORTCUT_QUERY` is triggered on Spoke-1 to see if another shortcut can be established. This `SHORTCUT_QUERY` utilizes the H1_T11 tunnel to facilitate the `SHORTCUT_QUERY/SHORTCUT_REPLY` exchange with the Hub.

Health-checks, which are automatically running on the regular shortcut and the placeholder shortcut, help decide which interface to use for forwarding the remaining traffic.

<!-- page 1555 -->

**Settings on the spoke relevant to the example:**

```
config vpn ipsec phase1-interface
    edit <placeholder_phase1_interface_name>
        set type dynamic
        ...
        set net-device enable
        ...
        set auto-discovery-dialup-placeholder enable
    next
end
```

**To enable overlay placeholder tunnels on Spoke-1 and Spoke-2:**

**1.** Configure key components on Spoke-1: **a.** Configure a parent tunnel and a placeholder tunnel: Tunnel H1_T11 is the parent tunnel, and tunnel Placeholder_MPLS_1 is the placeholder tunnel:

```
config vpn ipsec phase1-interface
    edit "H1_T11"
        set interface "port1"
        set ike-version 2
        set keylife 28800
        set peertype any
        set net-device enable
        set exchange-ip-addr4 172.31.0.65
        set proposal aes256gcm-prfsha384
        set add-route disable
        set dpd on-idle
        set idle-timeout enable
        set idle-timeoutinterval 5
        set auto-discovery-receiver enable
        set encapsulation vpn-id-ipip
        set network-overlay enable
        set network-id 11
        set transport udp
        set remote-gw 172.31.1.1
        set psksecret ENC
fRkYaHGx3MoAASxMsHoJSObbOfphOmBntEpKhZAY8/9OjjqJxbmTehe4Z7LOGTvjFRXTULiPBkfPupnr0JtBo0KJb0
IoUfJ8zWU3mJttCyfHNaDBXG/t5d0D93iu3ZlRoSs1EBRD7KX5fO1QnSHm0maXTJZzrKLWVSaRztdOF246z/RbEXFz
lm4+64ccLHG/3X/Ha1lmMjY3dkVA
        set dpd-retryinterval 5
    next
    edit "Placeholder_MPLS_1"
        set type dynamic
        set interface "port3"
        set ike-version 2
        set keylife 28800
        set peertype any
        set net-device enable
        set exchange-ip-addr4 172.31.0.65
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set add-route disable
        set dpd on-idle
        set idle-timeout enable
        set idle-timeoutinterval 5
        set auto-discovery-receiver enable
        set auto-discovery-dialup-placeholder enable
        set encapsulation vpn-id-ipip
        set network-overlay enable
        set network-id 250
        set transport udp
        set psksecret ENC
e3XlBFTNA+fk4Kn7NMLfzJLgU0Pk6ssX9oJ7VSA2Q371x+oqIRSomFhRyZiErb1j07FmGT/lPUFHAB2BJG7vhNIh0S
SjEqThai8rIKWqHsIpjHwUAM0/maBzH1iTXZAyjEX0vFiu65QSLAoQzfgXkfX16P82Q1gjIim/GX4phzA+cIYJnfeg
bqXylFg4fxkqCrYFGFlmMjY3dkVA
        set dpd-retryinterval 60
    next
end
```

<!-- page 1556 -->
**b.** Configure SD-WAN: Enable ADVPN 2.0 and health-checks for the overlay. Configure the SD-WAN members and their transport groups.

```
config system sdwan
    set status enable
    config zone
        edit "overlay"
            set advpn-select enable
            set advpn-health-check "HUB"
        next
    end
    config members
        edit 4
            set interface "H1_T11"
            set zone "overlay"
            set source 172.31.0.65
            set priority 10
            set transport-group 1
        next
        edit 13
            set interface "Placeholder_MPLS_1"
            set zone "overlay"
            set source 172.31.0.65
            set priority 10
            set transport-group 2
        next
    end
    config health-check
        edit "HUB"
            set server "172.31.100.100"
            set members 4 13
            config sla
                edit 1
                    set link-cost-factor latency
                    set latency-threshold 100
                next
            end
        next
    end
    config service
        edit 1
            set name "1"
            set mode sla
            set dst "spoke-2_LAN-1"
            set src "spoke-1_LAN-1"
            config sla
                edit "HUB"
                    set id 1
                next
            end
            set priority-members 4 13
        next
    end
end
```

<!-- page 1557 -->
**2.** Configure key components on Spoke-2: **a.** Configure a parent tunnel and a placeholder tunnel: Tunnel H1_T11 is the parent tunnel, and tunnel Placeholder_MPLS_1 is the placeholder tunnel:

<!-- page 1558 -->

```
   config vpn ipsec phase1-interface
   edit "H1_T11"
        set interface "port1"
        set ike-version 2
        set keylife 28800
        set peertype any
        set net-device enable
        set exchange-ip-addr4 172.31.0.66
        set proposal aes256gcm-prfsha384
        set add-route disable
        set dpd on-idle
        set idle-timeout enable
        set idle-timeoutinterval 5
        set auto-discovery-receiver enable
        set encapsulation vpn-id-ipip
        set network-overlay enable
        set network-id 11
        set transport udp
        set remote-gw 172.31.1.1
        set psksecret ENC
7tP6FktH3z3nIpiGoANS/PbxfMOeLf0KCp65MbG2/yBmeAZz0XXcF9XMbnfBtaWhZhoTnGx086ST1aRmLDxCfVu/BM
6S+j1XOUSxSZb6xgwRoaQsFTFaXq/8PYjUzJK7SdPZiJDsCrGaslMR/mTLzFTasA4y9YGteJM+tELW5K0C6Ntrwlq8
UnAtrdFMGN/3BrLNyllmMjY3dkVA
        set dpd-retryinterval 5
    next
    edit "Placeholder_MPLS_1"
        set type dynamic
        set interface "port3"
        set ike-version 2
        set keylife 28800
        set peertype any
        set net-device enable
        set exchange-ip-addr4 172.31.0.66
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set add-route disable
        set dpd on-idle
        set idle-timeout enable
        set idle-timeoutinterval 5
        set auto-discovery-receiver enable
        set auto-discovery-dialup-placeholder enable
        set encapsulation vpn-id-ipip
        set network-overlay enable
        set network-id 250
        set transport udp
        set psksecret ENC
Un++iggqXo1wU8fAArjS9JY5rsAcd8+Xw3WR7MtRVLU0BpXT56bAwrP6wQ4gpMt32ABTQ/mAddlq1Mq5LxCV0X+lYa
xj2vVIulTb1n71Wn1WeTbDXjiTzDbrMnp4fM9+1uBKwy+RJ+u782IpI9WRhCWE/H4LNgZhYzUmyluTCouNoBpJyzdJ
rekAXOtSvxLJfju/7FlmMjY3dkVA
        set dpd-retryinterval 60
    next
end
```

<!-- page 1559 -->
**b.** Configure SD-WAN: Enable ADVPN 2.0 and health-checks for the overlay. Configure the SD-WAN members and their transport groups. The internet overlay (H1_T11) is added to transport group 1, and the MPLS overlay (Placeholder_MPLS_1) is added to transport group 2.

```
config system sdwan
    set status enable
    config zone
        edit "overlay"
            set advpn-select enable
            set advpn-health-check "HUB"
        next
    end
    config members
        edit 4
            set interface "H1_T11"
            set zone "overlay"
            set source 172.31.0.66
            set priority 10
            set transport-group 1
        next
        edit 13
            set interface "Placeholder_MPLS_1"
            set zone "overlay"
            set source 172.31.0.66
            set priority 10
            set transport-group 2
        next
    end
    config health-check
        edit "HUB"
            set server "172.31.100.100"
            set members 4 13
            config sla
                edit 1
                    set link-cost-factor latency
                    set latency-threshold 100
                next
            end
        next
    end
end
```

**To check the health status and traffic:**

**1.** Check the health status on Spoke-1 and Spoke-2, and check the SD-WAN status of Spoke-1: **a.** Check the health of Spoke-1: The placeholder tunnel (Placeholder_MPLS_1) is dead.

<!-- page 1560 -->

```
# diagnose sys sdwan
                      health-
check
Health Check(HUB):
Seq(4 H1_T11): state(alive), packet-loss(0.000%), latency(0.235), jitter(0.011), mos
(4.404), bandwidth-up(999998), bandwidth-dw(999998), bandwidth-bi(1999996), sla_map=0x1
Seq(13 Placeholder_MPLS_1): state(dead), packet-loss(100.000%), sla_map=0x0
```

**b.** Check the health of Spoke-2: The placeholder tunnel (Placeholder_MPLS_1) is dead.

```
# diagnose sys sdwan
                      health-check
Health Check
(HUB):
Seq(4 H1_T11): state(alive), packet-loss(0.000%), latency(0.250), jitter(0.041), mos
(4.404), bandwidth-up(999998), bandwidth-dw(999998), bandwidth-bi(1999996), sla_map=0x1
Seq(13 Placeholder_MPLS_1): state(dead), packet-loss(100.000%), sla_map=0x0
```

**c.** Check the SD-WAN status of Spoke-1:

```
# diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x4200 use-shortcut-sla use-shortcut
 Tie break: cfg
 Shortcut priority: 3
  Gen(21), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(sla), sla-compare-
order
  Members(2):
    1: Seq_num(4 H1_T11 overlay), alive, sla(0x1), gid(0), cfg_order(0), local cost(0),
selected
    2: Seq_num(13 Placeholder_MPLS_1 overlay), dead, sla(0x0), gid(0), cfg_order(1), local
cost
(0)
  Src address(1):
        10.0.3.0-10.0.3.255
  Dst address(1):
        10.0.4.0-10.0.4.255
```

**2.** Send traffic from PC-1 to PC-2: When Spoke-1 receives `SHORTCUT_REPLY` message, which includes SD-WAN information about Spoke-2, Spoke-1 calculates and creates the shortcut between regular parent tunnels, and it triggers a shortcut between the placeholder tunnels too. **a.** Check the health of Spoke-1: The health-check is automatically running on the regular shortcut (H1_T11_0) and on the placeholder shortcut (Placeholder_MPLS_1_0).

```
# diagnose sys sdwan
                      health-
check
Health Check(HUB):
Seq(4 H1_T11): state(alive), packet-loss(0.000%), latency(0.239), jitter(0.017), mos
(4.404), bandwidth-up(999998), bandwidth-dw(999998), bandwidth-bi(1999996), sla_map=0x1
Seq(4 H1_T11_0): state(alive), packet-loss(0.000%), latency(0.260), jitter(0.010), mos
(4.404), bandwidth-up(999999), bandwidth-dw(999999), bandwidth-bi(1999998), sla_map=0x1
Seq(13 Placeholder_MPLS_1): state(dead), packet-loss(100.000%), sla_map=0x0
Seq(13 Placeholder_MPLS_1_0): state(alive), packet-loss(0.000%), latency(0.139), jitter
(0.006), mos(4.404), bandwidth-up(1000000), bandwidth-dw(1000000), bandwidth-bi(2000000),
sla_map=0x1
```

<!-- page 1561 -->
**b.** Check the health of Spoke-2: The health-check is automatically running on the regular shortcut (H1_T11_0) and on the placeholder shortcut (Placeholder_MPLS_1_0).

```
# diagnose sys sdwan
                      health-check
Health Check(HUB):
Seq(4 H1_T11): state(alive), packet-loss(0.000%), latency(0.214), jitter(0.012), mos
(4.404), bandwidth-up(999998), bandwidth-dw(999997), bandwidth-bi(1999995), sla_map=0x1
Seq(4 H1_T11_0): state(alive), packet-loss(0.000%), latency(0.296), jitter(0.030), mos
(4.404), bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997), sla_map=0x1
Seq(13 Placeholder_MPLS_1): state(dead), packet-loss(100.000%), sla_map=0x0
Seq(13 Placeholder_MPLS_1_0): state(alive), packet-loss(0.000%), latency(0.159), jitter
(0.023), mos(4.404), bandwidth-up(1000000), bandwidth-dw(1000000), bandwidth-bi(2000000),
sla_map=0x1
```

**c.** Check the SD-WAN status of Spoke-1: The regular shortcut (H1_T11_0 overlay) is preferred, because it is the better performing link, as determined by SD-WAN intelligence.

```
# diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x4200 use-shortcut-sla use-shortcut
 Tie break: cfg
 Shortcut priority: 3
  Gen(33), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(sla), sla-compare-
order
  Member sub interface(4):
    3: seq_num(4), interface(H1_T11):
       1: H1_T11_0(1152)
    4: seq_num(13), interface(dummy_MPLS_1):
       1: dummy_MPLS_1_0(1153)
  Members(4):
    1: Seq_num(4 H1_T11_0 overlay), alive, sla(0x1), gid(0), cfg_order(0), local cost(0),
selected
    2: Seq_num(13 Placeholder_MPLS_1_0 overlay), alive, sla(0x1), gid(0), cfg_order(1),
local cost(0), selected
    3: Seq_num(4 H1_T11 overlay), alive, sla(0x1), gid(0), cfg_order(0), local cost(0),
selected
    4: Seq_num(13 Placeholder_MPLS_1 overlay), dead, sla(0x0), gid(0), cfg_order(1), local
cost(0)
  Src address(1):
        10.0.3.0-10.0.3.255
  Dst address(1):
        10.0.4.0-10.0.4.255
```

<!-- page 1562 -->
**3.** Diagnose the sniffer packet: The first few packets travel over the regular parent tunnel (H1_T11), and then the packets switch to the regular shortcut tunnel (H1_T11_0).

```
# diagnose sniffer packet any 'host 10.0.4.2' 4
interfaces=[any]
filters=[host 10.0.4.2]
4.967575 port4 in 10.0.3.2 -> 10.0.4.2: icmp: echo request
4.967976 H1_T11 out 10.0.3.2 -> 10.0.4.2: icmp: echo request
4.969587 H1_T11 in 10.0.4.2 -> 10.0.3.2: icmp: echo reply
4.969629 port4 out 10.0.4.2 -> 10.0.3.2: icmp: echo reply
5.968744 port4 in 10.0.3.2 -> 10.0.4.2: icmp: echo request
5.968838 H1_T11 out 10.0.3.2 -> 10.0.4.2: icmp: echo request
5.969785 H1_T11 in 10.0.4.2 -> 10.0.3.2: icmp: echo reply
5.969842 port4 out 10.0.4.2 -> 10.0.3.2: icmp: echo reply
6.969970 port4 in 10.0.3.2 -> 10.0.4.2: icmp: echo request
6.970187 H1_T11 out 10.0.3.2 -> 10.0.4.2: icmp: echo request
9.969251 port4 in 10.0.3.2 -> 10.0.4.2: icmp: echo request
9.969366 H1_T11_0 out 10.0.3.2 -> 10.0.4.2: icmp: echo request
9.970229 H1_T11_0 in 10.0.4.2 -> 10.0.3.2: icmp: echo reply
9.970278 port4 out 10.0.4.2 -> 10.0.3.2: icmp: echo reply
10.969982 port4 in 10.0.3.2 -> 10.0.4.2: icmp: echo request
10.970199 H1_T11_0 out 10.0.3.2 -> 10.0.4.2: icmp: echo request
```

**4.** When the regular shortcut tunnel (H1_T11_0) is out of SLA, traffic switches to the placeholder shortcut tunnel (Placeholder_MPLS_1). **a.** Diagnose the SD-WAN service: The placeholder shortcut tunnel (Placeholder_MPLS_1) is preferred, and the regular shortcut tunnel (H1_T11_0 overlay) is out of SLA.

```
# diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x4200 use-shortcut-sla use-shortcut
 Tie break: cfg
 Shortcut priority: 3
  Gen(87), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(sla), sla-compare-
order
  Member sub interface(4):
    2: seq_num(4), interface(H1_T11):
       1: H1_T11_0(1167)
    4: seq_num(13), interface(Placeholder_MPLS_1):
       1: Placeholder_MPLS_1_0(1168)
  Members(4):
    1: Seq_num(13 Placeholder_MPLS_1_0 overlay), alive, sla(0x1), gid(0), cfg_order(1),
local cost(0), selected
    2: Seq_num(4 H1_T11 overlay), alive, sla(0x1), gid(0), cfg_order(0), local cost(0),
selected
    3: Seq_num(4 H1_T11_0 overlay), alive, sla(0x0), gid(0), cfg_order(0), local cost(0),
selected
    4: Seq_num(13 Placeholder_MPLS_1 overlay), dead, sla(0x0), gid(0), cfg_order(1), local
cost(0)
  Src address(1):
        10.0.3.0-10.0.3.255
  Dst address(1):
        10.0.4.0-10.0.4.255
```

<!-- page 1563 -->
**b.** Sniff the packet to see the traffic switch to the placeholder shortcut tunnel (Placeholder_MPLS_1_0):

```
# diagnose sniffer packet any 'host 10.0.4.2' 4
interfaces=[any]
filters=[host 10.0.4.2]
17.356165 port4 in 10.0.3.2 -> 10.0.4.2: icmp: echo request
17.356261 Placeholder_MPLS_1_0 out 10.0.3.2 -> 10.0.4.2: icmp: echo request
17.356857 Placeholder_MPLS_1_0 in 10.0.4.2 -> 10.0.3.2: icmp: echo reply
17.356913 port4 out 10.0.4.2 -> 10.0.3.2: icmp: echo reply
18.361038 port4 in 10.0.3.2 -> 10.0.4.2: icmp: echo request
18.361247 Placeholder_MPLS_1_0 out 10.0.3.2 -> 10.0.4.2: icmp: echo request
```

### Example shortcut over distinct underlay path using ADVPN 2.0

When ADVPN 2.0 was introduced, path management between spokes was enhanced to enable each spoke to learn the links from other spokes and use the information to more efficiently build shortcuts. When applied to a service rule that utilizes SLA mode with load-balancing, SD-WAN attempts to build all possible shortcuts using priority members in the service rule and overlays learned from the peer spoke. All created shortcuts use unique underlay paths. Once shortcuts are created on all distinct underlay paths, user traffic is load-balanced between in-SLA shortcuts, rather than between in-SLA shortcuts and parents.

### Example

In this example with one hub and two spokes, each spoke has one underlay link, and the hub has two underlay links. For redundancy, each spoke builds two overlays to hub:

<!-- page 1564 -->

In a service rule named Corporate-H1 on Spoke-1, both H1_T11 and H1_T22 are named as priority members for this load-balancing rule. Likewise, Spoke-2 has two overlay paths to the hub. Instead of creating 2x2 shortcut paths based on the overlays, this enhancement identifies the single unique underlay path over port1 and creates a shortcut on this path.

This section reviews the following settings to demonstrate how the ADVPN 2.0 enhancement works:

- Settings on spokes and hub relevant to the example on page 1564

- Routing and SD-WAN status on spokes on page 1569

**Settings on spokes and hub relevant to the example**

**Settings on spoke-1 relevant to the example:**

```
config vpn ipsec phase1-interface
    edit "H1_T11"
        set interface "port1"
        set ike-version 2
        set keylife 28800
        set peertype any
        set net-device enable
        set exchange-ip-addr4 172.31.0.65
        set proposal aes256gcm-prfsha384
        set add-route disable
        set dpd on-idle
        set idle-timeout enable
        set idle-timeoutinterval 5
        set auto-discovery-receiver enable
        set encapsulation vpn-id-ipip
        set network-overlay enable
        set network-id 11
        set transport udp
        set remote-gw 172.31.1.1
        set psksecret ENC
YLI/3/nBszUUeTcFXvYlc18L1y2gjuWXSyBIKXOpQxnRulw+XW8/4P8DD1mMLf5K5jxhk0z05F2mdgrHtiEdH6rzZxRd62Sq6n
xPyWT3zf6+KR4yHrej9nn9HjVPNuDPjb2Q0fqInBVyPf8SbcN2adxvaslKYEEIt3wKqz0ZJ4oM3qd5/EuNyCaeZ5mXMEBY9T91
cFlmMjY3dkVA
        set dpd-retryinterval 5
    next
    edit "H1_T22"
        set interface "port1"
        set ike-version 2
        set keylife 28800
        set peertype any
        set net-device enable
        set exchange-ip-addr4 172.31.0.65
        set proposal aes256gcm-prfsha384
        set add-route disable
        set dpd on-idle
        set idle-timeout enable
        set idle-timeoutinterval 5
        set auto-discovery-receiver enable
        set encapsulation vpn-id-ipip
        set network-overlay enable
        set network-id 12
        set transport udp
        set remote-gw 172.31.1.5
        set psksecret ENC
x86NW9dT0mEpkJZIKAA819lxkqzcnDngeWHS3hivsfAiQcFpaUm5Bvwo4zsmXeX0n5UWH5CHhn5yxcdw2vtAeuuIwXQH7lOTek
IBklCD6aHt8zResI1B3bVSq7+eabMQL3RNnw8PI7IBImXpO2xJs5dt4oyxomfkfA8tCOU7w5kiegUk7lgUU5BwKJmbKtmE1plD
IFlmMjY3dkVA
        set dpd-retryinterval 5
    next
config system sdwan
    set status enable
    config zone
        edit "virtual-wan-link"
        next
        edit "overlay"
            set advpn-select enable
            set advpn-health-check "HUB"
        next
        edit "underlay"
        next
    end
    config members
      ...
        edit 4
            set interface "H1_T11"
            set zone "overlay"
            set source 172.31.0.65
            set priority 10
            set transport-group 1
        next
        edit 5
            set interface "H1_T22"
            set zone "overlay"
            set source 172.31.0.65
            set priority 10
            set transport-group 1
        next
      ...
    end
    config health-check
        edit "HUB"
            set server "172.31.100.100"
            set embed-measured-health enable
            set sla-fail-log-period 10
            set sla-pass-log-period 10
            set members 4 5
            config sla
                edit 1
                    set link-cost-factor latency
                    set latency-threshold 100
                next
            end
        next
    end
    config service
        edit 1
            set name "Corporate-H1"
            set load-balance enable
            set mode sla
            set dst "CORP_LAN"
            set src "CORP_LAN"
            config sla
                edit "HUB"
                    set id 1
                next
            end
            set priority-members 4 5
        next
    end
end
```

<!-- page 1566 -->
**Settings on spoke-2 relevant to the example:**

```
config vpn ipsec phase1-interface
    edit "H1_T11"
        set interface "port1"
        set ike-version 2
        set keylife 28800
        set peertype any
        set net-device enable
        set exchange-ip-addr4 172.31.0.66
        set proposal aes256gcm-prfsha384
        set add-route disable
        set dpd on-idle
        set idle-timeout enable
        set idle-timeoutinterval 5
        set auto-discovery-receiver enable
        set encapsulation vpn-id-ipip
        set network-overlay enable
        set network-id 11
        set transport udp
        set remote-gw 172.31.1.1
        set psksecret ENC
nVKierKcpKKdMZjidGD7OsHfdasVAQyBkMKzDtXq2Go76J2ASJckRj/NOt8BwepXUjJEVu7FoYsxeilBCeoYrR/6UU3KxgF/0m
ZmqMOYL/nQVznStRCkICt6dCgw4I1+ks6AK8eROgpR/12xAPCXKImi/G6Y8vCiVCKCYNmbLFYjq26E3g3H9ZLm0WuXyBWyLahh
PllmMjY3dkVA
        set dpd-retryinterval 5
    next
    edit "H1_T22"
        set interface "port1"
        set ike-version 2
        set keylife 28800
        set peertype any
        set net-device enable
        set exchange-ip-addr4 172.31.0.66
        set proposal aes256gcm-prfsha384
        set add-route disable
        set dpd on-idle
        set idle-timeout enable
        set idle-timeoutinterval 5
        set auto-discovery-receiver enable
        set encapsulation vpn-id-ipip
        set network-overlay enable
        set network-id 12
        set transport udp
        set remote-gw 172.31.1.5
        set psksecret ENC
nurNrgSmyldnHa9ngJb66s+cXQlWq43We2qVnJ8rT1Dkpga8ITA6bDC4qnOi/8guo3RGEvG0jfasRBHvuQtXLWf2Fzid3QsNP9
UPel+PO2/vJAHhvjPEPgEeJH33vAiFZ9bzr3FqKM0UhbDICtuNrAcAve3v9mnjr19XePrN85yHZt4uggeh3xXNv2hVjEFG7v6n
2VlmMjY3dkVA
        set dpd-retryinterval 5
    next
config system sdwan
    set status enable
    config zone
        edit "virtual-wan-link"
        next
        edit "overlay"
            set advpn-select enable
            set advpn-health-check "HUB"
        next
        edit "underlay"
        next
    end
    config members
    ...
        edit 4
            set interface "H1_T11"
            set zone "overlay"
            set source 172.31.0.66
            set priority 10
            set transport-group 1
        next
        edit 5
            set interface "H1_T22"
            set zone "overlay"
            set source 172.31.0.66
            set priority 10
            set transport-group 1
        next
     ...
    end
    config health-check
        edit "HUB"
            set server "172.31.100.100"
            set embed-measured-health enable
            set sla-fail-log-period 10
            set sla-pass-log-period 10
            set members 4 5
            config sla
                edit 1
                    set link-cost-factor latency
                    set latency-threshold 100
                next
            end
        next
    end
end
```

<!-- page 1568 -->
**Settings on the hub relevant to the example:**

```
config vpn ipsec phase1-interface
    edit "EDGE_T1"
        set type dynamic
        set interface "port1"
        set ike-version 2
        set peertype any
        set net-device disable
        set exchange-ip-addr4 172.31.0.1
        set proposal aes256gcm-prfsha384
        set add-route disable
        set dpd on-idle
        set auto-discovery-sender enable
        set encapsulation vpn-id-ipip
        set network-overlay enable
        set network-id 11
        set transport udp
        set psksecret ENC
nveTNKiRH+Vw2v0kFCz6VOdGKhrVgPs67H+k1HA322+ICHSW/mPKqMWSduvctoU1Ag1UvTTNUpIYQJ3V8U3U2+O1YNYrSa76Ut
8EnYEJfXTgRtq8jXbUMJzRoMl29Z4fLjBddLqT1OJCVGMM+5YkbWzICCz9o4Y1VNOAy+XtNPTsRcGaJzezotNlh87fOQEsjdXI
/FlmMjY3dkVA
        set dpd-retryinterval 5
    next
    edit "EDGE_T2"
        set type dynamic
        set interface "port2"
        set ike-version 2
        set peertype any
        set net-device disable
        set exchange-ip-addr4 172.31.0.1
        set proposal aes256gcm-prfsha384
        set add-route disable
        set dpd on-idle
        set auto-discovery-sender enable
        set encapsulation vpn-id-ipip
        set network-overlay enable
        set network-id 12
        set transport udp
        set psksecret ENC
UHZf3N8MSmzKQRsjmawCen60WiB3It4OByiA2cbTYtLv1785gzmlXRgLvn1mzCM96sW8kC7MCKpCNo/LA2z8MnvV5BDzrqrKyY
ZTC++NKg80kW9xn1Rf+P2gVs1yoghHF9dTK8lSaU4XTNN0/jxKilFz8vqLFi3nEAXNRIk1XMPTdMQcdUUVHXoL6pU1QIzR1Rf/
21lmMjY3dkVA
        set dpd-retryinterval 5
    next
```

<!-- page 1569 -->
**Routing and SD-WAN status on spokes**

**To view the routing and SD-WAN status on spokes:**

**1.** Check the routing and SD-WAN status on the spokes before the shortcut is initiated. **a.** On spoke-1, the service rule has two equal, viable paths over the parent overlay tunnels to reach the 10.0.4.0/24 network on Spoke-2:

```
# diagnose sys sdwan
                      health-check
Health Check(HUB):
Seq(4 H1_T11): state(alive), packet-loss(0.000%), latency(0.288), jitter(0.034), mos
(4.404), custom_profile(0.000), bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi
(1999997), sla_map=0x1
Seq(5 H1_T22): state(alive), packet-loss(0.000%), latency(0.215), jitter(0.017), mos
(4.404), custom_profile(0.000), bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi
(1999997), sla_map=0x1
Branch1_A_FGT (root) (Interim)# diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x24200 use-shortcut-sla use-shortcut
 Tie break: cfg
 Shortcut priority: 3
  Gen(5), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(sla hash-
mode=round-robin)
  Members(2):
    1: Seq_num(4 H1_T11 overlay), alive, sla(0x1), gid(2), num of pass(1), selected
    2: Seq_num(5 H1_T22 overlay), alive, sla(0x1), gid(2), num of pass(1), selected
  Src address(1):
        10.0.0.0-10.255.255.255
  Dst address(1):
        10.0.0.0-10.255.255.255
Branch1_A_FGT (root) (Interim)# get router info routing-table details 10.0.4.0/24
Routing table for VRF=0
Routing entry for 10.0.4.0/24
  Known via "bgp", distance 200, metric 0, best
  Last update 00:18:24 ago
  * vrf 0 172.31.0.66, tag 1 priority 1 (recursive via H1_T11 tunnel 172.31.1.1), tag-
match
                                                        (recursive via H1_T22 tunnel
172.31.1.5), tag-match
```

<!-- page 1570 -->
**b.** On spoke-2:

```
# diagnose sys sdwan
                      health-check
Health Check(HUB):
Seq(4 H1_T11): state(alive), packet-loss(0.000%), latency(0.256), jitter(0.019), mos
(4.404), custom_profile(0.000), bandwidth-up(999999), bandwidth-dw(999997), bandwidth-bi
(1999996), sla_map=0x1
Seq(5 H1_T22): state(alive), packet-loss(0.000%), latency(0.208), jitter(0.007), mos
(4.404), custom_profile(0.000), bandwidth-up(999999), bandwidth-dw(999997), bandwidth-bi
(1999996), sla_map=0x1
Branch2_FGT (root) (Interim)# get router info routing-table details 10.0.3.0/24
Routing table for VRF=0
Routing entry for 10.0.3.0/24
  Known via "bgp", distance 200, metric 0, best
  Last update 00:20:22 ago
  * vrf 0 172.31.0.65, tag 1 priority 1 (recursive via H1_T11 tunnel 172.31.1.1), tag-
match
                                                        (recursive via H1_T22 tunnel
172.31.1.5), tag-match
```

**2.** Initiate a ping from PC1 to PC2 to match SLA load-balance service 1 on Spoke-1. This initiates the shortcut path negotiations. Instead of triggering all four possible shortcuts on all four overlay paths:

- local H1_T11 -- remote H1_T11

- local H1_T11 -- remote H1_T22

- local H1_T22 -- remote H1_T11

- local H1_T22 -- remote H1_T22 Only one shortcut is triggered on the distinct underlay path between two spokes:

- local port1 -- remote port1 On spoke-1: A bigger gid value (`33554434`) is assigned to the shortcut, resulting in this path being the preferred for service rule 1.

```
Branch1_A_FGT (root) (Interim)# diagnose sys sdwan service4
Service(1): Address Mode(IPV4) flags=0x24200 use-shortcut-sla use-shortcut
 Tie break: cfg
 Shortcut priority: 3
  Gen(7), TOS(0x0/0x0), Protocol(0): src(1->65535):dst(1->65535), Mode(sla hash-mode=round-
robin)
  Member sub interface(3):
    3: seq_num(4), interface(H1_T11):
       1: H1_T11_0(56)
  Members(3):
    1: Seq_num(4 H1_T11_0 overlay), alive, sla(0x1), gid(33554434), num of pass(1), selected
    2: Seq_num(5 H1_T22 overlay), alive, sla(0x1), gid(2), num of pass(1), selected
    3: Seq_num(4 H1_T11 overlay), alive, sla(0x1), gid(2), num of pass(1), selected
  Src address(1):
        10.0.0.0-10.255.255.255
  Dst address(1):
        10.0.0.0-10.255.255.255
```

<!-- page 1571 -->
This diagnostic command shows that only one path is calculated to avoid multiple duplicate paths.

```
Branch1_A_FGT (root) (Interim)# diagnose sys sdwan advpn-session
Session head(Branch2_FGT-0-overlay:1)
(1) Service ID(1), last access(233927), remote health check info(2)
Selected path: local(H1_T11, port1) gw: 172.31.3.1
                                                   remote IP: 172.31.3.101(172.31.0.66)
remote gw-name: H1_T11, status: up
Remote information:
1: latency: 0.261667 jitter: 0.023933 pktloss: 0.000000 mos: 4.404241 sla: 0x1 cost: 0 remote
gw: H1_T11 transport_group: 1 bandwidth up: 999999 down: 999997 bidirection: 1999996
ipv4: 172.31.3.101(172.31.0.66) ipv6 ::(42:cfc:ec43:9cb8:90a3:82e0:7f00:0)
2: latency: 0.210367 jitter: 0.012100 pktloss: 0.000000 mos: 4.404278 sla: 0x1 cost: 0 remote
gw: H1_T22 transport_group: 1 bandwidth up: 999999 down: 999997 bidirection: 1999996
ipv4: 172.31.3.101(172.31.0.66) ipv6 ::(7f00:0:78a5:82e0:7f00:0:78a5:82e0)
```

Finally, health check on the new shortcut indicates the health is good.

```
Branch1_A_FGT (root) (Interim)# diagnose sys sdwan
                                                   health-check
Health Check(HUB):
Seq(4 H1_T11): state(alive), packet-loss(0.000%), latency(0.236), jitter(0.012), mos(4.404),
custom_profile(0.000), bandwidth-up(999999), bandwidth-dw(999997), bandwidth-bi(1999996), sla_
map=0x1
Seq(4 H1_T11_0): state(alive), packet-loss(0.000%), latency(0.268), jitter(0.010), mos(4.404),
custom_profile(0.000), bandwidth-up(999999), bandwidth-dw(999998), bandwidth-bi(1999997), sla_
map=0x1
Seq(5 H1_T22): state(alive), packet-loss(0.000%), latency(0.206), jitter(0.007), mos(4.404),
custom_profile(0.000), bandwidth-up(999999), bandwidth-dw(999997), bandwidth-bi(1999996), sla_
map=0x1
```

The following sniffer trace shows the switch from parent to shortcut.

```
Branch1_A_FGT (root) (Interim)# diagnose sniffer packet any 'host 10.0.4.2' 4
interfaces=[any]
filters=[host 10.0.4.2]
2.436550 port4 in 10.0.3.2 -> 10.0.4.2: icmp: echo request
2.436993 H1_T11 out 10.0.3.2 -> 10.0.4.2: icmp: echo request
2.438112 H1_T11 in 10.0.4.2 -> 10.0.3.2: icmp: echo reply
2.438276 port4 out 10.0.4.2 -> 10.0.3.2: icmp: echo reply
3.438446 port4 in 10.0.3.2 -> 10.0.4.2: icmp: echo request
3.438529 H1_T11_0 out 10.0.3.2 -> 10.0.4.2: icmp: echo request
3.439346 H1_T11_0 in 10.0.4.2 -> 10.0.3.2: icmp: echo reply
3.439393 port4 out 10.0.4.2 -> 10.0.3.2: icmp: echo reply
4.439533 port4 in 10.0.3.2 -> 10.0.4.2: icmp: echo request
4.439745 H1_T11_0 out 10.0.3.2 -> 10.0.4.2: icmp: echo request
```

<!-- page 1572 -->
The following debug-flow trace shows the change from matching the H1_T11 tunnel initially to matching the H1_T11_0 shortcut tunnel once the shortcut was established.

```
Branch1_A_FGT (root) (Interim)#
id=65308 trace_id=1 func=print_pkt_detail line=6143 msg="vd-root:0 received a packet(proto=1,
10.0.3.2:7609->10.0.4.2:2048) tun_id=0.0.0.0 from port4. type=8, code=0, id=7609, seq=1."
id=65308 trace_id=1 func=init_ip_session_common line=6354 msg="allocate a new session-
00000336"
id=65308 trace_id=1 func=rpdb_srv_match_input line=1182 msg="Match policy routing
id=2130706433: to 10.0.4.2 via ifindex-44"
id=65308 trace_id=1 func=vf_ip_route_input_common line=2615 msg="find a route: flag=04000000
gw-172.31.1.1 via H1_T11"
id=65308 trace_id=1 func=__iprope_tree_check line=528 msg="gnum-100004, use int hash, slot=28,
len=4"
id=65308 trace_id=1 func=fw_forward_handler line=1003 msg="Allowed by Policy-1:"
id=65308 trace_id=1 func=ip_session_confirm_final line=3209 msg="npu_state=0x1041000, hook=4"
id=65308 trace_id=1 func=ids_receive line=464 msg="send to ips"
id=65308 trace_id=1 func=ipsecdev_hard_start_xmit line=669 msg="enter IPSec interface H1_T11,
tun_id=0.0.0.0"
id=65308 trace_id=1 func=_do_ipsecdev_hard_start_xmit line=229 msg="output to IPSec tunnel H1_
T11, tun_id=172.31.1.1, vrf 0"
id=65308 trace_id=1 func=esp_output4 line=870 msg="IPsec encrypt/auth"
id=65308 trace_id=1 func=ipsec_output_finish line=667 msg="send to 172.31.3.2 via intf-port1"
id=65308 trace_id=2 func=print_pkt_detail line=6143 msg="vd-root:0 received a packet(proto=1,
10.0.3.2:7609->10.0.4.2:2048) tun_id=0.0.0.0 from port4. type=8, code=0, id=7609, seq=2."
id=65308 trace_id=2 func=resolve_ip_tuple_fast line=6251 msg="Find an existing session, id-
00000336, original direction"
id=65308 trace_id=2 func=rpdb_srv_match_input line=1182 msg="Match policy routing
id=2130706433: to 10.0.4.2 via ifindex-61"
id=65308 trace_id=2 func=vf_ip_route_input_common line=2615 msg="find a route: flag=04000000
gw-172.31.3.101 via H1_T11_0"
id=65308 trace_id=2 func=__iprope_tree_check line=528 msg="gnum-100004, use int hash, slot=28,
len=4"
id=65308 trace_id=2 func=ip_session_core_in line=6853 msg="dir-0, tun_id=172.31.1.1"
id=65308 trace_id=2 func=ipsecdev_hard_start_xmit line=669 msg="enter IPSec interface H1_T11_
0, tun_id=172.31.1.1"
id=65308 trace_id=2 func=_do_ipsecdev_hard_start_xmit line=229 msg="output to IPSec tunnel H1_
T11_0, tun_id=172.31.3.101, vrf 0"
id=65308 trace_id=2 func=esp_output4 line=870 msg="IPsec encrypt/auth"
id=65308 trace_id=2 func=ipsec_output_finish line=667 msg="send to 172.31.3.2 via intf-port1"
```

## Self-healing and application protection

In order to remediate network connectivity problems, SD-WAN proactively measures network conditions such as latency, jitter, and packet loss on WAN links and use these metrics to adjust traffic according to the application service-level agreements (SLAs). This is often referred to as SLA-based path steering and is discussed in SD-WAN rules on page 1262.

In the same way that applications are evaluated against their specific SLAs, SD-WAN overlay members can be evaluated to determine whether they are healthy or not using SLAs of their own. This enables the SD-WAN to

<!-- page 1573 -->

leverage BGP to signal to other nodes in the SD-WAN network that one or more of their members is unhealthy, or out-of-SLA. The nodes can then use this SLA status to prioritize IKE and BGP routes, favoring those that meet performance thresholds (within SLA). This real-time health signaling across nodes improves link visibility, which is especially critical in hub-and-spoke topologies with many connections. By offloading the SLA reporting task to spokes, the processing load on hubs is reduced, allowing for increased efficiency and scaling.

In some situations, there may be no healthy (or in-SLA) links for SD-WAN to direct traffic over. In this case, FortiGate has advanced techniques, such as forward error correction (FEC) and packet duplication, to boost resilience when multiple paths fail. This preserves the user experience and provides business continuity when there would be an outage otherwise.

This section contains the following topics:

- Embedded SD-WAN SLA priorities in ICMP probes on page 1573

- Map SD-WAN member priorities to BGP MED attribute when spoke advertises routes using iBGP to hub on page 1585

- Adaptive Forward Error Correction on page 1593

- ToS-based SD-WAN duplication matching on page 1598

- ToS matching and negate options on adaptive FEC profiles on page 1604

- Use secondary tunnel for FEC redundant parity packets on page 1611

- Duplicate packets based on SD-WAN rules on page 1618

- Duplicate packets on other zone members on page 1620

- Selective SD-WAN duplication on page 1622

- Stop packet duplication upon reaching bandwidth utilization threshold on page 1628

- Confine packet duplication across multiple overlays to the same spoke on page 1634

- On-demand duplication at the Hub using remote health-check on page 1639

### Embedded SD-WAN SLA priorities in ICMP probes

In SD-WAN hub-and-spoke topologies, each spoke can embed an SLA priority (`priority-in-sla` and `priority-out-sla`) in ICMP probes and send them to the hub. The hub can use the received SLA priorities from each spoke to manage route priority for hub-to-spoke traffic. By offloading the evaluation of the spoke and hub routes to each spoke, the processing is spread amongst many FortiGates, instead of all on the hub.

The `priority-in-sla` and `priority-out-sla` settings can be customized for each member of a spoke, allowing different members to have different values when in or out of SLA. This is particularly useful when a spoke has underlays of different types and uses. For example, a spoke that has a broadband connection and an LTE connection will typically prefer to send traffic across the broadband underlay when both are in SLA.

Spoke-initiated speed tests can also use the embedded information. When configured, a spoke will continually embed an out-of SLA priority into ICMP probes on the overlay during a speed test. The hub will use the received out-of SLA priority information to manage route priorities and detour hub-to-spoke user traffic to other tunnels. This is to ensure that the speed test is not affected by any traffic for the duration of the test.

### Examples

The SD-WAN topology with ADVPN and BGP neighbor on loopback is used for the following two examples:

- Example 1: Embedded priority configuration on page 1574

- Example 2: Speed test rerouting based on embedded SLA priorities on page 1581

<!-- page 1574 -->

### Example 1: Embedded priority configuration

In this example, a health check named `hub` is configured to embed its measured health status. When the health check is in SLA, the spoke sends an in-SLA priority of 10. When it is out of SLA, the spoke sends an out-of-SLA priority of 100. As there are two link-cost-factor thresholds (latency: 100, packet-loss: 50), the spoke sends in-SLA only if both factors are satisfied.

**To configure the example:**

**1.** Configure SD-WAN and BGP on Spoke_1: **a.** Configure SD-WAN:

```
config system sdwan
    set status enable
    config zone
        edit "overlay"
        next
    end
    config members
        edit 4
            set interface "H1_T11"
            set zone "overlay"
            set source 172.31.0.65
            set priority 10
            set priority-in-sla 10
            set priority-out-sla 20
        next
        edit 5
            set interface "H1_T22"
            set zone "overlay"
            set source 172.31.0.65
            set priority 10
            set priority-in-sla 15
            set priority-out-sla 25
        next
    end
    config health-check
        edit "HUB"
            set embed-measured-health enable
            set sla-id-redistribute 1
            set members 4 5
            config sla
                edit 1
                    set link-cost-factor latency
                    set latency-threshold 50
                next
            end
        next
    end
end
```

<!-- page 1575 -->
**b.** Configure BGP:

```
config router bgp
    set as 65001
    set router-id 172.31.0.65
    ...
    config neighbor
        edit "172.31.0.1"
            ...
            set remote-as 65001
            set update-source "Loopback0"
        next
    end
    config network
        edit 1
            set prefix 10.0.3.0 255.255.255.0
        next
    end
    ...
end
```

**c.** View the health-check settings:

```
# diagnose sys sdwan health-check
Health Check(HUB):
Seq(4 H1_T11): state(alive), packet-loss(0.000%) latency(0.230), jitter(0.040), mos
(4.404), bandwidth-up(999998), bandwidth-dw(999996), bandwidth-bi(1999994) sla_map=0x1
Seq(5 H1_T22): state(alive), packet-loss(0.000%) latency(0.188), jitter(0.007), mos
(4.404), bandwidth-up(999998), bandwidth-dw(999996), bandwidth-bi(1999994) sla_map=0x1
```

<!-- page 1576 -->
**2.** Configure SD-WAN and BGP on Spoke_2: **a.** Configure SD-WAN:

```
config system sdwan
    set status enable
    config zone
        edit "overlay"
        next
    end
    config members
        edit 4
            set interface "H1_T11"
            set zone "overlay"
            set source 172.31.0.65
            set priority 10
            set priority-in-sla 30
            set priority-out-sla 40
        next
        edit 5
            set interface "H1_T22"
            set zone "overlay"
            set source 172.31.0.65
            set priority 10
            set priority-in-sla 35
            set priority-out-sla 45
        next
    end
    config health-check
        edit "HUB"
            set embed-measured-health enable
            set sla-id-redistribute 1
            set members 4 5
            config sla
                edit 1
                    set link-cost-factor latency
                    set latency-threshold 70
                next
            end
        next
    end
end
```

**b.** Configure BGP:

```
config router bgp
    set as 65001
    set router-id 172.31.0.65
    ...
    config neighbor
        edit "172.31.0.1"
            ...
            set remote-as 65001
            set update-source "Loopback0"
        next
    end
    config network
        edit 1
            set prefix 10.0.4.0 255.255.255.0
        next
    end
    ...
end
```

<!-- page 1577 -->
**c.** View the health-check settings:

```
# diagnose sys sdwan health-check
Health Check(HUB):
Seq(4 H1_T11): state(alive), packet-loss(0.000%) latency(0.230), jitter(0.040), mos
(4.404), bandwidth-up(999998), bandwidth-dw(999996), bandwidth-bi(1999994) sla_map=0x1
Seq(5 H1_T22): state(alive), packet-loss(0.000%) latency(0.188), jitter(0.007), mos
(4.404), bandwidth-up(999998), bandwidth-dw(999996), bandwidth-bi(1999994) sla_map=0x1
```

**3.** Configure SD-WAN and BGP on the Hub: **a.** Configure SD-WAN:

```
config system sdwan
    set status enable
    config zone
        edit "overlay"
        next
    end
    config members
        edit 1
            set interface "EDGE_T1"
            set zone "overlay"
        next
        edit 2
            set interface "EDGE_T2"
            set zone "overlay"
        next
    end
    config health-check
        edit "Remote_HC"
            set detect-mode remote
            set sla-id-redistribute 1
            set members 1 2
            config sla
                edit 1
                    set link-cost-factor remote
                next
            end
        next
    end
end
```

<!-- page 1578 -->
In mixed deployments where some spokes may not send the SLA priority and only send SLA status (such as SLA-in or SLA-out), the hub can be configured to set default in-SLA and out-SLA values for routes. The following bold lines could added to the hub configuration:

```
config sla
    edit 1
        set link-cost-factor remote
        set link-cost-factor-default latency
        set priority-in-sla 11
        set priority-out-sla 101
    next
end
```

**b.** Configure BGP:

```
config router bgp
    set as 65001
    set router-id 172.31.0.1
    set recursive-inherit-priority enable
    ...
    config neighbor-group
        edit "EDGE"
            set passive enable
            set remote-as 65001
            set update-source "Loopback0"
            set route-reflector-client enable
        next
    end
    config neighbor-range
        edit 1
            set prefix 172.31.0.64 255.255.255.192
            set neighbor-group "EDGE"
        next
    end
    ...
end
```

When BGP passive mode is disabled on an ADVPN hub FortiGate with embedded SLA, SD-WAN health-check events can trigger repeated BGP session resets resulting in session flapping.

**c.** View the health-check settings: The following example shows:

- `rmt_ver=2` indicates that SLA information, SLA status, and overlay priority have been received.

- `rmt_sla=out` indicates that received SLA status is out of SLA.

- `rmt_sla=in` indicates that received SLA status is in SLA.

- `rmt_prio` indicates the received overlay priority value.

- `EDGE_T1_0` is to `H1_T11` on Spoke_1, and `EDGE_T1_1` is to `H1_T11` on Spoke_2.

- `EDGE_T2_1` is to `H1_T22` on Spoke_1, and `EDGE_T1_0` is to `H1_T22` on Spoke_2.

<!-- page 1579 -->

```
# diagnose sys sdwan health-check remote
Remote Health Check: Remote_HC(1)
  Passive remote statistics of EDGE_T1(46):
    EDGE_T1_0(10.0.0.20): timestamp=06-12 14:04:29, src=172.31.0.65, latency=0.247,
jitter=0.028, pktloss=0.000%, mos=4.404, SLA id=1(pass), rmt_ver=2, rmt_sla=in, rmt_
prio=10
    EDGE_T1_1(172.31.0.66): timestamp=06-12 14:04:30, src=172.31.0.66, latency=0.246,
jitter=0.031, pktloss=0.000%, mos=4.404, SLA id=1(pass), rmt_ver=2, rmt_sla=in, rmt_
prio=30
Remote Health Check: Remote_HC(2)
  Passive remote statistics of EDGE_T2(47):
    EDGE_T2_0(10.0.0.15): timestamp=06-12 14:04:30, src=172.31.0.66, latency=0.191,
jitter=0.008, pktloss=0.000%, mos=4.404, SLA id=1(pass), rmt_ver=2, rmt_sla=in, rmt_
prio=35
    EDGE_T2_1(172.31.0.65): timestamp=06-12 14:04:29, src=172.31.0.65, latency=0.201,
jitter=0.008, pktloss=0.000%, mos=4.404, SLA id=1(pass), rmt_ver=2, rmt_sla=in, rmt_
prio=15
```

**4.** After the spokes' overlay priorities are embedded in ICMP probes and transported to the hub, view the routing tables on the hub. The hub sets overlay priorities on IKE routes over EDGE_T1 and EDGE_T2. Meanwhile, recursively resolved BGP routes inherit the priorities from those IKE routes. **a.** On the hub, get the static routing table:

```
# get router info routing-table static
Routing table for VRF=0
S
        172.31.0.65/32 [15/0] via EDGE_T1 tunnel 10.0.0.20, [10/0]
                       [15/0] via EDGE_T2 tunnel 172.31.0.65, [15/0]
S
        172.31.0.66/32 [15/0] via EDGE_T1 tunnel 172.31.0.66, [30/0]
                       [15/0] via EDGE_T2 tunnel 10.0.0.15, [35/0]
```

**b.** On the hub, get the BGP routing table:

```
# get router info routing-table bgp
Routing table for VRF=0
B
        10.0.3.0/24 [200/0] via 172.31.0.65 (recursive via EDGE_T1 tunnel 10.0.0.20 [10]),
01:15:46
                                            (recursive via EDGE_T2 tunnel 172.31.0.65
[15]), 01:15:46, [1/0]
B
        10.0.4.0/24 [200/0] via 172.31.0.66 (recursive via EDGE_T1 tunnel 172.31.0.66
[30]), 01:13:46
                                            (recursive via EDGE_T2 tunnel 10.0.0.15 [35]),
01:13:46, [1/0]
```

**5.** Change the latency on Spoke_1 and Spoke_2, and view the results. **a.** On Spoke_1, increase H1_T11's latency to 60 to make it out of SLA. **b.** On Spoke_2, increase H1_T11's latency to 80 to make it out of SLA. **c.** On Spoke_1, run a health check:

<!-- page 1580 -->

```
# diagnose sys sdwan
                      health-check
Health Check(HUB):
Seq(4 H1_T11): state(alive), packet-loss(0.000%) latency(60.247), jitter(0.036), mos
(4.373), bandwidth-up(999998), bandwidth-dw(999997), bandwidth-bi(1999995) sla_map=0x0
Seq(5 H1_T22): state(alive), packet-loss(0.000%) latency(0.218), jitter(0.016), mos
(4.404), bandwidth-up(999998), bandwidth-dw(999998), bandwidth-bi(1999996) sla_map=0x
```

**d.** On Spoke_2, run a health check:

```
# diagnose sys sdwan
                      health-check
Health Check(HUB):
Seq(4 H1_T11): state(alive), packet-loss(0.000%) latency(80.217), jitter(0.022), mos
(4.361), bandwidth-up(999998), bandwidth-dw(999998), bandwidth-bi(1999996) sla_map=0x0
Seq(5 H1_T22): state(alive), packet-loss(0.000%) latency(0.202), jitter(0.016), mos
(4.404), bandwidth-up(999998), bandwidth-dw(999997), bandwidth-bi(1999995) sla_map=0x1
```

**6.** After the hub receives the updated overlay priorities, run a health check on the hub and view the routing tables. The hub has updated the route priorities. **a.** Run a health check:

```
# diagnose sys sdwan health-check remote
Remote Health Check: Remote_HC(1)
  Passive remote statistics of EDGE_T1(46):
  EDGE_T1_0(10.0.0.20): timestamp=06-12 14:19:26, src=172.31.0.65, latency=60.249,
jitter=0.031, pktloss=0.000%, mos=4.373, SLA id=1(remote), rmt_ver=2, rmt_sla=out, rmt_
prio=20
EDGE_T1_1(172.31.0.66): timestamp=06-12 14:19:26, src=172.31.0.66, latency=80.222,
jitter=0.021, pktloss=0.000%, mos=4.361, SLA id=1(remote), rmt_ver=2, rmt_sla=out, rmt_
prio=40
Remote Health Check: Remote_HC(2)
  Passive remote statistics of EDGE_T2(47):
  EDGE_T2_0(10.0.0.15): timestamp=06-12 14:19:26, src=172.31.0.66, latency=0.205,
jitter=0.011, pktloss=0.000%, mos=4.404, SLA id=1(pass), rmt_ver=2, rmt_sla=in, rmt_
prio=35
  EDGE_T2_1(172.31.0.65): timestamp=06-12 14:19:26, src=172.31.0.65, latency=0.215,
jitter=0.009, pktloss=0.000%, mos=4.404, SLA id=1(pass), rmt_ver=2, rmt_sla=in, rmt_
prio=15
```

**b.** View the static routing table: For `EDGE_T1`, the priority changed from `10` to `20` and from `30` to `40` because it is out of SLA.

```
# get router info routing-table static
Routing table for VRF=0
S
        172.31.0.65/32 [15/0] via EDGE_T2 tunnel 172.31.0.65, [15/0]
                                  [15/0] via EDGE_T1 tunnel 10.0.0.20, [20/0]
S
        172.31.0.66/32 [15/0] via EDGE_T2 tunnel 10.0.0.15, [35/0]
                                  [15/0] via EDGE_T1 tunnel 172.31.0.66, [40/0]
```

**c.** View the BGP routing table:

<!-- page 1581 -->

- For 10.0.3.0/24, EDGE_T2 is preferred. Priority for EDGE_T1 changed from 10 to 20.

- For 10.0.4.0/24, EDGE_T2 is preferred. Priority for EDGE_T1 changed from 30 to 40.

```
# get router info routing-table
                                 bgp
Routing table for VRF=0
B
        10.0.3.0/24 [200/0] via 172.31.0.65 (recursive via EDGE_T2 tunnel 172.31.0.65
[15]), 00:07:28
                                            (recursive via EDGE_T1 tunnel 10.0.0.20 [20]),
00:07:28, [1/0]
B
        10.0.4.0/24 [200/0] via 172.31.0.66 (recursive via EDGE_T2 tunnel 10.0.0.15 [35]),
00:07:28
                                                                 (recursive via EDGE_T1
tunnel 172.31.0.66 [40]), 00:07:28, [1/0]
```

### Example 2: Speed test rerouting based on embedded SLA priorities

When spoke-initiated speed tests are enabled for this configuration, the out-of SLA priority is used by the hub to choose other routes during the speed test.

**To configure speed tests:**

**1.** On the hub, enable speed tests and allow them on the underlays and overlays. **a.** Enable speed tests:

```
config system global
    set speedtest-server enable
    set speedtestd-ctrl-port 6000
    set speedtestd-server-port 7000
end
```

**b.** Allow speed tests on the underlays:

```
config system interface
    edit "port1"
       ...
        set allowaccess ping speed-test
      ...
    next
    edit "port2"
        ...
        set allowaccess ping speed-test
       ...
    next
end
```

**c.** Allow speed tests on the overlay, and specify a shaping profile: Update the interface to use measured values reported by the speed test for in and out bandwidth.

```
config system interface
    edit "EDGE_T1"
        ...
        set allowaccess ping speed-test
        set type tunnel
        set egress-shaping-profile "profile_1"
        set outbandwidth-source measured
        set inbandwidth-source measured
        ...
        set interface "port1"
    next
    edit "EDGE_T2"
        ...
        set allowaccess ping speed-test
        set type tunnel
        set egress-shaping-profile "profile_1"
        set outbandwidth-source measured
        set inbandwidth-source measured
        ...
        set interface "port2"
    next
end
```

<!-- page 1582 -->
**d.** View the shaping profile:

```
config firewall shaping-profile
    edit "profile_1"
        set default-class-id 2
        config shaping-entries
            edit 1
                set class-id 2
                set priority low
                set guaranteed-bandwidth-percentage 10
                set maximum-bandwidth-percentage 10
            next
            edit 2
                set class-id 3
                set priority medium
                set guaranteed-bandwidth-percentage 30
                set maximum-bandwidth-percentage 40
            next
            edit 3
                set class-id 4
                set guaranteed-bandwidth-percentage 20
                set maximum-bandwidth-percentage 50
            next
        end
    next
end
```

**2.** On Spoke_1, schedule speed tests:

```
config system speed-test-schedule
    edit "H1_T11"
        set mode TCP
        set schedules "speed-test"
        set dynamic-server enable
        set ctrl-port 6000
        set server-port 7000
    next
    edit "H1_T22"
        set mode UDP
        set schedules "speed-test"
        set dynamic-server enable
        set ctrl-port 6000
        set server-port 7000
    next
end
```

<!-- page 1583 -->
Before starting the speed test on Spoke_1, route priorities are based on the received overlay priorities on both H1_T11 and H1_T22

```
HUB (root) (Interim)# get router info routing-table bgp
Routing table for VRF=0
B
        10.0.3.0/24 [200/0] via 172.31.0.65 (recursive via EDGE_T1 tunnel 10.0.0.20 [10]),
00:11:56
                                            (recursive via EDGE_T2 tunnel 172.31.0.65 [15]),
00:11:56, [1/0]
```

While the speed test is running on H1_T11 of Spoke_1, Spoke_1 will constantly embed out-of SLA overlay priority into probes on H1_T11 and send them to the hub. Then the Hub updates route priorities accordingly and detours hub-to-spoke traffic to H1_T22 to avoid the impact on speed test of H1_T11. EDGE_T2 is preferred, and the EDGE_T1 priority changed from 10 to 20.

```
HUB (root) (Interim)# get router info routing-table
                                                    bgp
Routing table for VRF=0Routing table for VRF=0
B
        10.0.3.0/24 [200/0] via 172.31.0.65 (recursive via EDGE_T2 tunnel 172.31.0.65 [15]),
00:03:49
                                            (recursive via EDGE_T1 tunnel 10.0.0.20 [20]),
00:03:49, [1/0]
```

During the speed test on H1_T22 of Spoke_1, Spoke_1 constantly embeds out-of SLA overlay priority into probes on H1_T22 and sends them to the hub. Then the Hub updates route priorities accordingly and detours hub-to-spoke traffic to H1_T11 to avoid the impact on speed test of H1_T22. EDGE_T1 is preferred, and the EDGE_T2 priority changed from 15 to 25.

```
HUB (root) (Interim)# get router info routing-table
                                                    bgp
Routing table for VRF=0
B
        10.0.3.0/24 [200/0] via 172.31.0.65 (recursive via EDGE_T1 tunnel 10.0.0.20 [10]),
00:04:06
                                                                 (recursive via EDGE_T2 tunnel
172.31.0.65 [25]), 00:04:06, [1/0]
```

Once speed test completes, the results are applied on child tunnels as egress-shaping-profile on the hub.

```
HUB (root) (Interim)# diagnose vpn tunnel
                                           list
list all ipsec tunnel in vd 0
------------------------------------------------------
name=EDGE_T1_0 ver=2 serial=22 172.31.1.1:0->172.31.3.1:0 nexthop=172.31.1.2 tun_id=10.0.0.20 tun_
id6=::10.0.0.31 status=up dst_mtu=1500 weight=1
.....
  dec: spi=9932cb6a esp=aes-gcm key=36
0819373cc74d0eb2dae8ac559519b756010fb42d2453b1c046429f8aad4d7dcbb507b990
       ah=null key=0
  enc: spi=dea67361 esp=aes-gcm key=36
c2ac45b9c1144d6728b5a7a542d1a35c86d018af35f6f661888dc39f771dc4820e2a40ff
       ah=null key=0
  dec:pkts/bytes=0/0, enc:pkts/bytes=3789/517724
  npu_flag=03 npu_rgwy=172.31.3.1 npu_lgwy=172.31.1.1 npu_selid=26 dec_npuid=1 enc_npuid=1 npu_
isaidx=719 npu_osaidx=39
egress traffic control:
        bandwidth=711495(kbps) lock_hit=0 default_class=2 n_active_class=3
        class-id=2
                        allocated-bandwidth=71149(kbps)
                                                               guaranteed-bandwidth=71149(kbps)
                        max-bandwidth=71149(kbps)
                                                       current-bandwidth=1(kbps)
                        priority=low
                                        forwarded_bytes=82K
                        dropped_packets=0
                                                dropped_bytes=0
        class-id=3
                        allocated-bandwidth=284597(kbps)
                                                               guaranteed-bandwidth=213448(kbps)
                        max-bandwidth=284597(kbps)
                                                       current-bandwidth=0(kbps)
                        priority=medium
                                                forwarded_bytes=0
                        dropped_packets=0
                                                dropped_bytes=0
        class-id=4
                        allocated-bandwidth=355747(kbps)
                                                               guaranteed-bandwidth=142298(kbps)
                        max-bandwidth=355747(kbps)
                                                       current-bandwidth=0(kbps)
                        priority=high
                                        forwarded_bytes=0
                        dropped_packets=0
                                                dropped_bytes=0
------------------------------------------------------
name=EDGE_T2_1 ver=2 serial=1c 172.31.1.5:0->172.31.3.5:0 nexthop=172.31.1.6 tun_id=172.31.0.65
tun_id6=::10.0.0.25 status=up dst_mtu=1500 weight=1
......
  dec: spi=9932cb69 esp=aes-gcm key=36
01842dbbe1fe98fc6503b491c0768a844d815074950589b48db8a9a00c7505e73a96dc84
       ah=null key=0
  enc: spi=dea67360 esp=aes-gcm key=36
c2e4cb1065325de7970d6f8edb3cac8829a33420ff79acedd6dcf4012e4614dd92d7b16b
       ah=null key=0
  dec:pkts/bytes=0/0, enc:pkts/bytes=3518/499252
  npu_flag=03 npu_rgwy=172.31.3.5 npu_lgwy=172.31.1.5 npu_selid=27 dec_npuid=1 enc_npuid=1 npu_
isaidx=718 npu_osaidx=40
egress traffic control:
        bandwidth=374876(kbps) lock_hit=0 default_class=2 n_active_class=3
        class-id=2
                        allocated-bandwidth=37487(kbps)
                                                               guaranteed-bandwidth=37487(kbps)
                        max-bandwidth=37487(kbps)
                                                       current-bandwidth=2(kbps)
                        priority=low
                                        forwarded_bytes=78K
                        dropped_packets=0
                                                dropped_bytes=0
        class-id=3
                        allocated-bandwidth=149950(kbps)
                                                               guaranteed-bandwidth=112462(kbps)
                        max-bandwidth=149950(kbps)
                                                       current-bandwidth=0(kbps)
                        priority=medium
                                                forwarded_bytes=0
                        dropped_packets=0
                                                dropped_bytes=0
        class-id=4
                        allocated-bandwidth=187438(kbps)
                                                               guaranteed-bandwidth=74975(kbps)
                        max-bandwidth=187438(kbps)
                                                       current-bandwidth=0(kbps)
                        priority=high
                                        forwarded_bytes=0
                        dropped_packets=0
                                                dropped_bytes=0
```

<!-- page 1585 -->
### Map SD-WAN member priorities to BGP MED attribute when spoke advertises routes using iBGP to hub

When a spoke advertises routes using iBGP to a hub, SD-WAN member priorities are mapped into the BGP multiple exit discriminator (MED) attribute using the following CLI commands:

```
config system sdwan
    config neighbor
        edit <bgp-peer-IP>
            set member <num_1> ... <num_n>
            set route-metric {preferable | priority}
            set health-check <health-check-name>
        next
    end
end
```

| **Option** | **Description** |
|---|---|
| `preferable` | Select neighbor based on its HC to match BGP preferable/unpreferable route_map. |
| `priority` | Select neighbor based on its members' priority-in-sla/priority-out-sla value. |

Routes to prefixes behind spokes are advertised by the SD-WAN hub to eBGP peers on an external network. The relative values of the BGP MED attribute for each hub are used to indicate to eBGP peers the more preferred paths, that is, the preferred hub used to route to spoke prefixes.

### Example

This example includes one spoke and two hubs:

- The spoke has two overlays to Hub-1 and Hub-2 respectively.

- BGP neighbors between the spoke and hubs are over loopback IP addresses

- SD-WAN is configured on the spoke.

<!-- page 1586 -->

**To configure and test the example:**

**1.** Configure Hub-1: The Hub-2 configuration is identical except for the `router-id`, which reflects the different loopback IP address. **a.** Configure SD-WAN:

```
config system sdwan
    set status enable
    config zone
        edit "overlay"
        next
    end
    config members
        edit 1
            set interface "EDGE_T1"
            set zone "overlay"
        next
        edit 2
            set interface "EDGE_T2"
            set zone "overlay"
        next
    end
    config health-check
        edit "Remote_HC"
            set detect-mode remote
            set sla-id-redistribute 1
            set members 1 2
            config sla
                edit 1
                    set link-cost-factor remote
                    set priority-in-sla 100
                    set priority-out-sla 200
                next
            end
        next
    end
end
```

<!-- page 1587 -->
The `priority-[in|out]-sla` settings are used if a spoke does not send a priority. This is used in legacy configurations where spokes only send in or out for the SLA status.

**b.** Configure BGP:

```
config router bgp
    set as 65001
    set router-id 172.31.0.1
                                    //172.31.0.2 for Hub-2
    set recursive-inherit-priority enable
    ...
    config neighbor-group
        edit "EDGE"
            set remote-as 65001
            set update-source "Loopback0"
            set route-reflector-client enable
        next
    end
    config neighbor-range
        edit 1
            set prefix 172.31.0.64 255.255.255.192
            set neighbor-group "EDGE"
        next
    end
    ...
end
```

**2.** Configure the spoke: **a.** Configure SD-WAN:

```
config system sdwan
    set status enable
    config zone
        edit "overlay"
        next
    end
    config members
        edit 4
            set interface "H1_T11"
            set zone "overlay"
            set source 172.31.0.65
            set priority-in-sla 50
            set priority-out-sla 100
        next
        edit 5
            set interface "H1_T22"
            set zone "overlay"
            set source 172.31.0.65
            set priority-in-sla 70
            set priority-out-sla 120
        next
        edit 7
            set interface "H2_T11"
            set zone "overlay"
            set source 172.31.0.65
            set priority-in-sla 60
            set priority-out-sla 110
        next
        edit 8
            set interface "H2_T22"
            set zone "overlay"
            set source 172.31.0.65
            set priority-in-sla 80
            set priority-out-sla 130
        next
    end
    config health-check
        edit "HUB"
            set server "172.31.100.100"
            set embed-measured-health enable
            set sla-id-redistribute 1
            set sla-fail-log-period 10
            set sla-pass-log-period 10
            set members 4 5 7 8
            config sla
                edit 1
                    set link-cost-factor latency
                    set latency-threshold 100
                next
            end
        next
    end
    config neighbor
        edit "172.31.0.1"
            set member 4 5
            set route-metric priority
            set health-check "HUB"
        next
        edit "172.31.0.2"
            set member 7 8
            set route-metric priority
            set health-check "HUB"
        next
    end
end
```

<!-- page 1589 -->
**b.** Configure BGP:

```
config router bgp
    set as 65001
    set router-id 172.31.0.65
    ...
    config neighbor
        edit "172.31.0.1"
            ......
            set remote-as 65001
            set update-source "Loopback0"
        next
        edit "172.31.0.2"
            ...
            set remote-as 65001
            set update-source "Loopback0"
        next
    end
    config network
        edit 1
            set prefix 10.0.3.0 255.255.255.0
        next
    end
    ...
end
```

The routes with MEDs are advertised to a router on the external network that establishes a BGP neighbor relationship with Hub-1 and Hub-2. When sending traffic destined for 10.0.3.0/24, the router on the external network will prefer to send traffic to the hub with the lower MED. **3.** All overlays are in SLA:

```
Spoke # diagnose sys sdwan health-check
Health Check(HUB):
Seq(4 H1_T11): state(alive), packet-loss(0.000%), latency(0.225), jitter(0.035), mos(4.404),
bandwidth-up(999998), bandwidth-dw(999997), bandwidth-bi(1999995), sla_map=0x1
Seq(5 H1_T22): state(alive), packet-loss(0.000%), latency(0.203), jitter(0.016), mos(4.404),
bandwidth-up(999998), bandwidth-dw(999998), bandwidth-bi(1999996), sla_map=0x1
Seq(7 H2_T11): state(alive), packet-loss(0.000%), latency(0.260), jitter(0.035), mos(4.404),
bandwidth-up(999997), bandwidth-dw(999997), bandwidth-bi(1999994), sla_map=0x1
Seq(8 H2_T22): state(alive), packet-loss(0.000%), latency(0.201), jitter(0.018), mos(4.404),
bandwidth-up(999998), bandwidth-dw(999998), bandwidth-bi(1999996), sla_map=0x1
```

When sending traffic destined for 10.0.3.0/24, the router on the external network will prefer to send traffic to Hub-1 with lower MED 50 over Hub-2 with higher MED 60. **a.** Check Hub-1 metric from the external network router:

```
External_Network_Router # get router info bgp neighbors 172.31.0.1 advertised-routes
VRF 0 BGP table version is 31, local router ID is 172.31.0.65
Status codes: s suppressed, d damped, h history, * valid, > best, i - internal
Origin codes: i - IGP, e - EGP, ? - incomplete
   Network
                       Next Hop
                                        Metric
                                                  LocPrf Weight RouteTag Path
*>i10.0.3.0/24
                    172.31.0.65
                                    50
                                                 100
                                                      32768
                                                                   0 i <-/->
Total number of prefixes 1
```

<!-- page 1590 -->
**b.** Check Hub-2 metric from the external network router:

```
External_Network_Router # get router info bgp neighbors 172.31.0.2 advertised-routes
VRF 0 BGP table version is 31, local router ID is 172.31.0.65
Status codes: s suppressed, d damped, h history, * valid, > best, i - internal
Origin codes: i - IGP, e - EGP, ? - incomplete
   Network
                       Next Hop
                                       Metric
                                                 LocPrf Weight RouteTag Path
*>i10.0.3.0/24
                    172.31.0.65
                                    60
                                                 100
                                                      32768
                                                                   0 i <-/->
Total number of prefixes 1
```

**4.** Verify that the metric updates when a link becomes out of SLA. When sending traffic destined for 10.0.3.0/24, the router on the external network will prefer to send traffic to Hub-2 with lower MED 60 over Hub-1 with higher MED 70.

```
# diagnose sys sdwan health-check
Health Check(HUB):
Seq(4 H1_T11): state(alive), packet-loss(0.000%), latency(120.225), jitter(0.037), mos(4.338),
bandwidth-up(999997), bandwidth-dw(999996), bandwidth-bi(1999993), sla_map=0x0
Seq(5 H1_T22): state(alive), packet-loss(0.000%), latency(0.203), jitter(0.015), mos(4.404),
bandwidth-up(999998), bandwidth-dw(999997), bandwidth-bi(1999995), sla_map=0x1
Seq(7 H2_T11): state(alive), packet-loss(0.000%), latency(0.249), jitter(0.026), mos(4.404),
bandwidth-up(999998), bandwidth-dw(999996), bandwidth-bi(1999994), sla_map=0x1
Seq(8 H2_T22): state(alive), packet-loss(0.000%), latency(0.205), jitter(0.018), mos(4.404),
bandwidth-up(999998), bandwidth-dw(999997), bandwidth-bi(1999995), sla_map=0x1
```

**a.** Check Hub-1 metric from the external network router:

```
External_Network_Router # get router info bgp neighbors 172.31.0.1 advertised-routes
VRF 0 BGP table version is 31, local router ID is 172.31.0.65
Status codes: s suppressed, d damped, h history, * valid, > best, i - internal
Origin codes: i - IGP, e - EGP, ? - incomplete
   Network
                       Next Hop
                                       Metric
                                                 LocPrf Weight RouteTag Path
*>i10.0.3.0/24
                    172.31.0.65
                                    70
                                                 100
                                                      32768
                                                                   0 i <-/->
Total number of prefixes 1
```

**b.** Check Hub-2 metric from the external network router:

```
External_Network_Router # get router info bgp neighbors 172.31.0.2 advertised-routes
VRF 0 BGP table version is 31, local router ID is 172.31.0.65
Status codes: s suppressed, d damped, h history, * valid, > best, i - internal
Origin codes: i - IGP, e - EGP, ? - incomplete
   Network
                       Next Hop
                                       Metric
                                                 LocPrf Weight RouteTag Path
*>i10.0.3.0/24
                    172.31.0.65
                                    60
                                                 100
                                                      32768
                                                                   0 i <-/->
Total number of prefixes 1
```

<!-- page 1591 -->
**5.** H1_T11 and H2_T11 are out of SLA. When sending traffic destined for 10.0.3.0/24, the router on the external network will prefer to send traffic to Hub-1 with lower MED 70 over Hub-2 with higher MED 80.

```
Spoke # diagnose sys sdwan
                            health-check
Health Check(HUB):
Seq(4 H1_T11): state(alive), packet-loss(0.000%), latency(120.194), jitter(0.011), mos(4.338),
bandwidth-up(999997), bandwidth-dw(999997), bandwidth-bi(1999994), sla_map=0x0
Seq(5 H1_T22): state(alive), packet-loss(0.000%), latency(0.191), jitter(0.008), mos(4.404),
bandwidth-up(999998), bandwidth-dw(999998), bandwidth-bi(1999996), sla_map=0x1
Seq(7 H2_T11): state(alive), packet-loss(0.000%), latency(120.235), jitter(0.029), mos(4.338),
bandwidth-up(999997), bandwidth-dw(999997), bandwidth-bi(1999994), sla_map=0x0
Seq(8 H2_T22): state(alive), packet-loss(0.000%), latency(0.215), jitter(0.016), mos(4.404),
bandwidth-up(999998), bandwidth-dw(999998), bandwidth-bi(1999996), sla_map=0x1
```

**a.** Check Hub-1 metric from the external network router:

```
External_Network_Router # get router info bgp neighbors 172.31.0.1 advertised-routes
VRF 0 BGP table version is 31, local router ID is 172.31.0.65
Status codes: s suppressed, d damped, h history, * valid, > best, i - internal
Origin codes: i - IGP, e - EGP, ? - incomplete
   Network
                       Next Hop
                                       Metric
                                                 LocPrf Weight RouteTag Path
*>i10.0.3.0/24
                    172.31.0.65
                                    70
                                                 100
                                                      32768
                                                                   0 i <-/->
Total number of prefixes 1
```

**b.** Check Hub-2 metric from the external network router:

```
External_Network_Router # get router info bgp neighbors 172.31.0.2 advertised-routes
VRF 0 BGP table version is 31, local router ID is 172.31.0.65
Status codes: s suppressed, d damped, h history, * valid, > best, i - internal
Origin codes: i - IGP, e - EGP, ? - incomplete
   Network
                       Next Hop
                                       Metric
                                                 LocPrf Weight RouteTag Path
*>i10.0.3.0/24
                    172.31.0.65
                                    80
                                                 100
                                                      32768
                                                                   0 i <-/->
Total number of prefixes 1
```

**6.** H1_T11, H2_T11, and H1_T22 are out of SLA. When sending traffic destined for 10.0.3.0/24, the router on the external network will prefer to send traffic to Hub-2 with lower MED 80 over Hub-1 with higher MED 100.

```
Spoke # diagnose sys sdwan
                            health-check
Health Check(HUB):
Seq(4 H1_T11): state(alive), packet-loss(0.000%), latency(120.199), jitter(0.016), mos(4.338),
bandwidth-up(999997), bandwidth-dw(999996), bandwidth-bi(1999993), sla_map=0x0
Seq(5 H1_T22): state(alive), packet-loss(0.000%), latency(120.190), jitter(0.012), mos(4.338),
bandwidth-up(999998), bandwidth-dw(999997), bandwidth-bi(1999995), sla_map=0x0
Seq(7 H2_T11): state(alive), packet-loss(0.000%), latency(120.251), jitter(0.022), mos(4.338),
bandwidth-up(999997), bandwidth-dw(999996), bandwidth-bi(1999993), sla_map=0x0
Seq(8 H2_T22): state(alive), packet-loss(0.000%), latency(0.211), jitter(0.014), mos(4.404),
bandwidth-up(999998), bandwidth-dw(999997), bandwidth-bi(1999995), sla_map=0x1
```

<!-- page 1592 -->
**a.** Check Hub-1 metric from the external network router:

```
External_Network_Router # get router info bgp neighbors 172.31.0.1 advertised-routes
VRF 0 BGP table version is 31, local router ID is 172.31.0.65
Status codes: s suppressed, d damped, h history, * valid, > best, i - internal
Origin codes: i - IGP, e - EGP, ? - incomplete
   Network
                       Next Hop
                                       Metric
                                                 LocPrf Weight RouteTag Path
*>i10.0.3.0/24
                    172.31.0.65
                                    100
                                                 100
                                                      32768
                                                                   0 i <-/->
Total number of prefixes 1
```

**b.** Check Hub-2 metric from the external network router:

```
External_Network_Router # get router info bgp neighbors 172.31.0.2 advertised-routes
VRF 0 BGP table version is 31, local router ID is 172.31.0.65
Status codes: s suppressed, d damped, h history, * valid, > best, i - internal
Origin codes: i - IGP, e - EGP, ? - incomplete
   Network
                       Next Hop
                                       Metric
                                                 LocPrf Weight RouteTag Path
*>i10.0.3.0/24
                    172.31.0.65
                                    80
                                                 100
                                                      32768
                                                                   0 i <-/->
Total number of prefixes 1
```

**7.** All of the overlays are out of SLA. When sending traffic destined for 10.0.3.0/24, the router on the external network will prefer to send traffic to Hub-1 with lower MED 100 over Hub-2 with higher MED 110.

```
Spoke # diagnose sys sdwan
                            health-check
Health Check(HUB):
Seq(4 H1_T11): state(alive), packet-loss(0.000%), latency(120.201), jitter(0.013), mos(4.338),
bandwidth-up(999997), bandwidth-dw(999997), bandwidth-bi(1999994), sla_map=0x0
Seq(5 H1_T22): state(alive), packet-loss(0.000%), latency(120.187), jitter(0.008), mos(4.338),
bandwidth-up(999998), bandwidth-dw(999998), bandwidth-bi(1999996), sla_map=0x0
Seq(7 H2_T11): state(alive), packet-loss(0.000%), latency(120.251), jitter(0.023), mos(4.338),
bandwidth-up(999997), bandwidth-dw(999997), bandwidth-bi(1999994), sla_map=0x0
Seq(8 H2_T22): state(alive), packet-loss(0.000%), latency(120.194), jitter(0.010), mos(4.338),
bandwidth-up(999998), bandwidth-dw(999998), bandwidth-bi(1999996), sla_map=0x0
```

**a.** Check Hub-1 metric from the external network router:

```
External_Network_Router # get router info bgp neighbors 172.31.0.1 advertised-routes
VRF 0 BGP table version is 31, local router ID is 172.31.0.65
Status codes: s suppressed, d damped, h history, * valid, > best, i - internal
Origin codes: i - IGP, e - EGP, ? - incomplete
   Network
                       Next Hop
                                       Metric
                                                 LocPrf Weight RouteTag Path
*>i10.0.3.0/24
                    172.31.0.65
                                    100
                                                 100
                                                      32768
                                                                   0 i <-/->
Total number of prefixes 1
```

<!-- page 1593 -->
**b.** Check Hub-2 metric from the external network router:

```
External_Network_Router # get router info bgp neighbors 172.31.0.2 advertised-routes
VRF 0 BGP table version is 31, local router ID is 172.31.0.65
Status codes: s suppressed, d damped, h history, * valid, > best, i - internal
Origin codes: i - IGP, e - EGP, ? - incomplete
   Network
                       Next Hop
                                       Metric
                                                 LocPrf Weight RouteTag Path
*>i10.0.3.0/24
                    172.31.0.65
                                    110
                                                 100
                                                      32768
                                                                   0 i <-/->
Total number of prefixes 1
```

### Adaptive Forward Error Correction

Forward Error Correction (FEC) is used to control and correct errors in data transmission by sending redundant data across the VPN in anticipation of dropped packets occurring during transit. The mechanism sends out *x* number of redundant packets for every *y* number of base packets.

Adaptive FEC considers link conditions and dynamically adjusts the FEC packet ratio.

- The FEC base and redundant packet relationship is dynamically adjusted based on changes to the network SLA metrics defined in the SD-WAN SLA health checks. For example, when there is no or low packet loss in the network, FEC can work on a low redundant level sending only one redundant packet for every 10 base packets. As packet loss increases, the number of redundant packets sent can rise accordingly.

- The ToS/DSCP value is taken into consideration when mapping the FEC profile. In the first round of matching, traffic will be matched against packet-loss, latency, and bandwidth. In the second round of matching, the ToS value and mask will be used. See ToS matching and negate options on adaptive FEC profiles on page 1604.

- Negate options allow users to match against the negative of a threshold. For example, negate packet-loss of 5% means any packet-loss less than 5% will be matched. See ToS matching and negate options on adaptive FEC profiles on page 1604.

- FEC can be applied only to streams that are sensitive to packet loss. For Example, policies that allow the UDP based VoIP protocol can enable FEC, while TCP based traffic policies do not. This reduces unnecessary bandwidth consumption by FEC.

- FEC parity packets can be sent in a secondary overlay tunnel that is associated with the same destination as the overlay tunnel. See Use secondary tunnel for FEC redundant parity packets on page 1611.

- In 8.0.0 and later, FEC can be offloaded to the NPU. This requires both the sending and receiving FortiGates to be on 8.0.0 or later.

NPU offload and anti-replay should not be used at the same time when FEC is enabled.

<!-- page 1594 -->

### Basic example

In this example, an IPsec tunnel is configured between two FortiGates that have FEC enabled and supporting configuration to protect traffic that egresses FortiGate A and ingresses FortiGate B. The tunnel is an SD-WAN zone, and an SLA health-check is used to monitor the quality of the VPN overlay. The intention is to apply FEC to UDP traffic that is passing through the VPN overlay, while allowing all other traffic to pass through without FEC. An FEC profile is configured to adaptively increase redundant levels if the link quality exceeds a 10% packet loss threshold, or the bandwidth exceeds 950 Mbps.

The DMZ interface and IPsec tunnel vd1-p1 are SD-WAN members. FEC is enabled on vd1-p1, and health-check works on vd1-p1.

**To configure the FortiGates:**

**1.** On FortiGate A, enable FEC for egress traffic and NPU offloading on the IPsec tunnel vd1-p1:

```
config vpn ipsec phase1-interface
    edit "vd1-p1"
        set npu-offload enable
        set fec-egress enable
    next
end
```

**2.** On FortiGate B, enable FEC for ingress traffic and NPU offloading on the IPsec tunnel vd1-p1:

```
config vpn ipsec phase1-interface
    edit "vd1-p1"
        set npu-offload enable
        set fec-ingress enable
    next
end
```

**3.** On FortiGate A, configure SD-WAN: The VPN overlay member (vd1-p1) must be included in the health-check and configured as the higher priority member in the SD-WAN rule.

```
config system sdwan
    set status enable
    config zone
        edit "virtual-wan-link"
        next
    end
    config members
        edit 1
            set interface "dmz"
            set gateway 172.16.208.2
        next
        edit 2
            set interface "vd1-p1"
        next
    end
    config health-check
        edit "1"
            set server "2.2.2.2"
            set members 2
            config sla
                edit 1
                next
            end
        next
    end
    config service
        edit 1
            set name "1"
            set dst "all"
            set src "172.16.205.0"
            set priority-members 2 1
        next
    end
end
```

<!-- page 1595 -->
**4.** On FortiGate A, create a policy to specify performing FEC on UDP traffic, and a policy for other traffic:

```
config firewall policy
    edit 1
        set srcintf "port5"
        set dstintf "virtual-wan-link"
        set action accept
        set srcaddr "172.16.205.0"
        set dstaddr "all"
        set schedule "always"
        set service "ALL_UDP"
        set fec enable
    next
    edit 2
        set srcintf "any"
        set dstintf "any"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set fec enable
    next
end
```

**5.** On FortiGate A, configure FEC mapping to bind network SLA metrics and FEC base and redundant packets:

<!-- page 1596 -->

```
config vpn ipsec fec
    edit "m1"
        config mappings
            edit 1
                set base 8
                set redundant 2
                set packet-loss-threshold 10
            next
            edit 2
                set base 9
                set redundant 3
                set bandwidth-up-threshold 950000
            next
        end
    next
end
```

The mappings are matched from top to bottom: packet loss greater than 10% with eight base and two redundant packets, and then uploading bandwidth greater than 950 Mbps with nine base and three redundant packets. **6.** On FortiGate A, apply the FEC mappings on vd1-p1:

```
config vpn ipsec phase1-interface
    edit "vd1-p1"
        set fec-health-check "1"
        set fec-mapping-profile "m1"
        set fec-base 10
        set fec-redundant 1
    next
end
```

The FEC base and redundant values are used when the link quality has not exceeded the limits specified in the FEC profile mapping. If `fec-codec` is set to `xor` the base and redundant packet values will not be updated.

**To verify the results:**

**1.** Send TCP and UDP traffic from PC1 to PC2, then check the sessions on FortiGate A:

```
# diagnose sys session list
session info: proto=6 proto_state=01 duration=12 expire=3587 timeout=3600 flags=00000000
socktype=0 sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ vlan_cos=0/255
state=may_dirty npu
statistic(bytes/packets/allow_err): org=112/2/1 reply=112/2/1 tuples=2
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0
orgin->sink: org pre->post, reply pre->post dev=15->102/102->15 gwy=172.16.209.2/172.16.205.11
hook=pre dir=org act=noop 172.16.205.11:39176->10.1.100.22:5001(0.0.0.0:0)
hook=post dir=reply act=noop 10.1.100.22:5001->172.16.205.11:39176(0.0.0.0:0)
pos/(before,after) 0/(0,0), 0/(0,0)
misc=0 policy_id=2 pol_uuid_idx=719 auth_info=0 chk_client_info=0 vd=0
serial=00020f7a tos=ff/ff app_list=0 app=0 url_cat=0
sdwan_mbr_seq=2 sdwan_service_id=1
rpdb_link_id=ff000001 rpdb_svc_id=0 ngfwid=n/a
npu_state=0x5000c00
npu info: flag=0x82/0x81, offload=8/8, ips_offload=0/0, epid=249/74, ipid=74/86,
vlan=0x0000/0x0000
vlifid=74/249, vtag_in=0x0000/0x0001 in_npu=1/1, out_npu=1/1, fwd_en=0/0, qid=5/5
session info: proto=17 proto_state=01 duration=396 expire=3591 timeout=3600 refresh_dir=both
flags=00000000 socktype=0 sockport=0 av_idx=0 use=3
origin-shaper=
reply-shaper=
per_ip_shaper=
class_id=0 ha_id=0 policy_dir=0 tunnel=/ tun_id=0.0.0.0/10.0.0.1 vlan_cos=0/255
state=may_dirty npu
statistic(bytes/packets/allow_err): org=100366/67/1 reply=0/0/0 tuples=2
tx speed(Bps/kbps): 0/0 rx speed(Bps/kbps): 0/0
orgin->sink: org pre->post, reply pre->post dev=15->102/102->15 gwy=172.16.209.2/0.0.0.0
hook=pre dir=org act=noop 172.16.205.11:49052->10.1.100.22:5001(0.0.0.0:0)
hook=post dir=reply act=noop 10.1.100.22:5001->172.16.205.11:49052(0.0.0.0:0)
misc=0 policy_id=2 pol_uuid_idx=593 auth_info=0 chk_client_info=0 vd=0
serial=000210fa tos=ff/ff app_list=0 app=0 url_cat=0
sdwan_mbr_seq=2 sdwan_service_id=1
rpdb_link_id=00000000 ngfw_id=n/a duplicaton_id=0
npu_state=0x000c00 ofld-O ofld-R
npu info: flag=0x81/0x82, offload=9/9, ips_offload=0/0, epid=129/3910, ipid=3942/129,
vlan=0x0001/0x0000
vlifid=3942/129, vtag_in=0x0001/0x0000 in_npu=1/1, out_npu=1/1, fwd_en=0/0, qid=10/10, ha_
divert=0/0
hrx info: valid=1/1, qid=11/11, npuid=1/1, sublink=1/1
```

<!-- page 1597 -->
Non-FEC protected TCP traffic is offloaded, while FEC protected UDP traffic is not offloaded **2.** On FortiGate A, check the health-check result and the corresponding FEC base and redundant packets:

```
# diagnose sys sdwan health-check
Health Check(1):
Seq(2 vd1-p1): state(alive), packet-loss(0.000%) latency(0.168), jitter(0.021), bandwidth-up
(999999), bandwidth-dw(999998), bandwidth-bi(1999997) sla_map=0x1
```

Because bandwidth-up is more than 950000kbps, base and redundant are set to 9 and 3:

```
# diagnose vpn tunnel fec vd1-p1
egress:
    enabled=1 base=9 redundant=3 codec=0 timeout=10(ms)
    encode=6621 encode_timeout=6621 encode_fail=0
    tx_data=6880 tx_parity=18601
ingress:
    enabled=0 timeout=0(ms)
    fasm_cnt=0 fasm_full=0
    ipsec_fec_chk_fail=0 complete=0
    rx_data=0 rx_parity=0
    recover=0 recover_timeout=0 recover_fail=0
    rx=0 rx_fail=0
```

<!-- page 1598 -->
**3.** Make packet loss more than 10%, then check the health-check result and the corresponding FEC base and redundant packets again on FortiGate A:

```
# diagnose sys sdwan
                      health-check
Health Check(1):
Seq(2 vd1-p1): state(alive), packet-loss(15.000%) latency(0.168), jitter(0.017), bandwidth-up
(999999), bandwidth-dw(999998), bandwidth-bi(1999997) sla_map=0x0
```

Because packet loss is more than 10%, entry one in FEC mapping is first matched, and base and redundant are set to 8 and 2:

```
# diagnose vpn tunnel fec
                           vd1-p1
egress:
    enabled=1 base=8 redundant=2 codec=0 timeout=10(ms)
    encode=6670 encode_timeout=6670 encode_fail=0
    tx_data=6976 tx_parity=18748
ingress:
    enabled=0 timeout=0(ms)
    fasm_cnt=0 fasm_full=0
    ipsec_fec_chk_fail=0 complete=0
    rx_data=0 rx_parity=0
    recover=0 recover_timeout=0 recover_fail=0
    rx=0 rx_fail=0
```

### ToS-based SD-WAN duplication matching

Duplication rules support matching traffic based on ToS (Type of Service), enabling more precise control.

The `config duplication` command includes the following relevant options:

```
config system sdwan
   config duplication
       edit 1
           ...
           set tos <8bit hex value>
           set tos-mask <8bit hex value>
        next
    end
end
```

| **Option** | **Description** |
|---|---|
| `tos <8bit hex value>` | Type of service bit pattern. The 8bit hex value is the bit pattern to match after applying `tos-mask`. |
| `tos-mask <8bit hex value>` | Type of service evaluated bits. The 8bit hex value is the bit mask of bytes to compare to ToS. |

<!-- page 1599 -->

### Example

This example demonstrates how to configure duplication and de-duplication rules that match traffic based on ToS 0x77.

FGT_A is configured with a zone (zone1) that allows a maximum of four zone members (dmz, vd1-p1, agg1, and vlan100) to perform duplication on packets with ToS 0x77.

FGT_B is configured with a zone (virtual-wan-link) that allows four zone members (dmz, vd1-p1, agg1, and vlan100) to perform de-duplication on packets with ToS 0x77.

**Configuring duplication on FGT_A**

**To configure duplication on FGT_A:**

**1.** On FGT_A, enable SD-WAN, set a duplication maximum, create a zone with four members, and create a duplication rule for ToS 0x77: A duplication rule is defined to only match packets with ToS 0x77.

```
config system sdwan
    set status enable
    set duplication-max-num 4
    config zone
        edit "virtual-wan-link"
        next
        edit "zone1"
        next
    end
    config members
        edit 1
            set interface "dmz"
            set zone "zone1"
            set gateway 172.16.208.2
            set gateway6 2000:172:16:208::2
        next
        edit 2
            set interface "vd1-p1"
            set zone "zone1"
        next
        edit 3
            set interface "agg1"
            set zone "zone1"
            set gateway 172.16.203.2
            set gateway6 2000:172:16:203::2
        next
        edit 4
            set interface "vlan100"
            set zone "zone1"
            set gateway 172.16.206.2
            set gateway6 2000:172:16:206::2
        next
    end
    config duplication
        edit 1
            set srcaddr "172.16.205.0"
            set dstaddr "172.16.202.0"
            set srcaddr6 "2000:172:16:205::"
            set dstaddr6 "2000:172:16:202::"
            set srcintf "port5"
            set dstintf "zzzzzzzzzzzz"
            set service "PING" "PING6"
            set tos 0x77
            set tos-mask 0xff
            set packet-duplication force
        next
    end
end
```

<!-- page 1600 -->
**2.** Configure IPv4 and IPv6 routes on members of zone1:

```
  config router static
     ...
     edit 2
         set distance 1
         set sdwan-zone "virtual-wan-link" "zone1"
     next
  end
  config router static6
     ...
     edit 2
         set distance 1
         set sdwan-zone "virtual-wan-link" "zone1"
    next
end
```

<!-- page 1601 -->
**3.** Check IPv4 and IPv6 routing on which duplication relies:

```
get router info routing-table static
Routing table for VRF=0
S*
        0.0.0.0/0 [1/0] via 172.16.203.2, agg1, [1/0]
                        [1/0] via 172.16.206.2, vlan100, [1/0]
                        [1/0] via 172.16.208.2, dmz, [1/0]
                        [1/0] via vd1-p1 tunnel 172.16.209.2, [1/0]
FGT_A (root) (Interim)# get router info6 routing-table static
Routing table for VRF=0
S*
        ::/0 [1/0] via vd1-p1 tunnel ::172.16.209.2, 23:20:44, [1024/0]
                [1/0] via 2000:172:16:203::2, agg1, 23:20:44, [1024/0]
                [1/0] via 2000:172:16:206::2, vlan100, 23:20:44, [1024/0]
                [1/0] via 2000:172:16:208::2, dmz, 23:20:44, [1024/0]
```

**4.** Perform IPv4 and IPv6 ping with ToS 0x00 from PC to server to confirm duplication doesn't occur because duplication rule only matches ToS 0x77:

```
~$ ping 172.16.202.2 -Q 0x00
PING 172.16.202.2 (172.16.202.2) 56(84) bytes of data.
64 bytes from 172.16.202.2: icmp_seq=1 ttl=253 time=0.480 ms
64 bytes from 172.16.202.2: icmp_seq=2 ttl=253 time=0.307 ms
64 bytes from 172.16.202.2: icmp_seq=3 ttl=253 time=0.158 ms
64 bytes from 172.16.202.2: icmp_seq=4 ttl=253 time=0.168 ms
^C
--- 172.16.202.2 ping statistics ---
4 packets transmitted, 4 received, 0% packet loss, time 3059ms
rtt min/avg/max/mdev = 0.158/0.278/0.480/0.131 ms
~$ ping 2000:172:16:202::2 -Q 0x00
PING 2000:172:16:202::2(2000:172:16:202::2) 56 data bytes
64 bytes from 2000:172:16:202::2: icmp_seq=1 ttl=62 time=0.699 ms
64 bytes from 2000:172:16:202::2: icmp_seq=2 ttl=62 time=0.416 ms
64 bytes from 2000:172:16:202::2: icmp_seq=3 ttl=62 time=0.178 ms
64 bytes from 2000:172:16:202::2: icmp_seq=4 ttl=62 time=0.179 ms
^C
--- 2000:172:16:202::2 ping statistics ---
4 packets transmitted, 4 received, 0% packet loss, time 3051ms
rtt min/avg/max/mdev = 0.178/0.368/0.699/0.214 ms
```

**5.** Perform IPv4 and IPv6 ping with ToS 0x77 from PC to server to confirm duplication occurs:

```
~$ ping 172.16.202.2 -Q 0x77
PING 172.16.202.2 (172.16.202.2) 56(84) bytes of data.
64 bytes from 172.16.202.2: icmp_seq=1 ttl=253 time=0.609 ms
64 bytes from 172.16.202.2: icmp_seq=1 ttl=253 time=0.609 ms (DUP!)
64 bytes from 172.16.202.2: icmp_seq=1 ttl=253 time=0.609 ms (DUP!)
64 bytes from 172.16.202.2: icmp_seq=1 ttl=253 time=0.609 ms (DUP!)
64 bytes from 172.16.202.2: icmp_seq=2 ttl=253 time=0.512 ms
64 bytes from 172.16.202.2: icmp_seq=2 ttl=253 time=0.512 ms (DUP!)
64 bytes from 172.16.202.2: icmp_seq=2 ttl=253 time=0.512 ms (DUP!)
64 bytes from 172.16.202.2: icmp_seq=2 ttl=253 time=0.512 ms (DUP!)
^C
--- 172.16.202.2 ping statistics ---
2 packets transmitted, 2 received, +6 duplicates, 0% packet loss, time 1005ms
rtt min/avg/max/mdev = 0.512/0.560/0.609/0.053 ms
~$ ping 2000:172:16:202::2 -Q 0x77
PING 2000:172:16:202::2(2000:172:16:202::2) 56 data bytes
64 bytes from 2000:172:16:202::2: icmp_seq=1 ttl=62 time=0.551 ms
64 bytes from 2000:172:16:202::2: icmp_seq=1 ttl=62 time=0.551 ms (DUP!)
64 bytes from 2000:172:16:202::2: icmp_seq=1 ttl=62 time=0.551 ms (DUP!)
64 bytes from 2000:172:16:202::2: icmp_seq=1 ttl=62 time=0.551 ms (DUP!)
64 bytes from 2000:172:16:202::2: icmp_seq=2 ttl=62 time=0.429 ms
64 bytes from 2000:172:16:202::2: icmp_seq=2 ttl=62 time=0.429 ms (DUP!)
64 bytes from 2000:172:16:202::2: icmp_seq=2 ttl=62 time=0.429 ms (DUP!)
64 bytes from 2000:172:16:202::2: icmp_seq=2 ttl=62 time=0.429 ms (DUP!)
^C
--- 2000:172:16:202::2 ping statistics ---
2 packets transmitted, 2 received, +6 duplicates, 0% packet loss, time 1010ms
rtt min/avg/max/mdev = 0.429/0.490/0.551/0.061 ms
```

<!-- page 1602 -->
**Configuring de-duplication on FGT_B**

**To configure de-duplication on FGT_B:**

**1.** On FGT_B, enable SD-WAN, define zone members, and define a de-duplication rule: A de-duplication rule is defined to only match packets with ToS 0x77.

```
config system sdwan
    set status enable
    config zone
        edit "virtual-wan-link"
        next
    end
    config members
        edit 1
            set interface "dmz"
            set gateway 172.16.208.1
            set gateway6 2000:172:16:208::1
        next
        edit 2
            set interface "vd1-p1"
        next
        edit 3
            set interface "agg1"
            set gateway 172.16.203.1
            set gateway6 2000:172:16:203::1
        next
        edit 4
            set interface "vlan100"
            set gateway 172.16.206.1
            set gateway6 2000:172:16:206::1
        next
    end
    config duplication
        edit 1
            set srcaddr "172.16.205.0"
            set dstaddr "172.16.202.0"
            set srcaddr6 "2000:172:16:205::"
            set dstaddr6 "2000:172:16:202::"
            set srcintf "virtual-wan-link"
            set dstintf "port5"
            set service "PING" "PING6"
            set tos 0x77
            set tos-mask 0xff
            set packet-de-duplication enable
        next
    end
end
```

<!-- page 1603 -->
**2.** Perform an IPv4 and IPv6 ping with ToS 0x77 from PC to server to show that de-duplication occurs on FGT_ B:

```
~$ ping 172.16.202.2 -Q 0x77
PING 172.16.202.2 (172.16.202.2) 56(84) bytes of data.
64 bytes from 172.16.202.2: icmp_seq=1 ttl=253 time=0.587 ms
64 bytes from 172.16.202.2: icmp_seq=2 ttl=253 time=0.451 ms
64 bytes from 172.16.202.2: icmp_seq=3 ttl=253 time=0.458 ms
64 bytes from 172.16.202.2: icmp_seq=4 ttl=253 time=0.428 ms
64 bytes from 172.16.202.2: icmp_seq=5 ttl=253 time=0.437 ms
^C
--- 172.16.202.2 ping statistics ---
5 packets transmitted, 5 received, 0% packet loss, time 4074ms
rtt min/avg/max/mdev = 0.428/0.472/0.587/0.059 ms
~$ ping 2000:172:16:202::2 -Q 0x77
PING 2000:172:16:202::2(2000:172:16:202::2) 56 data bytes
64 bytes from 2000:172:16:202::2: icmp_seq=1 ttl=62 time=0.758 ms
64 bytes from 2000:172:16:202::2: icmp_seq=2 ttl=62 time=0.420 ms
64 bytes from 2000:172:16:202::2: icmp_seq=3 ttl=62 time=0.421 ms
64 bytes from 2000:172:16:202::2: icmp_seq=4 ttl=62 time=0.400 ms
64 bytes from 2000:172:16:202::2: icmp_seq=5 ttl=62 time=0.426 ms
^C
--- 2000:172:16:202::2 ping statistics ---
5 packets transmitted, 5 received, 0% packet loss, time 4090ms
rtt min/avg/max/mdev = 0.400/0.485/0.758/0.136 ms
```

<!-- page 1604 -->
### ToS matching and negate options on adaptive FEC profiles

Adaptive FEC can take the ToS/DSCP value into consideration when mapping the FEC profile. In the first round of matching, traffic will be matched against packet-loss, latency, and bandwidth. In the second round of matching, the TOS value and mask will be used.

Negate options allow users to match against the negative of a threshold. For example, negate packet-loss of 5% means any packet-loss less than 5% will be matched.

For more information about how to configure ToS value and netmask and how it maps to DSCP values, please see Configuring SD-WAN rules.

**To configure ToS matching:**

```
config vpn ipsec fec
    edit <name>
        config mappings
            edit <id>
                config tos
                    edit <id>
                        set tos <value>
                        set tos-mask <value>
                        set base <value>
                        set redundant <value>
                    next
                end
            next
        end
    next
end
```

| **Command** | **Description** |
|---|---|
| tos <value> | Type of service bit pattern (0x00 - 0xFF). |
| tos-mask <value> | Type of service evaluated bits (0x01 - 0xFF). |
| base <value> | Number of base FEC packets (1 - 40). |
| redundant <value> | Number of redundant FEC packets (0 - 20). |

**To configure negate options:**

```
config vpn ipsec fec
    edit <name>
        config mappings
            edit <id>
                set packet-loss-threshold-negate {enable | disable}
                set latency-threshold-negate {enable | disable}
                set bandwidth-up-threshold-negate {enable | disable}
                set bandwidth-down-threshold-negate {enable | disable}
                set bandwidth-bi-threshold-negate {enable | disable}
            next
        end
    next
end
```

<!-- page 1605 -->
| **Command** | **Description** |
|---|---|
| packet-loss-threshold-negate {enable \| disable} | Negate packet loss threshold (default = disable). |
| latency-threshold-negate {enable \| disable} | Negate latency threshold (default = disable). |
| bandwidth-up-threshold- negate {enable \| disable} | Negate up bandwidth threshold (default = disable). |
| bandwidth-down-threshold- negate {enable \| disable} | Negate down bandwidth threshold (default = disable). |
| bandwidth-bi-threshold- negate {enable \| disable} | Negate bi-bandwidth threshold (default = disable). |

### Example

In this single-hub SD-WAN deployment, the spoke has defined a performance health-check targeting the HC Server behind the Hub. Adaptive FEC is configured based on the health-checks using the following criteria:

|  | **Health Check** | **Matching tos** **0x01 mask 0xff** | **Matching tos** **0x02 mask 0xff** | **Not matching either** **traffic class** |
|---|---|---|---|---|
| Rule 1 | Packet-loss is above the threshold of 5% | Apply base 5 redundant 1 | Apply base 5 redundant 2 | Apply default base 11 redundant 1 |
| Rule 2 | Latency is less than the threshold of 20ms | Apply base 6 redundant 1 | Apply base 6 redundant 2 | Apply default base 12 redundant 2 |
| Rule 3 | Available upstream bandwidth is more than 50Mbps | Apply base 7 redundant 1 | Apply base 7 redundant 2 | Apply default base 13 redundant 3 |

<!-- page 1606 -->

| **Health Check** | **Matching tos** **0x01 mask 0xff** | **Matching tos** **0x02 mask 0xff** | **Not matching either** **traffic class** |
|---|---|---|---|

| Rule 4 | Packet-loss is below the threshold of 5% | Do not send any redundant packets |
|---|---|---|

The rules are examined in the order that they are configured.

**To configure the spoke:**

**1.** Configure SD-WAN:

```
config system sdwan
    set status enable
    config zone
        edit "virtual-wan-link"
        next
        edit "overlay"
        next
        edit "underlay"
        next
    end
    config members
        ...
        edit 3
            set interface "H1_T11"
            set zone "overlay"
            set source 172.31.0.65
        next
        ...
    end
    config health-check
        edit "HUB"
            set server "172.31.100.100"
            set update-static-route disable
            set members 3
            config sla
                edit 1
                next
            end
        next
    end
    config service
        edit 1
            set dst "CORP_LAN"
            set priority-members 3
        next
    end
end
```

**2.** Configure VPN:

<!-- page 1607 -->

```
config vpn ipsec fec
    edit "fec_mapping"
        config mappings
            edit 1
                set base 11
                set redundant 1
                set packet-loss-threshold 5
                config tos
                    edit 1
                        set tos 0x01
                        set tos-mask 0xff
                        set base 5
                        set redundant 1
                    next
                    edit 2
                        set tos 0x02
                        set tos-mask 0xff
                        set base 5
                        set redundant 2
                    next
                end
            next
            edit 2
                set base 12
                set redundant 2
                set latency-threshold 20
                config tos
                    edit 1
                        set tos 0x01
                        set tos-mask 0xff
                        set base 6
                        set redundant 1
                    next
                    edit 2
                        set tos 0x02
                        set tos-mask 0xff
                        set base 6
                        set redundant 2
                    next
                end
            next
            edit 3
                set base 13
                set redundant 3
                set bandwidth-up-threshold 50000
                config tos
                    edit 1
                        set tos 0x01
                        set tos-mask 0xff
                        set base 7
                        set redundant 1
                    next
                    edit 2
                        set tos 0x02
                        set tos-mask 0xff
                        set base 7
                        set redundant 2
                    next
                end
            next
            edit 4
                set base 40
                set redundant 0
                set packet-loss-threshold 5
                set packet-loss-threshold-negate enable
            next
        end
    next
end
config vpn ipsec phase1-interface
    edit "H1_T11"
        ...
        set fec-egress enable
        set fec-codec rs
        set fec-health-check "HUB"
        set fec-mapping-profile "fec_mapping"
        ...
    next
end
```

<!-- page 1608 -->
**3.** Configure a firewall policy:

```
config firewall policy
    edit 1
       ...
        set fec enable
    next
end
```

**To configure the hub:**

```
config vpn ipsec phase1-interface
    edit "EDGE_T1"
        ...
        set fec-ingress enable
        ...
    next
end
```

<!-- page 1609 -->
**To test the configuration:**

**1.** Check SD-WAN metrics on H1_T11 and the applied FEC settings: In this first scenario, the first 3 rules were not matched. Therefore, the 4th rule implies that no redundant packets are sent.

```
Branch1_A_FGT (root) (Interim)# diagnose sys sdwan health-check
Health Check(HUB):
Seq(3 H1_T11): state(alive), packet-loss(0.000%), latency(30.247), jitter(0.016), mos(4.389),
custom_profile(0.000), bandwidth-up(49758), bandwidth-dw(89990), bandwidth-bi(139748), sla_
map=0x0
Branch1_A_FGT# diagnose vpn
                             tunnel
                                     fec
                                          H1_T11
egress:
         enabled=1
        base=40 redundant=0 codec=0 timeout=10(ms)
        encode=0 encode_timeout=0 encode_fail=0
        tx_data=0 tx_parity=0
        total_tx_data=0 total_tx_parity=0
ingress: enabled=0
        timeout=0(ms) fasm_cnt=0 fasm_full=0
        ipsec_fec_chk_fail=0 complete=0
        recover=0 recover_timeout=0 recover_fail=0
        rx_data=0 rx_parity=0
        rx=0 rx_fail=0
```

**2.** Make the available upstream bandwidth more than 50M by decreasing traffic on H1_T11, then check the applied FEC settings. The third rule is matched:

```
# diagnose sys sdwan health-check
Health Check(HUB):
Seq(3 H1_T11): state(alive), packet-loss(0.000%), latency(30.234), jitter(0.022), mos(4.389),
custom_profile(0.000), bandwidth-up(63244), bandwidth-dw(89993), bandwidth-bi(153237), sla_
map=0x0
Branch1_A_FGT (root) (Interim)# diagnose vpn
                                              tunnel
                                                     fec
                                                          H1_T11
egress:
         enabled=1
        base=13 redundant=3 codec=0 timeout=10(ms)
        encode=0 encode_timeout=0 encode_fail=0
        tx_data=0 tx_parity=0
        tos/mask=0x01/0xFF:
                base=7 redundant=1
                encode=0 encode_timeout=0 encode_fail=0
                tx_data=0 tx_parity=0
        tos/mask=0x02/0xFF:
                base=7 redundant=2
                encode=0 encode_timeout=0 encode_fail=0
                tx_data=0 tx_parity=0
        total_tx_data=0 total_tx_parity=0
ingress: enabled=0
        timeout=0(ms) fasm_cnt=0 fasm_full=0
        ipsec_fec_chk_fail=0 complete=0
        recover=0 recover_timeout=0 recover_fail=0
        rx_data=0 rx_parity=0
        rx=0 rx_fail=0
```

<!-- page 1610 -->
**3.** Make latency on H1_T11 less than 20ms, then check the applied FEC settings again. Both the latency and upstream bandwidth are above the threshold, so because rule 2 comes first, rule 2 is applied:

```
# diagnose sys sdwan
                      health-check
Health Check(HUB):
Seq(3 H1_T11): state(alive), packet-loss(0.000%), latency(0.247), jitter(0.027), mos(4.404),
custom_profile(0.000), bandwidth-up(89999), bandwidth-dw(89997), bandwidth-bi(179996), sla_
map=0x1
Branch1_A_FGT (root) (Interim)# diagnose vpn
                                              tunnel
                                                     fec
                                                          H1_T11
egress:
         enabled=1
        base=12 redundant=2 codec=0 timeout=10(ms)
        encode=0 encode_timeout=0 encode_fail=0
        tx_data=0 tx_parity=0
        tos/mask=0x01/0xFF:
                base=6 redundant=1
                encode=0 encode_timeout=0 encode_fail=0
                tx_data=0 tx_parity=0
        tos/mask=0x02/0xFF:
                base=6 redundant=2
                encode=0 encode_timeout=0 encode_fail=0
                tx_data=0 tx_parity=0
        total_tx_data=0 total_tx_parity=0
ingress: enabled=0
        timeout=0(ms) fasm_cnt=0 fasm_full=0
        ipsec_fec_chk_fail=0 complete=0
        recover=0 recover_timeout=0 recover_fail=0
        rx_data=0 rx_parity=0
        rx=0 rx_fail=0
```

**4.** Make packet-loss on H1_T11 more than 5%, then check the applied FEC settings again. All 3 rules match since health checks are above the threshold, so because rule 1 comes first, rule 1 is applied.

```
# diagnose sys sdwan
                      health-check
Health Check(HUB):
Seq(3 H1_T11): state(alive), packet-loss(6.000%), latency(0.254), jitter(0.029), mos(4.401),
custom_profile(0.000), bandwidth-up(89999), bandwidth-dw(89997), bandwidth-bi(179996), sla_
map=0x0
Branch1_A_FGT (root) (Interim)# diagnose vpn
                                              tunnel
                                                     fec
                                                          H1_T11
egress:
         enabled=1
        base=11 redundant=1 codec=0 timeout=10(ms)
        encode=0 encode_timeout=0 encode_fail=0
        tx_data=0 tx_parity=0
        tos/mask=0x01/0xFF:
                base=5 redundant=1
                encode=0 encode_timeout=0 encode_fail=0
                tx_data=0 tx_parity=0
        tos/mask=0x02/0xFF:
                base=5 redundant=2
                encode=0 encode_timeout=0 encode_fail=0
                tx_data=0 tx_parity=0
        total_tx_data=0 total_tx_parity=0
ingress: enabled=0
        timeout=0(ms) fasm_cnt=0 fasm_full=0
        ipsec_fec_chk_fail=0 complete=0
        recover=0 recover_timeout=0 recover_fail=0
        rx_data=0 rx_parity=0
        rx=0 rx_fail=0
```

<!-- page 1611 -->
### Use secondary tunnel for FEC redundant parity packets

In the original implementation of adaptive FEC, FEC parity packets are sent inside the same overlay tunnel. However, the parity packets are susceptible to being dropped at the same rate as other VPN packets.

This enhancement to adaptive FEC introduces the capability to send FEC parity packets in a secondary overlay tunnel that is associated with the same destination. The following setting can be configured on the primary tunnel that requires parity packets to be sent on a redundant tunnel:

```
config vpn ipsec phase1-interface
    edit <tunnel>
        set fec-separate-redundant-tunnel enable
    next
end
```

The redundant tunnel must have the same destination `location-id` as the original tunnel.

### Example

In the following example, a VPN Hub (FGTD) is configured as a dialup VPN gateway. A spoke has two underlays going to different ISPs, where the primary (port1) has 10G bandwidth and the secondary (port9) has 1G bandwidth. Two tunnels are established from the Spoke to the Hub over the two underlays. The intention is to send data over the primary tunnel while using the secondary tunnel for redundancy and parity packets for the primary tunnel.

The FEC mappings are configured to send two parity packets per 8 base packets upon packet-loss threshold above 2%. Additionally, it will send three parity packets per nine base packets when bandwidth exceeds 950Mbps.

This example utilizes one Hub/destination, so the default location-id will be shared between the tunnels without any conflicts. When multiple Hubs are in use, and you need to apply the parity packet duplication on the same Hub and destination, use a different location-id for each hub.

```
config system settings
    set location-id <unique id for each hub>
end
```

<!-- page 1612 -->
**To configure the hub, FGTD:**

```
config vpn ipsec phase1-interface
    edit "tospokes"
        set type dynamic
        set interface "port1"
        set ike-version 2
        set peertype any
        set net-device disable
        set mode-cfg enable
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set add-route disable
        set dpd on-idle
        set dhgrp 20 21
        set auto-discovery-sender enable
        set fec-ingress enable
        set transport auto
        set ipv4-start-ip 100.100.100.10
        set ipv4-end-ip 100.100.100.20
        set ipv4-netmask 255.255.255.0
        set psksecret ****************
        set dpd-retryinterval 60
    next
end
config vpn ipsec phase2-interface
    edit "tospokes"
        set phase1name "tospokes"
        set proposal aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305
        set dhgrp 20 21
    next
end
```

**To configure the spoke, FGTA:**

**1.** Configure FEC mapping to bind network SLA metrics and FEC base and redundant packets:

```
config vpn ipsec fec
    edit "m1"
        config mappings
            edit 1
                set base 8
                set redundant 2
                set packet-loss-threshold 2
            next
            edit 2
                set base 9
                set redundant 3
                set bandwidth-up-threshold 950000
            next
        end
    next
end
```

<!-- page 1613 -->
**2.** Configure the IPsec tunnels: On the primary tunnel, enable FEC enabled and apply FEC mapping. The redundant tunnel does not need FEC enabled, or the fec-separate-redundant-tunnel setting.

```
config vpn ipsec phase1-interface
    edit "tohub-d"
        set interface "port1"
        set ike-version 2
        set peertype any
        set net-device disable
        set mode-cfg enable
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set add-route disable
        set dhgrp 20 21
        set auto-discovery-receiver enable
        set auto-discovery-shortcuts dependent
        set fec-egress enable
        set fec-separate-redundant-tunnel enable
        set fec-codec rs
        set fec-health-check "1"
        set fec-mapping-profile "m1"
        set transport auto
        set remote-gw 172.16.200.4
        set psksecret ****************
    next
    edit "tohub-d_isp2"
        set interface "port9"
        set ike-version 2
        set peertype any
        set net-device disable
        set mode-cfg enable
        set proposal aes128-sha256 aes256-sha256 aes128gcm-prfsha256 aes256gcm-prfsha384
chacha20poly1305-prfsha256
        set add-route disable
        set dhgrp 20 21
        set auto-discovery-receiver enable
        set auto-discovery-shortcuts dependent
        set transport auto
        set remote-gw 172.16.200.4
        set psksecret ****************
    next
end
config vpn ipsec phase2-interface
    edit "tohub-d"
        set phase1name "tohub-d"
        set proposal aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305
        set dhgrp 20 21
        set auto-negotiate enable
    next
    edit "tohub-d_isp2"
        set phase1name "tohub-d_isp2"
        set proposal aes128-sha256 aes256-sha256 aes128gcm aes256gcm chacha20poly1305
        set dhgrp 20 21
        set auto-negotiate enable
    next
end
```

<!-- page 1614 -->
**3.** Configure SD-WAN: Assign the overlay interface as an SD-WAN member and attach it to a zone. Configure health-check on the overlay member in order to detect packet-loss and bandwidth utilization.

```
config system sdwan
    set status enable
    config zone
        edit "virtual-wan-link"
        next
    end
    config members
        edit 1
            set interface "port1"
            set gateway 172.16.200.3
        next
        edit 4
            set interface "tohub-d"
        next
        edit 5
            set interface "port9"
            set gateway 11.101.1.2
        next
    end
    config health-check
            edit "1"
            set server "192.168.5.44"
            set members 4
            config sla
                edit 1
                next
            end
        next
    end
    config service
        edit 2
            set name "1_clone"
            set dst "all"
            set src "10.1.100.0"
            set priority-members 4 1
        next
    end
end
```

<!-- page 1615 -->
**To verify the results:**

**1.** Confirm that both tunnels are established on their respective interfaces on FGTA:

```
# diagnose vpn ike gateway list
vd: root/0
name: tohub-d_isp2
version: 2
interface: port9 15
addr: 11.101.1.1:5929 -> 172.16.200.4:4500
ext addr: 11.101.1.1 5929
tun_id: 10.0.0.2/::10.0.0.2
remote_location: 0.0.0.0
network-id: 0
transport: TCP
virtual-interface-addr: remote: 100.100.100.4
created: 407s ago
peer-id: 172.16.200.4
peer-id-auth: no
assigned IPv4 address: 100.100.100.11/255.255.255.0
nat: me
auto-discovery: 2 receiver
pending-queue: 0
PPK: no
IKE SA: created 1/1
                     established 1/1
                                      time 36000/36000/36000 ms
IPsec SA: created 1/1
                       established 1/1
                                        time 36000/36000/36000 ms
  id/spi: 10217 77f9b317d1c985cd/cd40650eb175ec62
  direction: initiator
  status: established 407-371s ago = 36000ms
  proposal: aes128-sha256
  child: no
  SK_ei: 3fc9a5151af50e58-fec5cfed3c436fb1
  SK_er: de07bdc42f053f82-cdc945fc5a7ad5f4
  SK_ai: 0262f60ee41bafa2-2f7b9fc40f38e2b6-415b31885b81b778-b28c62a9915d2e5d
  SK_ar: 693d5e98d6695490-bc9c26b8a15e5322-0285e96df10e48cc-3535038e2c9a442d
  PPK: no
  message-id sent/recv: 2/0
  QKD: no
  PQC-KEM (IKE): no
  PQC-KEM (all IPsec): no
  lifetime/rekey: 86400/85728
  DPD sent/recv: 00000000/00000000
  peer-id: 172.16.200.4
vd: root/0
name: tohub-d
version: 2
interface: port1 7
addr: 172.16.200.1:500 -> 172.16.200.4:500
ext addr: 172.16.200.1 500
tun_id: 172.16.200.4/::172.16.200.4
remote_location: 0.0.0.0
network-id: 0
transport: UDP
virtual-interface-addr: remote: 100.100.100.4
created: 377s ago
peer-id: 172.16.200.4
peer-id-auth: no
assigned IPv4 address: 100.100.100.10/255.255.255.0
auto-discovery: 2 receiver
pending-queue: 0
PPK: no
IKE SA: created 1/1
                     established 1/1
                                      time 0/0/0 ms
IPsec SA: created 1/1
                       established 1/1
                                        time 0/0/0 ms
  id/spi: 10218 43bc6decd5bc56af/d5a405f1ff957a2f
  direction: initiator
  status: established 377-377s ago = 0ms
  proposal: aes128-sha256
  child: no
  SK_ei: 677aadd417ae719f-6cc99b2215be8711
  SK_er: f2b69ab1aecc08d6-04236a6849b56cae
  SK_ai: e9294b9b9087f973-9aebb458b27f5b13-39aab03bfee864bf-e616994e29cae238
  SK_ar: 7ef28f030c54ef5a-84c9765946e408da-d026e7294a209973-3d607b182eb86ec4
  PPK: no
  message-id sent/recv: 2/0
  QKD: no
  PQC-KEM (IKE): no
  PQC-KEM (all IPsec): no
  lifetime/rekey: 86400/85722
  DPD sent/recv: 00000000/00000000
  peer-id: 172.16.200.4
```

<!-- page 1616 -->
**2.** Confirm that FEC is enabled in the egress direction for the tohub-d tunnel:

```
# diagnose vpn tunnel list
list all ipsec tunnel in vd 0
------------------------------------------------------
name=tohub-d_isp2 ver=2 serial=5 11.101.1.1:5929->172.16.200.4:4500 nexthop=11.101.1.2 tun_
id=10.0.0.2 tun_id6=::10.0.0.2 status=up dst_mtu=1500 weight=1 country=ZZ
bound_if=15 real_if=15 lgwy=static/1 tun=intf mode=auto/1 encap=none options[0x228]=npu frag-
rfc
     run_state=0 role=primary accept_traffic=1 overlay_id=0
proxyid_num=1 child_num=0 refcnt=5 ilast=31 olast=31 ad=r/2
stat: rxp=347 txp=22 rxb=458878 txb=1410
dpd: mode=on-demand on=1 status=ok idle=20000ms retry=3 count=0 seqno=1802
natt: mode=none draft=0 interval=0 remote_port=0
proxyid=tohub-d_isp2 proto=0 sa=1 ref=3 serial=1 auto-negotiate adr
  src: 0:0.0.0.0-255.255.255.255:0
  dst: 0:0.0.0.0-255.255.255.255:0
  SA:
       ref=3 options=1a227 type=00 soft=0 mtu=1438 expire=42519/0B replaywin=2048
       seqno=17 esn=0 replaywin_lastseq=0000015c qat=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=42902/43200
  dec: spi=18e0b19e esp=aes key=16 c005a5c587fcd4ad85686868323f7a21
       ah=sha256 key=32 3da0b40b525f363355acb3dd445f0131c924b14bb3f704dfd8d7b205412e01d9
  enc: spi=c0e46a65 esp=aes key=16 a161fb71279cd02bed75614c16ce48d0
       ah=sha256 key=32 34977a64e77716c20d4fdfb4619f0745f8d850e448e0330a64baed64dbc24f91
  dec:pkts/bytes=347/458878, enc:pkts/bytes=22/2952
  npu_flag=00 npu_rgwy=0.0.0.0:0 npu_lgwy=0.0.0.0:0npu_selid=6
  dec_npuid=0 enc_npuid=0 dec_engid=-1 enc_engid=-1 dec_saidx=-1 enc_saidx=-1
------------------------------------------------------
name=tohub-d ver=2 serial=4 172.16.200.1:0->172.16.200.4:0 nexthop=172.16.200.4 tun_
id=172.16.200.4 tun_id6=::172.16.200.4 status=up dst_mtu=1500 weight=1 country=ZZ
bound_if=7 real_if=7 lgwy=static/1 tun=intf mode=auto/1 encap=none options[0x228]=npu frag-rfc
 run_state=0 role=primary accept_traffic=1 overlay_id=0
proxyid_num=1 child_num=0 refcnt=4 ilast=1 olast=1 ad=r/2
stat: rxp=375 txp=937 rxb=40092 txb=61856
dpd: mode=on-demand on=1 status=ok idle=20000ms retry=3 count=0 seqno=16
natt: mode=none draft=0 interval=0 remote_port=0
fec: egress=1 ingress=0
proxyid=tohub-d proto=0 sa=1 ref=31 serial=1 auto-negotiate adr
  src: 0:0.0.0.0-255.255.255.255:0
  dst: 0:0.0.0.0-255.255.255.255:0
  SA:
       ref=6 options=1a227 type=00 soft=0 mtu=1342 expire=42509/0B replaywin=2048
       seqno=17aa esn=0 replaywin_lastseq=0000004d qat=0 hash_search_len=1
  life: type=01 bytes=0/0 timeout=42898/43200
  dec: spi=18e0b19f esp=aes key=16 3e578ce917adbf940e9ad602baa71a92
       ah=sha256 key=32 4a23b8861918b8ad336cae572dd17f808e64ee22367a219d00249d06405736cf
  enc: spi=c0e46a64 esp=aes key=16 b5e7464c94b4847c30c804f7effa8a0d
       ah=sha256 key=32 bbde5831078147c8b3fd88d0d5112b6110cce75bdb5b23392cc3c2f90c9e4336
  dec:pkts/bytes=6/240, enc:pkts/bytes=937/125532
  npu_flag=03 npu_rgwy=172.16.200.4:0 npu_lgwy=172.16.200.1:0npu_selid=5
  dec_npuid=1 enc_npuid=1 dec_engid=-1 enc_engid=-1 dec_saidx=7399 enc_saidx=4
```

<!-- page 1617 -->
**3.** Confirm that the profile selected is sending three parity packets per nine base packets:

```
# diagnose vpn tunnel fec tohub-d
egress:
         enabled=1
        base=9 redundant=3 codec=0 timeout=10(ms)
        encode=132 encode_timeout=129 encode_fail=0
        tx_data=166 tx_parity=396
        total_tx_data=166 total_tx_parity=396
ingress: enabled=0
        timeout=0(ms) fasm_cnt=0 fasm_full=0
        ipsec_fec_chk_fail=0 complete=0
        recover=0 recover_timeout=0 recover_fail=0
        rx_data=0 rx_parity=0
        rx=0 rx_fail=0
```

<!-- page 1618 -->
### Duplicate packets based on SD-WAN rules

SD-WAN duplication rules can specify SD-WAN service rules to trigger packet duplication. This allows the duplication to occur based on an SD-WAN rule instead of the source, destination, and service parameters in the duplication rule.

**1.** Packets can be forced to duplicate to all members of the same SD-WAN zone. See Duplicate packets on other zone members on page 1620 for details. For example, in Spoke 1 set `packet-duplication` to `force` so that when a client sends a packet to the server, it is duplicated to all members of the same zone as long as its health check is alive. If a members health check is dead, then the member is removed from the SD-WAN duplication zone. **2.** Packets can be duplicated to other members of the SD-WAN zone on-demand only when the condition of the link is not good enough. Set `packet-duplication` to `on-demand`. If `sla-match-service` is disabled, when all the SLAs of the member exceed threshold (sla_map=0), the packet is duplicated. But when the SLAs are within threshold (sla_ map!=0), the packet is not duplicated. If `sla-match-service` is enabled, then only the SLA health checks and targets used in the service rule need to exceed threshold in order to trigger packet duplication. **3.** Packets can be duplicated to all members of the same SD-WAN zone when the traffic matches one or more regular SD-WAN service rules.

The following example shows the third type of packet duplication.

<!-- page 1619 -->

In this example, SD-WAN is configured with three members: vpn1, vpn2, and vpn3. Service rule 1 controls all traffic from 10.100.20.0/24 to 172.16.100.0/24 using member 1.

To send a duplicate of the traffic that matches service rule 1 using member 2, members 1 and 2 are added to the same SD-WAN zone, and a duplication rule is configured with service-id set to 1.

**To send a duplicate of the traffic that matches service rule 1 using member 2:**

```
config system sdwan
    set status enable
    config zone
        edit "virtual-wan-link"
        next
        edit "zone2"
        next
    end
    config members
        edit 1
            set interface "vpn1"
        next
        edit 2
            set interface "vpn2"
        next
        edit 3
            set interface "vpn3"
            set zone "zone2"
        next
    end
    config service
        edit 1
            set dst "172.16.100.0"
            set src "10.100.20.0"
            set priority-members 1
        next
    end
    config duplication
        edit 1
            set service-id 1
            set packet-duplication force
        next
    end
end
```

<!-- page 1620 -->
### Duplicate packets on other zone members

When duplication rules are used, packets are duplicated on other good links within the SD-WAN zone and de-duplicated on the destination FortiGate. Use `force` mode to force duplication on other links within the SD-WAN zone, or use `on-demand` mode to trigger duplication only when SLA fails on the selected member.

The duplication rule is configured in the CLI by using the `config duplication` command. The following options can be configured:

| **Parameter** | **Description** |
|---|---|
| srcaddr | Source address or address group names. |
| dstaddr | Destination address or address group names. |
| srcaddr6 | Source IPv6 address or IPv6 address group names. |
| dstaddr6 | Destination IPv6 address or IPv6 address group names. |
| srcintf | Incoming (ingress) interfaces or zones. |
| dstintf | Outgoing (egress) interfaces or zones. |
| service | Service and service group names. |
| packet-duplication | Configure packet duplication method. • disable: Disable packet duplication (default). • force: Duplicate packets across all interface members of the SD-WAN zone. • on-demand: Duplicate packets across all interface members of the SD- WAN zone based on the link quality. |
| packet-de-duplication | Enable/disable discarding of packets that have been duplicated (default = disable). |

**Additional settings under** `config system sdwan`

The `duplication-max-num <integer>` option under `config system sdwan` is the maximum number of interface members that a packet is duplicated on in the SD-WAN zone (2 - 4, default = 2). If this value is set to 3, the original packet plus two more copies are created. If there are three member interfaces in the SD-WAN zone and the `duplication-max-num` is set to 2, the packet duplication follows the configuration order, so the packets are duplicated on the second member.

<!-- page 1621 -->

The `duplication-max-discrepancy <latency>` option under `config system sdwan` is configured to be 250ms by default and accepts a value from 250-1000ms. This latency setting defines the interval in which a duplicate packet received will be dropped when `packet-de-duplication` is enabled. It is recommended to keep this value at 250ms to minimize the packets cached in memory. However, if the discrepancy in latency between members is high, such as when one transport is through a satellite link, then this value can be adjusted upwards.

### Example

The packet duplication feature works best in a spoke-spoke or hub-and-spoke topology. In this example, a hub-and-spoke ADVPN topology is used. Before shortcuts are established, Hub 1 forwards the duplicate packets from Spoke 1 to Spoke 2. Once shortcuts are established, Hub 1 is transparent, and duplicate packets are exchanged directly between the spokes.

**To configure packet duplication between Spoke 1 and Spoke 2:**

**1.** Configure Spoke 1:

```
config system sdwan
    set status enable
    config zone
        edit "virtual-wan-link"
        next
        edit "sdwanzone_v4"
        next
    end
    config members
        edit 1
            set interface "t1"
            set zone "sdwanzone_v4"
        next
        edit 4
            set interface "t21"
            set zone "sdwanzone_v4"
        next
        edit 2
            set interface "t2"
            set zone "sdwanzone_v4"
        next
    end
    config health-check
        edit "h1"
            set server "10.34.1.1"
            set interval 1000
            set failtime 10
            set members 1 2
            config sla
                edit 1
                    set packetloss-threshold 40
                next
            end
        next
    end
    config duplication
        edit 1
            set srcaddr "all"
            set dstaddr "all"
            set srcintf "port1"
            set dstintf "sdwanzone_v4"
            set service "ALL"
            set packet-duplication force
            set packet-de-duplication enable
        next
    end
end
```

<!-- page 1622 -->
**2.** Configure Spoke 2 with similar settings.

### Selective SD-WAN duplication

SD-WAN duplication supports selective member targeting, offering greater flexibility and control.

The `config duplication` command includes the following relevant option:

```
config system sdwan
    config duplication
        edit 1
            ...
            set members <*seq-num>
        next
    end
end
```

<!-- page 1623 -->
| **Option** | **Description** |
|---|---|
| `members <*seq-num>` | Member sequence number list. |

### Example

This example demonstrates how to configure FGT_A of the SD-WAN topology to perform duplication on only two of four zone members.

FGT_A is configured with a zone (zone1) that allows a maximum of four zone members (dmz, vd1-p1, agg1, and vlan100) to perform duplication, and then duplication is further specified to occur only on members 1 and 2.

**To configure duplication on FGT_A:**

**1.** On FGT_A, enable SD-WAN, set a duplication maximum, create a zone with four members, set member priority, and define the duplication rule: In this example, member 1 is preferred for IPv4 and IPv6 traffic.

```
config system sdwan
    set status
enable
    set duplication-max-num 4
    config zone
        edit "virtual-wan-link"
        next
        edit "zone1"
        next
    end
    config members
        edit 1
            set interface "dmz"
            set zone "zone1"
            set gateway 172.16.208.2
            set gateway6 2000:172:16:208::2
        next
        edit 2
            set interface "vd1-p1"
            set zone "zone1"
        next
        edit 3
            set interface "agg1"
            set zone "zone1"
            set gateway 172.16.203.2
            set gateway6 2000:172:16:203::2
        next
        edit 4
            set interface "vlan100"
            set zone "zone1"
            set gateway 172.16.206.2
            set gateway6 2000:172:16:206::2
        next
    end
    config service
        edit 1
            set name "1"
            set dst "all"
            set src "172.16.205.0"
            set priority-members 1 2 3 4
        next
        edit 2
            set name "2"
            set addr-mode ipv6
            set priority-members 1 2 3 4
            set dst6 "all"
            set src6 "2000:172:16:205::"
        next
    end
    config duplication
        edit 1
            set srcaddr "172.16.205.0"
            set dstaddr "172.16.202.0"
            set srcaddr6 "2000:172:16:205::"
            set dstaddr6 "2000:172:16:202::"
            set srcintf "port5"
            set dstintf "zone1"
            set service "PING" "PING6"
            set packet-duplication force
        next
    end
end
```

<!-- page 1625 -->
**2.** Configure IPv4 and IPv6 routes on members of zone1:

```
config router static
    ...
    edit 2
        set distance 1
        set sdwan-zone "virtual-wan-link" "zone1"
    next
end
config router static6
    ...
    edit 2
        set distance 1
        set sdwan-zone "virtual-wan-link" "zone1"
    next
end
```

**3.** Check IPv4 and IPv6 routing on which duplication relies:

```
get router info routing-table static
Routing table for VRF=0
S*
        0.0.0.0/0 [1/0] via 172.16.203.2, agg1, [1/0]
                        [1/0] via 172.16.206.2, vlan100, [1/0]
                        [1/0] via 172.16.208.2, dmz, [1/0]
                        [1/0] via vd1-p1 tunnel 172.16.209.2, [1/0]
FGT_A (root) (Interim)# get router info6 routing-table static
Routing table for VRF=0
S*
        ::/0 [1/0] via vd1-p1 tunnel ::172.16.209.2, 23:20:44, [1024/0]
                [1/0] via 2000:172:16:203::2, agg1, 23:20:44, [1024/0]
                [1/0] via 2000:172:16:206::2, vlan100, 23:20:44, [1024/0]
                [1/0] via 2000:172:16:208::2, dmz, 23:20:44, [1024/0]
```

**4.** Perform IPv4 and IPv6 ping from PC to server to see that packets are copied on all members in zone1:

```
~$ ping 172.16.202.2
PING 172.16.202.2 (172.16.202.2) 56(84) bytes of data.
64 bytes from 172.16.202.2: icmp_seq=1 ttl=253 time=0.577 ms
64 bytes from 172.16.202.2: icmp_seq=1 ttl=253 time=0.577 ms (DUP!)
64 bytes from 172.16.202.2: icmp_seq=1 ttl=253 time=0.577 ms (DUP!)
64 bytes from 172.16.202.2: icmp_seq=1 ttl=253 time=0.577 ms (DUP!)
64 bytes from 172.16.202.2: icmp_seq=2 ttl=253 time=0.467 ms
64 bytes from 172.16.202.2: icmp_seq=2 ttl=253 time=0.467 ms (DUP!)
64 bytes from 172.16.202.2: icmp_seq=2 ttl=253 time=0.467 ms (DUP!)
64 bytes from 172.16.202.2: icmp_seq=2 ttl=253 time=0.467 ms (DUP!)
^C
--- 172.16.202.2 ping statistics ---
2 packets transmitted, 2 received, +6 duplicates, 0% packet loss, time 1000ms
rtt min/avg/max/mdev = 0.467/0.522/0.577/0.055 ms
FGT_A (root) (Interim)# diagnose sniffer packet any 'host 172.16.202.2' 4
interfaces=[any]
filters=[host 172.16.202.2]
2.515725 port5 in 172.16.205.100 -> 172.16.202.2: icmp: echo request
2.515864 vd1-p1 out 172.16.205.100 -> 172.16.202.2: icmp: echo request
                                                                                // member 2
2.515903 agg1 out 172.16.205.100 -> 172.16.202.2: icmp: echo request
                                                                                 // member 3
2.515909 port4 out 172.16.205.100 -> 172.16.202.2: icmp: echo request
2.515918 vlan100 out 172.16.205.100 -> 172.16.202.2: icmp: echo request
                                                                               // member 4
2.515922 agg1 out 172.16.205.100 -> 172.16.202.2: icmp: echo request
2.515924 port4 out 172.16.205.100 -> 172.16.202.2: icmp: echo request
2.515930 dmz out 172.16.205.100 -> 172.16.202.2: icmp: echo request
                                                                                 // member 1
2.516292 vlan100 in 172.16.202.2 -> 172.16.205.100: icmp: echo reply
2.516347 vlan100 in 172.16.202.2 -> 172.16.205.100: icmp: echo reply
2.516362 vlan100 in 172.16.202.2 -> 172.16.205.100: icmp: echo reply
2.516375 vlan100 in 172.16.202.2 -> 172.16.205.100: icmp: echo reply
2.516431 port5 out 172.16.202.2 -> 172.16.205.100: icmp: echo reply
2.516437 port5 out 172.16.202.2 -> 172.16.205.100: icmp: echo reply
2.516441 port5 out 172.16.202.2 -> 172.16.205.100: icmp: echo reply
2.516444 port5 out 172.16.202.2 -> 172.16.205.100: icmp: echo reply
~$ ping 2000:172:16:202::2
PING 2000:172:16:202::2(2000:172:16:202::2) 56 data bytes
64 bytes from 2000:172:16:202::2: icmp_seq=1 ttl=62 time=0.766 ms
64 bytes from 2000:172:16:202::2: icmp_seq=1 ttl=62 time=0.766 ms (DUP!)
64 bytes from 2000:172:16:202::2: icmp_seq=1 ttl=62 time=0.766 ms (DUP!)
64 bytes from 2000:172:16:202::2: icmp_seq=1 ttl=62 time=0.766 ms (DUP!)
64 bytes from 2000:172:16:202::2: icmp_seq=2 ttl=62 time=0.539 ms
64 bytes from 2000:172:16:202::2: icmp_seq=2 ttl=62 time=0.539 ms (DUP!)
64 bytes from 2000:172:16:202::2: icmp_seq=2 ttl=62 time=0.539 ms (DUP!)
64 bytes from 2000:172:16:202::2: icmp_seq=2 ttl=62 time=0.539 ms (DUP!)
^C
--- 2000:172:16:202::2 ping statistics ---
2 packets transmitted, 2 received, +6 duplicates, 0% packet loss, time 1015ms
rtt min/avg/max/mdev = 0.539/0.652/0.766/0.116 ms
FGT_A (root) (Interim)#
                         diagnose sniffer packet any 'host 2000:172:16:202::2' 4
interfaces=[any]
filters=[host 2000:172:16:202::2]
3.400223 port5 in 2000:172:16:205::100 -> 2000:172:16:202::2: icmp6: echo request seq 1
[flowlabel 0xf62c8]
3.400370 vd1-p1 out 2000:172:16:205::100 -> 2000:172:16:202::2: icmp6: echo request seq 1
[flowlabel 0xf62c8]
                                      // member 2
3.400419 agg1 out 2000:172:16:205::100 -> 2000:172:16:202::2: icmp6: echo request seq 1
[flowlabel 0xf62c8]
                                         // member 3
3.400424 port4 out 2000:172:16:205::100 -> 2000:172:16:202::2: icmp6: echo request seq 1
[flowlabel 0xf62c8]
3.400435 vlan100 out 2000:172:16:205::100 -> 2000:172:16:202::2: icmp6: echo request seq 1
[flowlabel 0xf62c8]
                                    // member 4
3.400439 agg1 out 2000:172:16:205::100 -> 2000:172:16:202::2: icmp6: echo request seq 1
[flowlabel 0xf62c8]
3.400441 port4 out 2000:172:16:205::100 -> 2000:172:16:202::2: icmp6: echo request seq 1
[flowlabel 0xf62c8]
3.400449 dmz out 2000:172:16:205::100 -> 2000:172:16:202::2: icmp6: echo request seq 1
[flowlabel 0xf62c8]
                                          // member 1
3.400663 vlan100 in 2000:172:16:202::2 -> 2000:172:16:205::100: icmp6: echo reply seq 1
3.400764 vlan100 in 2000:172:16:202::2 -> 2000:172:16:205::100: icmp6: echo reply seq 1
3.400778 vlan100 in 2000:172:16:202::2 -> 2000:172:16:205::100: icmp6: echo reply seq 1
3.400791 vlan100 in 2000:172:16:202::2 -> 2000:172:16:205::100: icmp6: echo reply seq 1
3.400913 port5 out 2000:172:16:202::2 -> 2000:172:16:205::100: icmp6: echo reply seq 1
3.400921 port5 out 2000:172:16:202::2 -> 2000:172:16:205::100: icmp6: echo reply seq 1
3.400926 port5 out 2000:172:16:202::2 -> 2000:172:16:205::100: icmp6: echo reply seq 1
3.400930 port5 out 2000:172:16:202::2 -> 2000:172:16:205::100: icmp6: echo reply seq 1
```

<!-- page 1627 -->
**5.** Edit the service rule to specify zone members 1 and 2 for duplication:

```
config sys sdwan
    config duplication
        edit 1
            set member 1 2
    end
end
```

**6.** Perform IPv4 and IPv6 ping from PC to server to confirm packets are copied only on zone members 1 and 2:

```
~$ ping 172.16.202.2
PING 172.16.202.2 (172.16.202.2) 56(84) bytes of data.
64 bytes from 172.16.202.2: icmp_seq=1 ttl=253 time=0.762 ms
64 bytes from 172.16.202.2: icmp_seq=1 ttl=253 time=0.762 ms (DUP!)
64 bytes from 172.16.202.2: icmp_seq=2 ttl=253 time=0.471 ms
64 bytes from 172.16.202.2: icmp_seq=2 ttl=253 time=0.471 ms (DUP!)
^C
--- 172.16.202.2 ping statistics ---
2 packets transmitted, 2 received, +2 duplicates, 0% packet loss, time 1010ms
rtt min/avg/max/mdev = 0.471/0.616/0.762/0.147 ms
FGT_A (root) (Interim)#
                         diagnose sniffer packet any 'host 172.16.202.2' 4
interfaces=[any]
filters=[host 172.16.202.2]
3.740162 port5 in 172.16.205.100 -> 172.16.202.2: icmp: echo request
3.740262 vd1-p1 out 172.16.205.100 -> 172.16.202.2: icmp: echo request
                                                                                         //
member 2
3.740299 dmz out 172.16.205.100 -> 172.16.202.2: icmp: echo request
                                                                                          //
member 1
3.740566 vd1-p1 in 172.16.202.2 -> 172.16.205.100: icmp: echo reply
3.740591 port5 out 172.16.202.2 -> 172.16.205.100: icmp: echo reply
3.740596 vd1-p1 in 172.16.202.2 -> 172.16.205.100: icmp: echo reply
3.740607 port5 out 172.16.202.2 -> 172.16.205.100: icmp: echo reply
~$ ping 2000:172:16:202::2
PING 2000:172:16:202::2(2000:172:16:202::2) 56 data bytes
64 bytes from 2000:172:16:202::2: icmp_seq=1 ttl=62 time=0.730 ms
64 bytes from 2000:172:16:202::2: icmp_seq=1 ttl=62 time=0.754 ms (DUP!)
64 bytes from 2000:172:16:202::2: icmp_seq=2 ttl=62 time=0.473 ms
64 bytes from 2000:172:16:202::2: icmp_seq=2 ttl=62 time=0.473 ms (DUP!)
^C
--- 2000:172:16:202::2 ping statistics ---
2 packets transmitted, 2 received, +2 duplicates, 0% packet loss, time 1024ms
rtt min/avg/max/mdev = 0.473/0.607/0.754/0.137 ms
FGT_A (root) (Interim)#
                         diagnose sniffer packet any 'host 2000:172:16:202::2' 4
interfaces=[any]
filters=[host 2000:172:16:202::2]
2.233077 port5 in 2000:172:16:205::100 -> 2000:172:16:202::2: icmp6: echo request seq 1
[flowlabel 0xf62c8]
2.233210 vd1-p1 out 2000:172:16:205::100 -> 2000:172:16:202::2: icmp6: echo request seq 1
[flowlabel 0xf62c8]
                                     // member 2
2.233243 dmz out 2000:172:16:205::100 -> 2000:172:16:202::2: icmp6: echo request seq 1
[flowlabel 0xf62c8]
                                         // member 1
2.233542 vd1-p1 in 2000:172:16:202::2 -> 2000:172:16:205::100: icmp6: echo reply seq 1
2.233572 port5 out 2000:172:16:202::2 -> 2000:172:16:205::100: icmp6: echo reply seq 1
2.233579 vd1-p1 in 2000:172:16:202::2 -> 2000:172:16:205::100: icmp6: echo reply seq 1
2.233590 port5 out 2000:172:16:202::2 -> 2000:172:16:205::100: icmp6: echo reply seq 1
```

<!-- page 1628 -->
### Stop packet duplication upon reaching bandwidth utilization threshold

Utilized bandwidth on overlays or their underlays can be checked before duplication. When utilized bandwidth is less than the specified threshold, duplication starts. When it exceeds the specified threshold, duplication stops.

The following options are available to specify the bandwidth measurement to use for evaluation:

```
config system sdwan
    config members
        edit <id>
            set duplication-threshold-upbandwidth <integer>
            set duplication-threshold-dwbandwidth <integer>
            set duplication-threshold-bibandwidth <integer>
        next
    end
end
```

| **Option** | **Description** |
|---|---|
| `duplication-threshold-` `upbandwidth <integer>` | Bandwidth upstream threshold value in kilobytes per second (0 - 4294967295, default = 0). |
| **Option** | **Description** |
| `duplication-threshold-` `dwbandwidth <integer>` | Bandwidth downstream threshold value in kilobytes per second (0 - 4294967295, default = 0). |
| `duplication-threshold-` `bibandwidth <integer>` | Bandwidth bistream threshold value in kilobytes per second (0 - 4294967295, default = 0). |

<!-- page 1629 -->

A new option is available to specify underlay or overlay:

```
config system sdwan
    config members
        edit <id>
            set duplication-threshold-bandwidth {overlay* | underlay}
        next
    end
end
```

| **Option** | **Description** |
|---|---|
| `duplication-threshold-` `bandwidth {overlay* \|` `underlay}` | Configure duplication threshold bandwidth interface in the SD-WAN. Choose from: • `overlay`: Use overlay interface bandwidth for duplication in the SD- WAN. • `underlay`: Use underlay interface bandwidth for duplication in the SD- WAN. |

### Example

This example demonstrates how to configure and test a threshold for bandwidth utilization. In summary:

- Spoke-1 has four overlays: H1_T11, H1_T12, H1_T21, and H1_T22.

- H1_T11 and H1_T12 are associated with the same underlay port1, and H1_T21 and H1_T22 are associated with the same underlay port2.

- Traffic is intended to duplicate on all four overlays as long as the used bandwidth on the underlays doesn't exceed the specified threshold.

- Once the used bandwidth exceeds the specified threshold, duplication on the associated overlays stops.

<!-- page 1630 -->

**To configure Spoke-1:**

**1.** Configure Spoke-1. In this example, the duplication maximum is set to 4. For 4 members, the upstream bandwidth is set to 50 M, and the used bandwidth of its underlay is referenced. Duplication is also configured.

```
config system sdwan
    set status enable
    set duplication-max-num 4
    config zone
        edit "virtual-wan-link"
        next
        edit "overlay"
        next
        edit "underlay"
        next
    end
    config members
        edit 1
            set interface "port1"
            set zone "underlay"
        next
        edit 2
            set interface "port2"
            set zone "underlay"
            set gateway 172.31.3.6
        next
        edit 3
            set duplication-threshold-upbandwidth
50000
            set duplication-threshold-bandwidth underlay
            set interface "H1_T11"
            set zone "overlay"
            set source 172.31.0.65
        next
        edit 4
            set duplication-threshold-upbandwidth 50000
            set duplication-threshold-bandwidth underlay
            set interface "H1_T12"
            set zone "overlay"
            set source 172.31.0.65
        next
        edit 5
            set duplication-threshold-upbandwidth 50000
            set duplication-threshold-bandwidth underlay
            set interface "H1_T21"
            set zone "overlay"
            set source 172.31.0.65
        next
        edit 6
            set duplication-threshold-upbandwidth 50000
            set duplication-threshold-bandwidth underlay
            set interface "H1_T22"
            set zone "overlay"
            set source 172.31.0.65
        next
    end
     config health-check
        edit "HUB"
            set server "172.31.100.100"
            set update-static-route disable
            set members 3 4 5 6
            config sla
                edit 1
                next
            end
        next
    end
    config duplication
        edit 1
            set srcaddr "CORP_LAN"
            set dstaddr "CORP_LAN"
            set srcintf "lan_
zone"
            set dstintf "overlay"
            set service
"PING"
            set packet-duplication force
        next
    end
end
```

<!-- page 1631 -->
**2.** Send constant pings from the client to server to duplicate traffic on all overlays. The following example shows duplication on four overlays:

<!-- page 1632 -->

```
test@PC3:~$ ping 10.0.1.2
PING 10.0.1.2 (10.0.1.2) 56(84) bytes of data.
64 bytes from 10.0.1.2: icmp_seq=1 ttl=62 time=0.593 ms
64 bytes from 10.0.1.2: icmp_seq=1 ttl=62 time=0.628 ms (DUP!)
64 bytes from 10.0.1.2: icmp_seq=1 ttl=62 time=0.636 ms (DUP!)
64 bytes from 10.0.1.2: icmp_seq=1 ttl=62 time=0.643 ms (DUP!)
64 bytes from 10.0.1.2: icmp_seq=2 ttl=62 time=0.579 ms
64 bytes from 10.0.1.2: icmp_seq=2 ttl=62 time=0.592 ms (DUP!)
64 bytes from 10.0.1.2: icmp_seq=2 ttl=62 time=0.594 ms (DUP!)
64 bytes from 10.0.1.2: icmp_seq=2 ttl=62 time=0.595 ms (DUP!)
^C
--- 10.0.1.2 ping statistics ---
2 packets transmitted, 2 received, +6 duplicates, 0% packet loss, time 999ms
rtt min/avg/max/mdev = 0.579/0.607/0.643/0.033 ms
# diagnose sniffer packet any 'host 10.0.1.2' 4
interfaces=[any]
filters=[host 10.0.1.2]
0.700706 port4 in 10.0.3.2 -> 10.0.1.2: icmp: echo request
0.700740 H1_T12 out 10.0.3.2 -> 10.0.1.2: icmp: echo
request
0.700761 H1_T21 out 10.0.3.2 -> 10.0.1.2: icmp: echo request
0.700782 H1_T22 out 10.0.3.2 -> 10.0.1.2: icmp: echo request
0.700796 H1_T11 out 10.0.3.2 -> 10.0.1.2: icmp: echo request
0.701139 H1_T11 in 10.0.1.2 -> 10.0.3.2: icmp: echo reply
0.701164 port4 out 10.0.1.2 -> 10.0.3.2: icmp: echo reply
0.701170 H1_T11 in 10.0.1.2 -> 10.0.3.2: icmp: echo reply
0.701182 port4 out 10.0.1.2 -> 10.0.3.2: icmp: echo reply
0.701188 H1_T11 in 10.0.1.2 -> 10.0.3.2: icmp: echo reply
0.701203 port4 out 10.0.1.2 -> 10.0.3.2: icmp: echo reply
0.701208 H1_T11 in 10.0.1.2 -> 10.0.3.2: icmp: echo reply
0.701220 port4 out 10.0.1.2 -> 10.0.3.2: icmp: echo reply
1.700691 port4 in 10.0.3.2 -> 10.0.1.2: icmp: echo request
1.700730 H1_T12 out 10.0.3.2 -> 10.0.1.2: icmp: echo request
1.700759 H1_T21 out 10.0.3.2 -> 10.0.1.2: icmp: echo request
1.700777 H1_T22 out 10.0.3.2 -> 10.0.1.2: icmp: echo request
1.700792 H1_T11 out 10.0.3.2 -> 10.0.1.2: icmp: echo request
1.701115 H1_T11 in 10.0.1.2 -> 10.0.3.2: icmp: echo reply
1.701144 port4 out 10.0.1.2 -> 10.0.3.2: icmp: echo reply
1.701150 H1_T11 in 10.0.1.2 -> 10.0.3.2: icmp: echo reply
1.701163 port4 out 10.0.1.2 -> 10.0.3.2: icmp: echo reply
1.701168 H1_T11 in 10.0.1.2 -> 10.0.3.2: icmp: echo reply
1.701180 port4 out 10.0.1.2 -> 10.0.3.2: icmp: echo reply
1.701185 H1_T11 in 10.0.1.2 -> 10.0.3.2: icmp: echo reply
1.701196 port4 out 10.0.1.2 -> 10.0.3.2: icmp: echo reply
```

**3.** Generate around 80 M background traffic on underlay port2. Duplication on H1_T21 and H1_T22, which are associated with port2, stops because 80 M background traffic on underlay port2 exceeds the threshold 50 M. Duplication occurs on H1_T11 and H1_T12:

```
# diagnose sys sdwan intf-sla-log port2
Timestamp: Tue Sep 30 09:42:18 2025, ifn: port2, used inbandwidth: 5363bps, used outbandwidth:
84142940bps, used bibandwidth: 84148303bps, tx bytes: 95718653738bytes, rx bytes:
304404953bytes.
Timestamp: Tue Sep 30 09:42:28 2025, ifn: port2, used inbandwidth: 5152bps, used outbandwidth:
84143025bps, used bibandwidth: 84148177bps, tx bytes: 95823831406bytes, rx bytes:
304410822bytes.
test@PC3:~$ ping 10.0.1.2
PING 10.0.1.2 (10.0.1.2) 56(84) bytes of data.
64 bytes from 10.0.1.2: icmp_seq=1 ttl=62 time=0.734 ms
64 bytes from 10.0.1.2: icmp_seq=1 ttl=62 time=0.744 ms (DUP!)
64 bytes from 10.0.1.2: icmp_seq=2 ttl=62 time=0.508 ms
64 bytes from 10.0.1.2: icmp_seq=2 ttl=62 time=0.519 ms (DUP!)
^C
--- 10.0.1.2 ping statistics ---
2 packets transmitted, 2 received, +2 duplicates, 0% packet loss, time 999ms
rtt min/avg/max/mdev = 0.508/0.626/0.744/0.114 ms
test@PC3:~$
# diagnose sniffer packet any 'host 10.0.1.2 and icmp' 4
interfaces=[any]
filters=[host 10.0.1.2 and icmp]
2.631011 port4 in 10.0.3.2 -> 10.0.1.2: icmp: echo request
2.631117 H1_T12 out 10.0.3.2 -> 10.0.1.2: icmp: echo
request
2.631139 H1_T11 out 10.0.3.2 -> 10.0.1.2: icmp: echo request
2.631587 H1_T11 in 10.0.1.2 -> 10.0.3.2: icmp: echo reply
2.631618 port4 out 10.0.1.2 -> 10.0.3.2: icmp: echo reply
2.631624 H1_T11 in 10.0.1.2 -> 10.0.3.2: icmp: echo reply
2.631637 port4 out 10.0.1.2 -> 10.0.3.2: icmp: echo reply
3.629973 port4 in 10.0.3.2 -> 10.0.1.2: icmp: echo request
3.630001 H1_T12 out 10.0.3.2 -> 10.0.1.2: icmp: echo request
3.630023 H1_T11 out 10.0.3.2 -> 10.0.1.2: icmp: echo request
3.630361 H1_T11 in 10.0.1.2 -> 10.0.3.2: icmp: echo reply
3.630387 port4 out 10.0.1.2 -> 10.0.3.2: icmp: echo reply
3.630393 H1_T11 in 10.0.1.2 -> 10.0.3.2: icmp: echo reply
3.630406 port4 out 10.0.1.2 -> 10.0.3.2: icmp: echo reply
```

<!-- page 1633 -->
**4.** Stop 80 M background traffic on port2. Duplication on four overlays occurs again:

```
# diagnose sys sdwan intf-sla-log port2
Timestamp: Tue Sep 30 09:54:30 2025, ifn: port2, used inbandwidth: 7239bps, used outbandwidth:
7964bps, used bibandwidth: 15203bps, tx bytes: 101144616164bytes, rx bytes: 304801192bytes.
Timestamp: Tue Sep 30 09:54:40 2025, ifn: port2, used inbandwidth: 7898bps, used outbandwidth:
7957bps, used bibandwidth: 15855bps, tx bytes: 101144625934bytes, rx bytes: 304812991bytes.
test@PC3:~$ ping 10.0.1.2
PING 10.0.1.2 (10.0.1.2) 56(84) bytes of data.
64 bytes from 10.0.1.2: icmp_seq=1 ttl=62 time=0.663 ms
64 bytes from 10.0.1.2: icmp_seq=1 ttl=62 time=0.712 ms (DUP!)
64 bytes from 10.0.1.2: icmp_seq=1 ttl=62 time=0.719 ms (DUP!)
64 bytes from 10.0.1.2: icmp_seq=1 ttl=62 time=0.722 ms (DUP!)
64 bytes from 10.0.1.2: icmp_seq=2 ttl=62 time=0.561 ms
64 bytes from 10.0.1.2: icmp_seq=2 ttl=62 time=0.611 ms (DUP!)
64 bytes from 10.0.1.2: icmp_seq=2 ttl=62 time=0.613 ms (DUP!)
64 bytes from 10.0.1.2: icmp_seq=2 ttl=62 time=0.614 ms (DUP!)
^C
--- 10.0.1.2 ping statistics ---
2 packets transmitted, 2 received, +6 duplicates, 0% packet loss, time 999ms
rtt min/avg/max/mdev = 0.561/0.651/0.722/0.066 ms
# diagnose sniffer packet any 'host 10.0.1.2 and icmp' 4
interfaces=[any]
filters=[host 10.0.1.2 and icmp]
3.019665 port4 in 10.0.3.2 -> 10.0.1.2: icmp: echo request
3.019778 H1_T12 out 10.0.3.2 -> 10.0.1.2: icmp: echo request
3.019800 H1_T21 out 10.0.3.2 -> 10.0.1.2: icmp: echo request
3.019819 H1_T22 out 10.0.3.2 -> 10.0.1.2: icmp: echo request
3.019833 H1_T11 out 10.0.3.2 -> 10.0.1.2: icmp: echo request
3.020200 H1_T22 in 10.0.1.2 -> 10.0.3.2: icmp: echo reply
3.020240 port4 out 10.0.1.2 -> 10.0.3.2: icmp: echo reply
3.020247 H1_T22 in 10.0.1.2 -> 10.0.3.2: icmp: echo reply
3.020260 port4 out 10.0.1.2 -> 10.0.3.2: icmp: echo reply
3.020266 H1_T22 in 10.0.1.2 -> 10.0.3.2: icmp: echo reply
3.020277 port4 out 10.0.1.2 -> 10.0.3.2: icmp: echo reply
3.020282 H1_T22 in 10.0.1.2 -> 10.0.3.2: icmp: echo reply
3.020293 port4 out 10.0.1.2 -> 10.0.3.2: icmp: echo reply
4.018668 port4 in 10.0.3.2 -> 10.0.1.2: icmp: echo request
4.018722 H1_T12 out 10.0.3.2 -> 10.0.1.2: icmp: echo request
4.018744 H1_T21 out 10.0.3.2 -> 10.0.1.2: icmp: echo request
4.018759 H1_T22 out 10.0.3.2 -> 10.0.1.2: icmp: echo request
4.018772 H1_T11 out 10.0.3.2 -> 10.0.1.2: icmp: echo request
4.019100 H1_T22 in 10.0.1.2 -> 10.0.3.2: icmp: echo reply
4.019133 port4 out 10.0.1.2 -> 10.0.3.2: icmp: echo reply
4.019139 H1_T22 in 10.0.1.2 -> 10.0.3.2: icmp: echo reply
4.019152 port4 out 10.0.1.2 -> 10.0.3.2: icmp: echo reply
4.019157 H1_T22 in 10.0.1.2 -> 10.0.3.2: icmp: echo reply
4.019170 port4 out 10.0.1.2 -> 10.0.3.2: icmp: echo reply
4.019174 H1_T22 in 10.0.1.2 -> 10.0.3.2: icmp: echo reply
4.019186 port4 out 10.0.1.2 -> 10.0.3.2: icmp: echo reply
^C
26 packets received by filter
0 packets dropped by kernel
```

<!-- page 1634 -->
### Confine packet duplication across multiple overlays to the same spoke

Packet duplication can be confined across multiple dial-up tunnels to the same spoke. When the same subnet is behind multiple spokes, a hub device will use the location ID setting to uniquely identify and limit the destination for duplicated traffic.

<!-- page 1635 -->

### Example

In this example, the Hub has three dial-up tunnels to Spoke-1 and Spoke-2. Duplication, regardless of SLA status, and de-duplication are enabled on the Hub and spokes, and four copies are allowed for duplication.

Since both spokes are connected to the same LAN subnet (10.0.3.0/24), we can optimize duplication by confining the duplication to the Spoke that initiated the traffic based on its location-id. This example demonstrates that when traffic from the PC is sent through Spoke-1, duplication occurs only on the 3 overlays connected to Spoke-1, even when duplication allows 4 copies to be duplicated.

**To configure the Hub:**

```
config system sdwan
    set status enable
    set duplication-max-num 4
    config zone
        ...
        edit "overlay"
        next
    end
    config members
        edit 1
            set interface "EDGE_T1"
            set zone "overlay"
        next
        edit 2
            set interface "EDGE_T2"
            set zone "overlay"
        next
        edit 3
            set interface "EDGE_T3"
            set zone "overlay"
        next
        ...
    end
    config duplication
        edit 1
            set srcaddr "CORP_LAN"
            set dstaddr "CORP_LAN"
            set srcintf "lan_zone" "overlay"
            set dstintf "overlay" "lan_zone"
            set service "PING"
            set packet-duplication force
            set packet-de-duplication enable
        next
    end
end
config system settings
    set location-id 172.31.0.1
end
```

<!-- page 1636 -->
**To configure Spoke-1:**

```
config system sdwan
    set status enable
    set duplication-max-num 4
    config zone
        ...
        edit "overlay"
        next
    end
    config members
        ...
        edit 4
            set interface "H1_T11"
            set zone "overlay"
            set source 172.31.0.65
            set priority 10
        next
        edit 5
            set interface "H1_T22"
            set zone "overlay"
            set source 172.31.0.65
            set priority 10
        next
        edit 6
            set interface "H1_T33"
            set zone "overlay"
            set source 172.31.0.65
            set priority 10
        next
        ...
    end
    config duplication
        edit 1
            set srcaddr "CORP_LAN"
            set dstaddr "CORP_LAN"
            set srcintf "lan_zone" "overlay"
            set dstintf "overlay" "lan_zone"
            set service "PING"
            set packet-duplication force
            set packet-de-duplication enable
        next
    end
end
config system settings
    set location-id 172.31.0.65
end
```

<!-- page 1637 -->
**To configure Spoke-2:**

```
config system sdwan
    set status enable
    set duplication-max-num 4
    config zone
        ...
        edit "overlay"
        next
    end
    config members
        ...
        edit 4
            set interface "H1_T11"
            set zone "overlay"
            set source 172.31.0.66
            set priority 10
        next
        edit 5
            set interface "H1_T22"
            set zone "overlay"
            set source 172.31.0.66
            set priority 10
        next
        edit 6
            set interface "H1_T33"
            set zone "overlay"
            set source 172.31.0.66
            set priority 10
        next
        ...
    end
    config duplication
        edit 1
            set srcaddr "CORP_LAN"
            set dstaddr "CORP_LAN"
            set srcintf "lan_zone" "overlay"
            set dstintf "overlay" "lan_zone"
            set service "PING"
            set packet-duplication force
            set packet-de-duplication enable
        next
    end
end
config system settings
    set location-id 172.31.0.66
end
```

<!-- page 1638 -->
**To check the routes:**

**1.** On the hub, route 10.0.3.0/24 can be learned from both Spoke-1 and Spoke-2 and it is then possible to duplicate traffic to Spoke-1 and Spoke-2, but with this enhancement, traffic is only allowed to be duplicated to the same spoke.

```
# get router info routing-table details 10.0.3.0/24
Routing table for VRF=0
Routing entry for 10.0.3.0/24
  Known via "bgp", distance 200, metric 0, best
  Last update 01:35:35 ago
  * vrf 0 172.31.0.65 priority 1 (recursive via EDGE_T3 tunnel 10.0.0.7 [1])
                                               (recursive via EDGE_T1 tunnel 172.31.0.65 [10])
                                               (recursive via EDGE_T2 tunnel 10.0.0.6 [15])
  * vrf 0 172.31.0.66 priority 1 (recursive via EDGE_T3 tunnel 172.31.0.66 [1])
                                               (recursive via EDGE_T1 tunnel 10.0.0.4 [10])
                                               (recursive via EDGE_T2 tunnel 10.0.0.5 [15])
```

**2.** On Spoke-1, route 10.0.1.0/24 is learned from the Hub.

```
# get router info routing-table details 10.0.1.0/24
Routing table for VRF=0
Routing entry for 10.0.1.0/24
  Known via "bgp", distance 200, metric 0, best
  Last update 01:52:01 ago
  * vrf 0 172.31.0.1, tag 1 priority 1 (recursive via H1_T11 tunnel 172.31.1.1), best-match
                                                      (recursive via H1_T22 tunnel
172.31.1.5), best-match
                                                      (recursive via H1_T33 tunnel
172.31.2.1), best-match
```

**3.** From the PC, ping the server through Spoke-1:

```
> ping 10.0.1.2
Pinging 10.0.1.2 with 32 bytes of data:
Reply from 10.0.1.2: bytes=32 time<1ms TTL=62
Ping statistics for 10.0.1.2:
    Packets: Sent = 1, Received = 1, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 0ms, Average = 0ms
```

<!-- page 1639 -->
**4.** On Spoke-1, traffic is duplicated to all tunnels (H1_11, H1_T22, and H1_T33), duplicated traffic is received from the Hub, and traffic is de-duplicated then sent to the PC:

```
# diagnose sniffer packet any 'host 10.0.1.2' 4
interfaces=[any]
filters=[host 10.0.1.2]
8.129527 port4 in 10.0.3.2 -> 10.0.1.2: icmp: echo request
8.129913 H1_T22 out 10.0.3.2 -> 10.0.1.2: icmp: echo request
                                                                                // traffic is
duplicated to all tunnel H1_11, H1_T22 and H1_T33
8.129939 H1_T33 out 10.0.3.2 -> 10.0.1.2: icmp: echo request
8.129961 H1_T11 out 10.0.3.2 -> 10.0.1.2: icmp: echo request
8.130481 H1_T11 in 10.0.1.2 -> 10.0.3.2: icmp: echo reply
                                                                                     //
duplicated traffic is received from Hub
8.130504 H1_T33 in 10.0.1.2 -> 10.0.3.2: icmp: echo reply
8.130521 H1_T22 in 10.0.1.2 -> 10.0.3.2: icmp: echo reply
8.130565 port4 out 10.0.1.2 -> 10.0.3.2: icmp: echo reply
                                                                                     //
traffic is de-duplicated and sent to PC
```

**5.** On the Hub, duplicated traffic is received from Spoke-1, traffic is de-duplicated and sent to the server, and traffic is only duplicated to dial-up tunnels destined for Spoke-1 :

```
#
   diagnose sniffer packet any 'host 10.0.1.2' 4
interfaces=[any]
filters=[host 10.0.1.2]
3.905902 EDGE_T3 in 10.0.3.2 -> 10.0.1.2: icmp: echo request
3.905910 EDGE_T2 in 10.0.3.2 -> 10.0.1.2: icmp: echo request
3.905951 EDGE_T1 in 10.0.3.2 -> 10.0.1.2: icmp: echo request
3.906110 port4 out 10.0.3.2 -> 10.0.1.2: icmp: echo request
3.906213 port4 in 10.0.1.2 -> 10.0.3.2: icmp: echo reply
3.906295 EDGE_T1 out 10.0.1.2 -> 10.0.3.2: icmp: echo reply
3.906332 EDGE_T2 out 10.0.1.2 -> 10.0.3.2: icmp: echo reply
3.906360 EDGE_T3 out 10.0.1.2 -> 10.0.3.2: icmp: echo reply
```

**6.** On Spoke-2, the Hub echo reply packets are not duplicated to dial-up tunnels destined for Spoke-2:

```
# diagnose sniffer packet any 'host 10.0.1.2' 4
interfaces=[any]
filters=[host 10.0.1.2]
```

### On-demand duplication at the Hub using remote health-check

Packet duplication on hub devices can be configured to automatically activate when a spoke begins sending out-of-SLA remote health checks. Duplication continues until the hub once again receives in-SLA health checks from that spoke. The duplication is limited to the affected spoke's tunnels. For each original packet, the hub sends one duplicate per tunnel until either all tunnels have transmitted the same packet or the configured maximum (`duplication-max-num`) is reached.

<!-- page 1640 -->

In this example, the Hub has three dial-up tunnels to Spoke-1 and Spoke-2. On-demand duplication is configured on the Hub, and active health-check is configured on the spokes to detect the overlays' SLA.

**To configure the Hub:**

```
config system sdwan
    set status enable
    set duplication-max-num 4
    config zone
        ...
        edit "overlay"
        next
    end
    config members
        edit 1
            set interface "EDGE_T1"
            set zone "overlay"
        next
        edit 2
            set interface "EDGE_T2"
            set zone "overlay"
        next
        edit 3
            set interface "EDGE_T3"
            set zone "overlay"
        next
        ...
    end
    config health-check
        edit "passive_hc"
            set detect-mode remote
            set sla-id-redistribute 1
            set members 1 2 3
            config sla
                edit 1
                    set link-cost-factor remote
                next
            end
        next
    end
    ...
    config duplication
        edit 1
            set srcaddr "CORP_LAN"
            set dstaddr "CORP_LAN"
            set srcintf "lan_zone" "overlay"
            set dstintf "overlay" "lan_zone"
            set service "PING"
            set packet-duplication on-demand
        next
    end
end
```

<!-- page 1641 -->
**To configure Spoke-1:**

```
config system sdwan
    set status enable
    config zone
        ...
        edit "overlay"
        next
    end
    config members
        ...
        edit 4
            set interface "H1_T11"
            set zone "overlay"
            set source 172.31.0.65
            set priority 10
        next
        edit 5
            set interface "H1_T22"
            set zone "overlay"
            set source 172.31.0.65
            set priority 10
        next
        edit 6
            set interface "H1_T33"
            set zone "overlay"
            set source 172.31.0.65
            set priority 10
        next
        ...
    end
    config health-check
        edit "HUB"
            set server "172.31.100.100"
            set embed-measured-health enable
            set sla-id-redistribute 1
            set members 4 5 6
            config sla
                edit 1
                    set link-cost-factor latency
                    set latency-threshold 100
                next
            end
        next
    end
    ...
end
```

<!-- page 1642 -->
**To configure Spoke-2:**

```
config system sdwan
    set status enable
    config zone
        ...
        edit "overlay"
    end
    config members
        edit 4
            set interface "H1_T11"
            set zone "overlay"
            set source 172.31.0.66
            set cost 2
            set priority 10
        next
        edit 5
            set interface "H1_T22"
            set zone "overlay"
            set source 172.31.0.66
            set priority 10
        next
        edit 6
            set interface "H1_T33"
            set zone "overlay"
            set source 172.31.0.66
            set priority 10
        next
        ...
    end
    config health-check
        edit "HUB"
            set server "172.31.100.100"
            set embed-measured-health enable
            set sla-id-redistribute 1
            set members 4 5 6
            config sla
                edit 1
                    set link-cost-factor latency
                    set latency-threshold 200
                next
            end
        next
    end
    ...
end
```

<!-- page 1643 -->
**To check the routes:**

**1.** On the Hub, check the subnets behind Spoke-1 (10.0.3.0/24) and Spoke-2 (10.0.4.0/24):

```
# get router info routing-table details 10.0.3.0/24
Routing table for VRF=0
Routing entry for 10.0.3.0/24
  Known via "bgp", distance 200, metric 0, best
  Last update 01:10:23 ago
  * vrf 0 172.31.0.65 priority 1 (recursive via EDGE_T1 tunnel 172.31.0.65 [1])
                                 (recursive via EDGE_T2 tunnel 10.0.0.14 [1])
                                 (recursive via EDGE_T3 tunnel 10.0.0.15 [1])
# get router info routing-table details 10.0.4.0/24
Routing table for VRF=0
Routing entry for 10.0.4.0/24
  Known via "bgp", distance 200, metric 0, best
  Last update 01:09:45 ago
  * vrf 0 172.31.0.66 priority 1 (recursive via EDGE_T1 tunnel 172.31.0.66 [1])
                                 (recursive via EDGE_T2 tunnel 10.0.0.16 [1])
                                 (recursive via EDGE_T3 tunnel 10.0.0.17 [1])
```

**2.** On Spoke-1, check the subnet behind the Hub:

```
# get router info routing-table details 10.0.1.0/24
Routing table for VRF=0
Routing entry for 10.0.1.0/24
  Known via "bgp", distance 200, metric 0, best
  Last update 01:40:18 ago
  * vrf 0 172.31.0.1, tag 1 priority 1 (recursive via H1_T11 tunnel 172.31.1.1), best-match
                                       (recursive via H1_T22 tunnel 172.31.1.5), best-match
                                       (recursive via H1_T33 tunnel 172.31.2.1), best-match
```

**3.** On Spoke-2, check the subnet behind the Hub:

```
# get router info routing-table details 10.0.1.0/24
Routing table for VRF=0
Routing entry for 10.0.1.0/24
  Known via "bgp", distance 200, metric 0, best
  Last update 01:11:37 ago
  * vrf 0 172.31.0.1, tag 1 priority 1 (recursive via H1_T11 tunnel 172.31.1.1), best-match
                                       (recursive via H1_T22 tunnel 172.31.1.5), best-match
                                       (recursive via H1_T33 tunnel 172.31.2.1), best-match
```

<!-- page 1644 -->
**4.** On the Hub, check the remote health status and that all child tunnels are in-SLA:

```
# diagnose sys sdwan health-check remote
Remote Health Check: passive_hc(3)
  Passive remote statistics of EDGE_T3(47):
EDGE_T3_0(10.0.0.15): timestamp=02-19 12:10:03.556, src=172.31.0.65, latency=0.150,
jitter=0.007, pktloss=0.000%, mos=4.404, SLA id=1(pass), rmt_ver=1, rmt_sla=in, rmt_prio=0,
last_sla_change=02-19 10:23:45.877
EDGE_T3_1(10.0.0.17): timestamp=02-19 12:10:03.368, src=172.31.0.66, latency=0.159,
jitter=0.022, pktloss=0.000%, mos=4.404, SLA id=1(pass), rmt_ver=1, rmt_sla=in, rmt_prio=0,
last_sla_change=02-19 10:51:17.377
Remote Health Check: passive_hc(2)
  Passive remote statistics of EDGE_T2(46):
EDGE_T2_1(10.0.0.14): timestamp=02-19 12:10:03.556, src=172.31.0.65, latency=0.210,
jitter=0.004, pktloss=0.000%, mos=4.404, SLA id=1(pass), rmt_ver=1, rmt_sla=in, rmt_prio=0,
last_sla_change=02-19 10:21:44.967
EDGE_T2_0(10.0.0.16): timestamp=02-19 12:10:03.368, src=172.31.0.66, latency=0.229,
jitter=0.017, pktloss=0.000%, mos=4.404, SLA id=1(pass), rmt_ver=1, rmt_sla=in, rmt_prio=0,
last_sla_change=02-19 10:51:08.667
Remote Health Check: passive_hc(1)
  Passive remote statistics of EDGE_T1(45):
EDGE_T1_1(172.31.0.65): timestamp=02-19 12:10:03.556, src=172.31.0.65, latency=0.262,
jitter=0.019, pktloss=0.000%, mos=4.404, SLA id=1(pass), rmt_ver=1, rmt_sla=in, rmt_prio=0,
last_sla_change=02-19 12:05:34.137
EDGE_T1_0(172.31.0.66): timestamp=02-19 12:10:03.368, src=172.31.0.66, latency=0.285,
jitter=0.021, pktloss=0.000%, mos=4.404, SLA id=1(pass), rmt_ver=1, rmt_sla=in, rmt_prio=0,
last_sla_change=02-19 10:51:08.157
```

**5.** Ping from the server to PC-1 and PC-2 and on the Hub, confirm that traffic goes on EDGE_T1 and no duplication occurs because the child tunnels of EDGE_T1 are in-SLA. **a.** PC-1:

```
test@server:~$ ping 10.0.3.2
PING 10.0.3.2 (10.0.3.2) 56(84) bytes of data.
64 bytes from 10.0.3.2: icmp_seq=1 ttl=62 time=1.09 ms
64 bytes from 10.0.3.2: icmp_seq=2 ttl=62 time=0.684 ms
64 bytes from 10.0.3.2: icmp_seq=3 ttl=62 time=0.679 ms
```

Packet sniffer on the Hub:

```
# diagnose sniffer packet any 'host 10.0.3.2' 4
interfaces=[any]
filters=[host 10.0.3.2]
39.588602 port4 in 10.0.1.2 -> 10.0.3.2: icmp: echo request
39.588763 EDGE_T1 out 10.0.1.2 -> 10.0.3.2: icmp: echo request
39.589555 EDGE_T1 in 10.0.3.2 -> 10.0.1.2: icmp: echo reply
39.589626 port4 out 10.0.3.2 -> 10.0.1.2: icmp: echo reply
40.588399 port4 in 10.0.1.2 -> 10.0.3.2: icmp: echo request
40.588472 EDGE_T1 out 10.0.1.2 -> 10.0.3.2: icmp: echo request
40.588946 EDGE_T1 in 10.0.3.2 -> 10.0.1.2: icmp: echo reply
40.588998 port4 out 10.0.3.2 -> 10.0.1.2: icmp: echo reply
41.587411 port4 in 10.0.1.2 -> 10.0.3.2: icmp: echo request
41.587491 EDGE_T1 out 10.0.1.2 -> 10.0.3.2: icmp: echo request
41.587972 EDGE_T1 in 10.0.3.2 -> 10.0.1.2: icmp: echo reply
41.588028 port4 out 10.0.3.2 -> 10.0.1.2: icmp: echo reply
```

<!-- page 1645 -->
**b.** PC-2:

```
test@server:~$ ping 10.0.4.2
PING 10.0.4.2 (10.0.4.2) 56(84) bytes of data.
64 bytes from 10.0.4.2: icmp_seq=1 ttl=62 time=0.959 ms
64 bytes from 10.0.4.2: icmp_seq=2 ttl=62 time=0.630 ms
64 bytes from 10.0.4.2: icmp_seq=3 ttl=62 time=0.650 ms
```

Packet sniffer on the Hub:

```
# diagnose sniffer packet any 'host 10.0.4.2' 4
interfaces=[any]
filters=[host 10.0.4.2]
2.598946 port4 in 10.0.1.2 -> 10.0.4.2: icmp: echo request
2.599055 EDGE_T1 out 10.0.1.2 -> 10.0.4.2: icmp: echo request
2.599777 EDGE_T1 in 10.0.4.2 -> 10.0.1.2: icmp: echo reply
2.599810 port4 out 10.0.4.2 -> 10.0.1.2: icmp: echo reply
3.598778 port4 in 10.0.1.2 -> 10.0.4.2: icmp: echo request
3.598819 EDGE_T1 out 10.0.1.2 -> 10.0.4.2: icmp: echo request
3.599262 EDGE_T1 in 10.0.4.2 -> 10.0.1.2: icmp: echo reply
3.599295 port4 out 10.0.4.2 -> 10.0.1.2: icmp: echo reply
4.598782 port4 in 10.0.1.2 -> 10.0.4.2: icmp: echo request
4.598819 EDGE_T1 out 10.0.1.2 -> 10.0.4.2: icmp: echo request
4.599279 EDGE_T1 in 10.0.4.2 -> 10.0.1.2: icmp: echo reply
4.599316 port4 out 10.0.4.2 -> 10.0.1.2: icmp: echo reply
```

**6.** Increase the latency to 120ms on overlay H1_T11 of Spoke-1, then confirm that the corresponding child tunnel on the Hub is out-of-SLA. Also confirm that duplication occurs from the Hub to Spoke-1. **a.** Check the health status on the HUB:

```
# diagnose sys sdwan health-check
                                   remote
Remote Health Check: passive_hc(3)
  Passive remote statistics of EDGE_T3(47):
EDGE_T3_0(10.0.0.15): timestamp=02-19 13:28:14.680, src=172.31.0.65, latency=0.158,
jitter=0.009, pktloss=0.000%, mos=4.404, SLA id=1(pass), rmt_ver=1, rmt_sla=in, rmt_
prio=0, last_sla_change=02-19 10:23:45.877
EDGE_T3_1(10.0.0.17): timestamp=02-19 13:28:14.504, src=172.31.0.66, latency=0.149,
jitter=0.019, pktloss=0.000%, mos=4.404, SLA id=1(pass), rmt_ver=1, rmt_sla=in, rmt_
prio=0, last_sla_change=02-19 10:51:17.377
Remote Health Check: passive_hc(2)
  Passive remote statistics of EDGE_T2(46):
EDGE_T2_1(10.0.0.14): timestamp=02-19 13:28:14.680, src=172.31.0.65, latency=0.220,
jitter=0.009, pktloss=0.000%, mos=4.404, SLA id=1(pass), rmt_ver=1, rmt_sla=in, rmt_
prio=0, last_sla_change=02-19 10:21:44.967
EDGE_T2_0(10.0.0.16): timestamp=02-19 13:28:14.504, src=172.31.0.66, latency=0.213,
jitter=0.014, pktloss=0.000%, mos=4.404, SLA id=1(pass), rmt_ver=1, rmt_sla=in, rmt_
prio=0, last_sla_change=02-19 10:51:08.667
Remote Health Check: passive_hc(1)
  Passive remote statistics of EDGE_T1(45):
EDGE_T1_1(172.31.0.65): timestamp=02-19 13:28:14.680, src=172.31.0.65, latency=120.247,
jitter=0.017, pktloss=0.000%, mos=4.338, SLA id=1(remote), rmt_ver=1, rmt_sla=out, rmt_
prio=0, last_sla_change=02-19 13:25:41.227
EDGE_T1_0(172.31.0.66): timestamp=02-19 13:28:14.504, src=172.31.0.66, latency=0.255,
jitter=0.031, pktloss=0.000%, mos=4.404, SLA id=1(pass), rmt_ver=1, rmt_sla=in, rmt_
prio=0, last_sla_change=02-19 10:51:08.157
```

<!-- page 1646 -->
**b.** Ping PC-1: The duplication takes place from Hub to Spoke-1.

```
test@server:~$ ping 10.0.3.2
64 bytes from 10.0.3.2: icmp_seq=51 ttl=62 time=120 ms
64 bytes from 10.0.3.2: icmp_seq=52 ttl=62 time=120 ms
64 bytes from 10.0.3.2: icmp_seq=53 ttl=62 time=120 ms
64 bytes from 10.0.3.2: icmp_seq=54 ttl=62 time=0.899 ms
64 bytes from 10.0.3.2: icmp_seq=54 ttl=62 time=0.931 ms (DUP!)
64 bytes from 10.0.3.2: icmp_seq=54 ttl=62 time=120 ms (DUP!)
64 bytes from 10.0.3.2: icmp_seq=55 ttl=62 time=0.820 ms
64 bytes from 10.0.3.2: icmp_seq=55 ttl=62 time=0.855 ms (DUP!)
64 bytes from 10.0.3.2: icmp_seq=55 ttl=62 time=120 ms (DUP!)
64 bytes from 10.0.3.2: icmp_seq=56 ttl=62 time=0.793 ms
64 bytes from 10.0.3.2: icmp_seq=56 ttl=62 time=0.827 ms (DUP!)
64 bytes from 10.0.3.2: icmp_seq=56 ttl=62 time=120 ms (DUP!)
```

Because one tunnel is out-of-SLA, the ping test changes from single echo replies (as indicated by the sequence number increasing by one and the latency remaining at 120ms) to three echo replies per sequence and only one with 120ms latency, indicating that all tunnels are used at once. Note that the duplication was configured to send four duplicate packets, but only two duplicates are received as a result of only three eligible tunnels. **7.** Increase the latency to 220ms on overlay H1_T11 of Spoke-2, then confirm that corresponding child tunnel on the Hub is out-of-SLA. Also confirm that duplication occurs from the Hub to Spoke-2. **a.** Check the health status on the HUB:

```
# diagnose sys sdwan health-check
                                   remote
Remote Health Check: passive_hc(3)
  Passive remote statistics of EDGE_T3(47):
EDGE_T3_0(10.0.0.15): timestamp=02-19 13:40:38.693, src=172.31.0.65, latency=0.157,
jitter=0.008, pktloss=0.000%, mos=4.404, SLA id=1(pass), rmt_ver=1, rmt_sla=in, rmt_
prio=0, last_sla_change=02-19 10:23:45.877
EDGE_T3_1(10.0.0.17): timestamp=02-19 13:40:38.766, src=172.31.0.66, latency=0.145,
jitter=0.017, pktloss=0.000%, mos=4.404, SLA id=1(pass), rmt_ver=1, rmt_sla=in, rmt_
prio=0, last_sla_change=02-19 10:51:17.377
Remote Health Check: passive_hc(2)
  Passive remote statistics of EDGE_T2(46):
EDGE_T2_1(10.0.0.14): timestamp=02-19 13:40:38.692, src=172.31.0.65, latency=0.220,
jitter=0.006, pktloss=0.000%, mos=4.404, SLA id=1(pass), rmt_ver=1, rmt_sla=in, rmt_
prio=0, last_sla_change=02-19 10:21:44.967
EDGE_T2_0(10.0.0.16): timestamp=02-19 13:40:38.766, src=172.31.0.66, latency=0.219,
jitter=0.012, pktloss=0.000%, mos=4.404, SLA id=1(pass), rmt_ver=1, rmt_sla=in, rmt_
prio=0, last_sla_change=02-19 10:51:08.667
Remote Health Check: passive_hc(1)
  Passive remote statistics of EDGE_T1(45):
EDGE_T1_1(172.31.0.65): timestamp=02-19 13:40:38.692, src=172.31.0.65, latency=120.245,
jitter=0.010, pktloss=0.000%, mos=4.338, SLA id=1(remote), rmt_ver=1, rmt_sla=out, rmt_
prio=0, last_sla_change=02-19 13:25:41.227
EDGE_T1_0(172.31.0.66): timestamp=02-19 13:40:38.766, src=172.31.0.66, latency=220.242,
jitter=0.018, pktloss=0.000%, mos=4.103, SLA id=1(remote), rmt_ver=1, rmt_sla=out, rmt_
prio=0, last_sla_change=02-19 13:39:12.427
```

<!-- page 1647 -->
**b.** Ping PC-2: The duplication takes place from Hub to Spoke-2.

```
test@server:~$ ping 10.0.4.2
64 bytes from 10.0.4.2: icmp_seq=103 ttl=62 time=220 ms
64 bytes from 10.0.4.2: icmp_seq=104 ttl=62 time=220 ms
64 bytes from 10.0.4.2: icmp_seq=105 ttl=62 time=220 ms
64 bytes from 10.0.4.2: icmp_seq=106 ttl=62 time=0.735 ms
64 bytes from 10.0.4.2: icmp_seq=106 ttl=62 time=0.742 ms (DUP!)
64 bytes from 10.0.4.2: icmp_seq=106 ttl=62 time=220 ms (DUP!)
64 bytes from 10.0.4.2: icmp_seq=107 ttl=62 time=0.721 ms
64 bytes from 10.0.4.2: icmp_seq=107 ttl=62 time=0.729 ms (DUP!)
64 bytes from 10.0.4.2: icmp_seq=107 ttl=62 time=220 ms (DUP!)
64 bytes from 10.0.4.2: icmp_seq=108 ttl=62 time=0.719 ms
64 bytes from 10.0.4.2: icmp_seq=108 ttl=62 time=0.731 ms (DUP!)
64 bytes from 10.0.4.2: icmp_seq=108 ttl=62 time=220 ms (DUP!)
```

**8.** Remove the latency impairment and see that the duplication stops. **a.** Check the health status on the HUB:

```
# diagnose sys sdwan health-check
                                   remote
Remote Health Check: passive_hc(3)
  Passive remote statistics of EDGE_T3(47):
EDGE_T3_0(10.0.0.15): timestamp=02-19 13:44:03.213, src=172.31.0.65, latency=0.156,
jitter=0.013, pktloss=0.000%, mos=4.404, SLA id=1(pass), rmt_ver=1, rmt_sla=in, rmt_
prio=0, last_sla_change=02-19 10:23:45.877
EDGE_T3_1(10.0.0.17): timestamp=02-19 13:44:03.307, src=172.31.0.66, latency=0.151,
jitter=0.022, pktloss=0.000%, mos=4.404, SLA id=1(pass), rmt_ver=1, rmt_sla=in, rmt_
prio=0, last_sla_change=02-19 10:51:17.377
Remote Health Check: passive_hc(2)
  Passive remote statistics of EDGE_T2(46):
EDGE_T2_1(10.0.0.14): timestamp=02-19 13:44:03.213, src=172.31.0.65, latency=0.211,
jitter=0.008, pktloss=0.000%, mos=4.404, SLA id=1(pass), rmt_ver=1, rmt_sla=in, rmt_
prio=0, last_sla_change=02-19 10:21:44.967
EDGE_T2_0(10.0.0.16): timestamp=02-19 13:44:03.307, src=172.31.0.66, latency=0.224,
jitter=0.016, pktloss=0.000%, mos=4.404, SLA id=1(pass), rmt_ver=1, rmt_sla=in, rmt_
prio=0, last_sla_change=02-19 10:51:08.667
Remote Health Check: passive_hc(1)
  Passive remote statistics of EDGE_T1(45):
EDGE_T1_1(172.31.0.65): timestamp=02-19 13:44:03.213, src=172.31.0.65, latency=0.269,
jitter=0.028, pktloss=0.000%, mos=4.404, SLA id=1(pass), rmt_ver=1, rmt_sla=in, rmt_
prio=0, last_sla_change=02-19 13:43:36.967
EDGE_T1_0(172.31.0.66): timestamp=02-19 13:44:03.307, src=172.31.0.66, latency=0.263,
jitter=0.036, pktloss=0.000%, mos=4.404, SLA id=1(pass), rmt_ver=1, rmt_sla=in, rmt_
prio=0, last_sla_change=02-19 13:43:35.947
```

<!-- page 1648 -->
**b.** Ping PC-1: Note where the duplication stops.

```
test@server:$ ping 10.0.3.2
64 bytes from 10.0.3.2: icmp_seq=150 ttl=62 time=0.579 ms
64 bytes from 10.0.3.2: icmp_seq=150 ttl=62 time=0.640 ms (DUP!)
64 bytes from 10.0.3.2: icmp_seq=150 ttl=62 time=0.643 ms (DUP!)
64 bytes from 10.0.3.2: icmp_seq=151 ttl=62 time=0.531 ms
64 bytes from 10.0.3.2: icmp_seq=152 ttl=62 time=0.578 ms
64 bytes from 10.0.3.2: icmp_seq=153 ttl=62 time=0.572 ms
64 bytes from 10.0.3.2: icmp_seq=154 ttl=62 time=0.557 ms
```

**c.** Ping PC-2: Note where the duplication stops.

```
test@server:~$ ping 10.0.4.2
64 bytes from 10.0.4.2: icmp_seq=200 ttl=62 time=0.730 ms
64 bytes from 10.0.4.2: icmp_seq=200 ttl=62 time=0.767 ms (DUP!)
64 bytes from 10.0.4.2: icmp_seq=200 ttl=62 time=0.769 ms (DUP!)
64 bytes from 10.0.4.2: icmp_seq=201 ttl=62 time=0.672 ms
64 bytes from 10.0.4.2: icmp_seq=202 ttl=62 time=0.551 ms
64 bytes from 10.0.4.2: icmp_seq=203 ttl=62 time=0.543 ms
64 bytes from 10.0.4.2: icmp_seq=204 ttl=62 time=0.568 ms
```
