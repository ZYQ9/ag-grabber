---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "IPsec VPN"
title: "Fabric Overlay Orchestrator"
pages: [3685, 3723]
---

# Fabric Overlay Orchestrator

<!-- page 3685 -->

The Fabric Overlay Orchestrator feature is an easy-to-use GUI wizard that simplifies the process of configuring a self-orchestrated SD-WAN overlay within a single Security Fabric. This feature is self-orchestrated since no additional tool or device, aside from the FortiGates themselves, is required to orchestrate this configuration. An SD-WAN overlay configuration consists of IPsec and BGP configuration settings.

Currently, the Fabric Overlay Orchestrator supports a single hub architecture and builds upon an existing Security Fabric configuration. This feature configures the root FortiGate as the SD-WAN overlay hub and the downstream first-level FortiGates as the spokes.

After configuring the Fabric Overlay, you can complete the SD-WAN deployment by configuring SD-WAN rules.

<!-- page 3686 -->

If you cannot view the *VPN > Fabric Overlay Orchestrator* tree menu, configure the FortiGate as a root or a downstream device in the Security Fabric. See Configuring the root FortiGate and downstream FortiGates on page 4848 for more details.

The Fabric Overlay Orchestrator does not work when VDOM mode is enabled.

This section contains the following topics:

- Prerequisites on page 3686

- Network topology on page 3686

- Using the Fabric Overlay Orchestrator on page 3687

- SPA easy configuration key for FortiSASE on page 3705

- Fabric Overlay Orchestrator Topology dashboard widget for hub FortiGates on page 3707

- Fabric Overlay Orchestrator IPAM integration on page 3710

## Prerequisites

Create a single Fortinet Security Fabric with the following components:

- A root FortiGate and one or more downstream FortiGates all running FortiOS 7.2.4 or later

- A FortiAnalyzer, or cloud logging using FortiAnalyzer Cloud or FortiGate Cloud

- For FortiGate Cloud, all downstream devices must belong to the same FortiCloud account For more information about configuring these components, see Configuring the root FortiGate and downstream FortiGates on page 4848, Configuring FortiAnalyzer on page 4859, and Configuring cloud logging on page 4861 in the Security Fabric chapter.

The Fabric Overlay Orchestrator does not work when VDOM mode is enabled.

## Network topology

The Fabric Overlay Orchestrator supports configuring an overlay for the following example hub and spoke topology using ADVPN and a single hub.

<!-- page 3687 -->

This topology corresponds to the single datacenter (active-passive gateway) design using the IPsec overlay design of one-to-one overlay mapping per underlay. For more details on these topics, see the SD-WAN Architectures for Enterprise guide.

In this topology, the datacenter FortiGate (Security Fabric root FortiGate) is the hub, and the branch FortiGates (Security Fabric downstream FortiGates) are the spokes. Each FortiGate has a distinctly defined LAN subnet and loopback interface (lb1) with an IP address within the 10.20.1.0/24 subnet.

The Fabric Overlay Orchestrator creates loopbacks to act as health check servers that are always up, and they can be accessed by adjacent Fabric devices. When configuring the policy creation option of either automatic or health check on the hub, the Fabric Overlay Orchestrator configures performance SLAs from the hub to the health check servers on 10.20.1.2 and 10.20.1.3 corresponding to the spoke 1 and spoke 2 FortiGates respectively. Likewise, when the Fabric Overlay Orchestrator runs on each spoke, it creates a performance SLA to the hub using its loopback address of 10.20.1.1.

Instead of using loopbacks, any business-critical applications and resources connected to the LAN of each device can be used as health check servers for performance SLAs.

## Using the Fabric Overlay Orchestrator

If you cannot view the *VPN > Fabric Overlay Orchestrator* tree menu, configure the FortiGate as a root or a downstream device in the Security Fabric. See Configuring the root FortiGate and downstream FortiGates on page 4848 for more details.

The Fabric Overlay Orchestrator does not work when VDOM mode is enabled.

The following steps should be used to configure a self-orchestrated SD-WAN overlay within a single Security Fabric. These steps must be followed in order, and assume that the prerequisites and network topology are in place.

<!-- page 3688 -->

**1.** Configure the root FortiGate using the Fabric Overlay Orchestrator. **2.** Configure one or more downstream FortiGates using the Fabric Overlay Orchestrator. **3.** Configure an overlay on the spoke for an additional incoming interface on the hub (if applicable). **4.** Verify the firewall policies on the hub FortiGate. **5.** Verify the Fabric Overlay created by the Fabric Overlay Orchestrator: **a.** Verify the IPsec VPN tunnels on the hub FortiGate. **b.** Verify BGP routing on the hub FortiGate. **c.** Verify the performance SLAs on the hub FortiGate. **d.** Verify the firewall policies on a spoke FortiGate. **e.** Verify the IPsec VPN tunnels on a spoke FortiGate. **f.** Verify BGP routing on a spoke FortiGate. **g.** Verify the performance SLAs on a spoke FortiGate. **h.** Verify the spoke-to-spoke ADVPN communication. **6.** Configure SD-WAN rules on the hub FortiGate. **7.** Configure SD-WAN rules on the spoke FortiGates.

When configuring the root and downstream FortiGates, the Fabric Overlay Orchestrator configures the following settings in the background:

- IPsec overlay configuration (hub and spoke ADVPN tunnels)

- BGP configuration

- Policy routing

- SD-WAN zones

- SD-WAN performance SLAs

The FortiGate’s role in the SD-WAN overlay is automatically determined by its role in the Security Fabric. The Fabric root will be the hub, and any first-level downstream devices from the Fabric root will be spokes.

After using the Fabric Overlay Orchestrator on all FortiGates and verifying the overlay settings, complete the SD-WAN deployment configuration using steps 3 (if applicable), and steps 6 and 7. See SD-WAN rules on page 1262 for more information.

### Creating firewall policies

The Fabric Overlay Orchestrator can create firewall policies to allow all traffic through the SD-WAN overlay, or firewall policies to just allow health check traffic through it instead. When the Fabric Overlay Orchestrator is enabled on the root FortiGate, there are three *Policy creation* options:

- *Automatic*: automatically create policies for the loopback interface and tunnel overlays.

- *Health check*: automatically create a policy for the loopback interface so the SD-WAN health checks are functional.

- *Manual*: no policies are automatically created.

The *Automatic* policy creation option creates wildcard allow policies for the tunnel overlays. For some cases, these policies do not provide the necessary granularity to restrict overlay traffic to specific subnets or hosts.

<!-- page 3689 -->

When the Fabric Overlay Orchestrator is configured on a device, changing the policy creation rule will create new policies based on the rule, but it will not delete existing policies. Deleting existing policies must be performed manually.

### Configuring the root FortiGate using the Fabric Overlay Orchestrator

**To configure the root FortiGate using the Fabric Overlay Orchestrator:**

**1.** Go to *VPN > Fabric Overlay Orchestrator*. **2.** Set the *Status* to *Enabled*. The *Role* is automatically selected based on the FortiGate's role in the Security Fabric. Ensure that *Hub* is selected. The Fabric root must always be the hub. **3.** Set *Policy creation* to *Automatic*.

**4.** Click *Next*. The *Overlay* settings appear. **5.** Select one or more interfaces as the *Incoming interface* or the underlay link over which the VPN overlay will be built (two incoming interfaces are selected in this example). **6.** Enter the *Pre-shared key*.

<!-- page 3690 -->

**7.** Click *Next*. The *Local Network* settings appear. **8.** Configure routing and local subnets to share the following with the VPN network:

| *BGP AS* | Optional setting to configure the BGP AS number. By default, this is set to *65400*. |
|---|---|
| *Loopback address block* | Optional setting to configure the loopback IP address. By default, this is set to *10.20.1.1/255.255.255.0*. |
| *Shared interfaces* | Select the interface of the local network to share with the VPN network. |

**9.** Click *Next*. The *Summary* page appears. **10.** Review the settings, then click *Apply*.

<!-- page 3691 -->

An updated *Summary* page appears with all the settings.

Note the following settings in this example:

<!-- page 3692 -->

| SD-WAN zone | Located in the *Status* section: *fabric_vpn_sdwan*. |
|---|---|
| VPN tunnels | Located in the *Overlay* section in the *Incoming interface* table under the *Phase 1 Interface* column: *fabric_vpn1* and *fabric_vpn2*. |
| BGP | Located in the *Local Network* section. The *BGP AS* is *65400*. The *Shared* *subnets* are *10.20.1.1/32* and *172.16.1.0/30*. |
| Loopback interface | Located in the *Local Network* section: *F_Hub_loop*. |
| Firewall policies | Located in two sections: • *Overlay* section in the *Incoming interface* table under the *Policy* column: *Fabric_overlay_0* and *Fabric_overlay_1* • *Local Network* section in the *Shared subnets* table under the *Policies* column: *fabric_vpn_1_in*, *fabric_vpn_0_out*, and *fabric_vpn_0_in* |

### Configuring a downstream FortiGate using the Fabric Overlay Orchestrator

**To configure a downstream FortiGate using the Fabric Overlay Orchestrator:**

**1.** Go to *VPN > Fabric Overlay Orchestrator*. **2.** Set the *Status* to *Enabled*. The *Role* is automatically selected based on the FortiGate's role in the Security Fabric. Ensure that *Spoke* is selected. Only downstream first-level FortiGates can be spokes.

**3.** Click *Next*. The *Local Network* settings appear. **4.** Configure the routing and local subnets to share with the VPN network in the following fields:

| *Shared interfaces* | Select the interface of the local network to share with the VPN network. |
|---|---|

<!-- page 3693 -->

**5.** Click *Next*. As the downstream FortiGate updates, a *Configuring spoke Fabric VPN from root FortiGate* message appears The *Summary* page appears once the update is complete.

**6.** Review the settings, then click *Apply*. An updated *Summary* page appears with all the settings.

<!-- page 3694 -->

Note the following settings in this example:

| SD-WAN zone | Located in the *Status* section: *fabric_vpn_sdwan*. |
|---|---|
| VPN tunnels | Located in the *Overlay* section in the *Incoming interface* table under the *Phase 1 Interface* column: *fabric_vpn1*. |
| BGP | Located in the *Local Network* section. The *BGP AS* is *65400*. The *Shared* *subnets* are *10.1.1.0/24* and *10.20.1.2/32*. |
| Loopback interface | Located in the *Local Network* section: *F_Hub_loop*. |
| Firewall policies | Located in the *Local Network* section in the *Shared subnets* table under the *Policies* column: *fabric_vpn_0_out*, *fabric_vpn_0_in*, and *fabric_vpn_1_* *in*. |

The loopback IP addresses for the branches are generated based on the index number of the trusted device in the root FortiGate's Security Fabric (HUB) configuration.

```
config system csf
    set status enable
    set group-name "fabric"
    config trusted-list
        edit "FGVM02TM22000001"
            set serial "FGVM02TM22000001"
            set index 1
        next
        edit "FGVM02TM22000002"
            set serial "FGVM02TM22000002"
            set index 2
        next
    end
end
```

<!-- page 3695 -->
For example, if Branch1 (index 1) is the first FortiGate and Branch2 (index 2) is the second FortiGate authorized on the root FortiGate, the loopback addresses are generated as follows:

- Branch1 loopback IP: 10.20.1.2

- Branch2 loopback IP: 10.20.1.3

### Configuring an overlay on the spoke for an additional incoming interface on the hub

A hub typically includes two incoming interfaces, but additional interfaces can be configured if needed. On downstream devices, the following warning is displayed on the *Fabric Overlay Orchestrator* page that *The hub* *has multiple overlays configured but only one of the overlays on this device have been configured. Please* *manually select which interface to use for the other overlays.*

**To configure an additional incoming interface on a spoke:**

**1.** Go to *VPN > Fabric Overlay Orchestrator*. **2.** Click *Configure Overlays* in the warning box. **3.** Navigate to the *Overlay* section, click the *+* in the *Incoming interface* field, and select *WAN2 (port2)* to add it to the overlay.

<!-- page 3696 -->

**4.** Click *Next*, then complete the remaining steps in the GUI wizard. On the *Summary* page, the additional interface *WAN2 (port2)* appears in the *Incoming interfaces* table.

<!-- page 3697 -->

### Verifying the firewall policies on the hub FortiGate

Different policies are created on the hub FortiGate based on the *Policy creation* setting in the Fabric Overlay Orchestrator configuration (*Automatic*, *Health check*, or *Manual*).

### Automatic

Go to *Policy & Objects > Firewall Policy* to verify that wildcard firewall policies have been configured on the hub FortiGate. This Fabric Overlay Orchestrator configuration example uses automatic policy creation, and the following firewall policies are configured:

The *Automatic* policy creation option creates wildcard allow policies for the tunnel overlays. For some cases, these policies do not provide the necessary granularity to restrict overlay traffic to specific subnets or hosts.

### Health check

Go to *Policy & Objects > Firewall Policy* to verify that a single firewall policy allowing health check traffic to the hub’s loopback has been configured on the hub FortiGate. For example:

### Manual

Go to *Policy & Objects > Firewall Policy* to verify that no firewall policies have been created by the Fabric Overlay Orchestrator. If desired, firewall policies must be manually configured on the hub FortiGate to allow traffic to the loopback interface for health checks and the overlays.

<!-- page 3698 -->

### Verifying the Fabric Overlay created by the Fabric Overlay Orchestrator

**To verify the IPsec VPN tunnels on the hub:**

**1.** Go to *Dashboard > Network Monitor > VPN*. **2.** Verify that there are two tunnels established for each phase 1 interface.

The naming convention <tunnel_name>_<number> indicates the relative order in which the tunnels were established:

| *fabric_vpn_1_0* | VPN tunnel listening on the hub’s WAN1 incoming interface; established with spoke 1 using its WAN1 interface |
|---|---|
| *fabric_vpn_1_1* | VPN tunnel listening on the hub’s WAN1 incoming interface; established with spoke 2 using its WAN1 interface |
| *fabric_vpn_2_0* | VPN tunnel listening on the hub’s WAN2 incoming interface; established with spoke 1 using its WAN2 interface |
| *fabric_vpn_2_1* | VPN tunnel listening on the hub’s WAN2 incoming interface; established with spoke 2 using its WAN2 interface |

**Verify the BGP routing on the hub:**

**1.** In the CLI, check the BGP peering status:

```
  HUB # get router info bgp summary
  VRF 0 BGP router identifier 10.20.1.1, local AS number 65400
  BGP table version is 11
  1 BGP AS-PATH entries
  0 BGP community entries
  Next peer check timer due in 43 seconds
  Neighbor
            V
                      AS MsgRcvd MsgSent
                                           TblVer
                                                   InQ OutQ Up/Down
                                                                     State/PfxRcd
  10.10.10.1 4
                   65400
                              23
                                      27
                                               11
                                                     0
                                                          0 00:09:28
                                                                            2
  10.10.10.2 4
                   65400
                              16
                                      16
                                               11
                                                     0
                                                          0 00:06:36
                                                                            2
  10.10.11.1 4
                   65400
                              14
                                      20
                                               11
                                                     0
                                                          0 00:09:22
                                                                            2
  10.10.11.2 4
                   65400
                               7
                                      11
                                               11
                                                     0
                                                          0 00:03:22
                                                                            2
Total number of neighbors 4
```

<!-- page 3699 -->
**2.** Check the BGP advertised routes:

```
HUB # get router info bgp neighbors 10.10.10.1 advertised-routes
VRF 0 BGP table version is 11, local router ID is 10.20.1.1
Status codes: s suppressed, d damped, h history, * valid, > best, i - internal
Origin codes: i - IGP, e - EGP, ? - incomplete
   Network
                    Next Hop
                                        Metric
                                                  LocPrf Weight RouteTag Path
*>i10.1.1.0/24
                    10.10.11.1
                                                 100
                                                          0
                                                                   0 i <-/2>
*>i10.1.2.0/24
                    10.10.11.2
                                                 100
                                                          0
                                                                   0 i <-/2>
*>i10.1.2.0/24
                    10.10.10.2
                                                 100
                                                          0
                                                                   0 i <-/1>
*>i10.10.10.0/24
                    10.10.10.253
                                                 100
                                                      32768
                                                                   0 i <-/1>
*>i10.10.11.0/24
                    10.10.10.253
                                                 100
                                                      32768
                                                                   0 i <-/1>
*>i10.20.1.1/32
                    10.10.10.253
                                                 100
                                                      32768
                                                                   0 i <-/1>
*>i10.20.1.2/32
                    10.10.11.1
                                                 100
                                                          0
                                                                   0 i <-/2>
*>i10.20.1.3/32
                    10.10.11.2
                                                 100
                                                          0
                                                                   0 i <-/2>
*>i10.20.1.3/32
                    10.10.10.2
                                                 100
                                                          0
                                                                   0 i <-/1>
*>i172.16.1.0/30
                    10.10.10.253
                                                 100
                                                      32768
                                                                   0 i <-/1>
Total number of prefixes 10
```

**3.** In the GUI, go to *Dashboard > Network Monitor > Routing*. **4.** In the dropdown, select *BGP Neighbors*.

**To verify the performance SLAs on the hub:**

**1.** Go to *Network > SD-WAN* and select the *Performance SLAs* tab. **2.** Verify that the performance SLAs are automatically created for each spoke. The performance SLA naming uses the serial number of the spoke FortiGate. There are two new entries.

<!-- page 3700 -->

**To verify the firewall policies on a spoke FortiGate:**

Different policies are created on the spoke FortiGates based on the hub's *Policy creation* setting in the Fabric Overlay Orchestrator configuration (*Automatic*, *Health check*, or *Manual*). The *Automatic* setting is used in this example.

**1.** Go to *Policy & Objects > Firewall Policy*. **2.** Verify that wildcard firewall policies have been configured.

The *Automatic* policy creation option creates wildcard allow policies for the tunnel overlays. For some cases, these policies do not provide the necessary granularity to restrict overlay traffic to specific subnets or hosts.

If the hub's *Policy creation*setting is *Health Check*, a single firewall policy that allows health check traffic to the spoke’s loopback should be configured on the spoke FortiGates:

<!-- page 3701 -->

If the hub's *Policy creation*setting is *Manual*, there should be no new policies created by the Fabric Overlay Orchestrator. If desired, firewall policies must be manually configured on the spoke FortiGates to allow traffic to the loopback interface for health checks and the overlays.

**To verify the IPsec VPN tunnels on a spoke:**

**1.** Go to *Dashboard > Network Monitor > VPN*. **2.** Verify the IPsec tunnels that go back to the hub.

**To verify BGP routing on a spoke:**

**1.** In the CLI, check the BGP peering status:

```
Branch1 # get router info bgp summary
VRF 0 BGP router identifier 10.20.1.2, local AS number 65400
BGP table version is 5
1 BGP AS-PATH entries
0 BGP community entries
Neighbor
             V
                       AS MsgRcvd MsgSent
                                            TblVer
                                                   InQ OutQ Up/Down
                                                                     State/PfxRcd
10.10.10.253 4
                    65400
                               41
                                       37
                                                4
                                                     0
                                                          0 00:23:39
                                                                            8
10.10.11.253 4
                    65400
                               38
                                       34
                                                4
                                                     0
                                                          0 00:23:33
                                                                            8
Total number of neighbors 2
```

**2.** Check the BGP advertised routes:

```
Branch1 # get router info bgp neighbors 10.10.10.253 advertised-routes
VRF 0 BGP table version is 5, local router ID is 10.20.1.2
Status codes: s suppressed, d damped, h history, * valid, > best, i - internal
Origin codes: i - IGP, e - EGP, ? - incomplete
   Network
                    Next Hop
                                        Metric
                                                  LocPrf Weight RouteTag Path
*>i10.1.1.0/24
                    10.10.10.1
                                                 100
                                                      32768
                                                                   0 i <0/->
*>i10.20.1.2/32
                    10.10.10.1
                                                 100
                                                      32768
                                                                   0 i <0/->
Total number of prefixes 2
```

<!-- page 3702 -->
**3.** In the GUI, go to *Dashboard > Network Monitor > Routing*. **4.** In the dropdown, select *BGP Neighbors*.

**To verify the performance SLAs on a spoke:**

**1.** Go to *Network > SD-WAN* and select the *Performance SLAs* tab. **2.** Verify that the performance SLA is automatically created for the hub FortiGate. There is a new entry (*FABRIC_VPN_HUB*).

**To verify the spoke-to-spoke ADVPN communication:**

**1.** From Branch1, ping Branch2 (10.20.1.3):

```
Branch1 # exec ping-options source 10.20.1.2
Branch1 # exec ping 10.20.1.3
PING 10.20.1.3 (10.20.1.3): 56 data bytes
64 bytes from 10.20.1.3: icmp_seq=0 ttl=254 time=27.7 ms
64 bytes from 10.20.1.3: icmp_seq=2 ttl=255 time=17.4 ms
64 bytes from 10.20.1.3: icmp_seq=3 ttl=255 time=17.5 ms
64 bytes from 10.20.1.3: icmp_seq=4 ttl=255 time=17.4 ms
--- 10.20.1.3 ping statistics ---
5 packets transmitted, 4 packets received, 20% packet loss
round-trip min/avg/max = 17.4/20.0/27.7 ms
```

<!-- page 3703 -->
**2.** Verify the IPsec tunnel summary.

- In the CLI, enter the following:

```
Branch1 # get vpn ipsec tunnel summary
'fabric_vpn_1_0' 10.198.3.2:0
                               selectors(total,up): 1/1
                                                        rx(pkt,err): 25/0
                                                                           tx(pkt,err):
26/2
'fabric_vpn_1' 10.198.5.2:0
                             selectors(total,up): 1/1
                                                      rx(pkt,err): 8032/0
                                                                           tx(pkt,err):
8022/2
'fabric_vpn_2' 10.198.6.2:0
                             selectors(total,up): 1/1
                                                      rx(pkt,err): 7462/0
                                                                           tx(pkt,err):
7478/1
```

The `fabric_vpn_1_0` tunnel was created for spoke 1-to-spoke 2 communication.

- In the GUI, go to *Dashboard > Network Monitor > VPN*.

**3.** Verify that the performance SLA was updated. Go to *Network > SD-WAN* and select the *Performance SLAs* tab.

<!-- page 3704 -->

The first performance SLA, *fabric_vpn_1*, that corresponds to the spoke-to-hub VPN tunnel is shown as up. The second one, *fabric_vpn_1* that corresponds to the spoke-to-spoke VPN tunnel (*fabric_vpn_1_0*) is shown as down since 10.20.1.1 is the IP address corresponding to the hub’s loopback interface that is not present on another spoke.

### Configuring SD-WAN rules on the hub FortiGate

On the hub, the Fabric Overlay Orchestrator automatically creates a performance SLA that corresponds to each spoke FortiGate using the serial number as the name of the performance SLA. SD-WAN rules must be configured on the hub FortiGate to direct traffic to each of the spokes using these performance SLAs.

**To configure SD-WAN rules on the hub FortiGate:**

**1.** Go to *Network > SD-WAN*, select the *SD-WAN Rules* tab, and click *Create New*. **2.** Enter a name (such as *Hub-To-Br1*). **3.** In the *Source* section, set the *Address* to the local subnet of the hub. **4.** Configure the following in the *Destination* section: **a.** Set the *Address* to the local subnet of the spoke. If an address object does not exist yet, click *Create* in the slide-out pane and configure the address. **b.** Set the *Protocol number* as needed (default = *ANY*). **5.** Configure the following in the *Outgoing Interfaces* section: **a.** Set the *Interface selection strategy* to *Lowest cost (SLA)*. **b.** Set the *Interface preference* to the SD-WAN members. **c.** Set *Required SLA target* to the corresponding performance SLA created by the Fabric Overlay Orchestrator for this the spoke. The name is based on the spoke FortiGate's serial number (*FGVM0XXX00000000 #1*).

<!-- page 3705 -->

**6.** Click *OK*. **7.** Repeat these steps for the other spoke. Ensure the *Name* is unique, and that the *Destination* address corresponds to the local subnet behind the spoke.

If you need to disable the Fabric Overlay Orchestrator on the hub FortiGate by setting the *Status* to *Disabled*, you must first delete any SD-WAN rules on the hub FortiGate created using this procedure to ensure the added configuration does not block the clean-up process.

### Configuring SD-WAN rules on the spoke FortiGates

On each spoke, the Fabric Overlay Orchestrator automatically creates a performance SLA that corresponds to the hub FortiGate. An SD-WAN rule must be configured on the spoke FortiGates to direct traffic to the hub FortiGate using this performance SLA.

**To configure an SD-WAN rule on a spoke FortiGate:**

**1.** Go to *Network > SD-WAN*, select the *SD-WAN Rules* tab, and click *Create New*. **2.** Enter a name (such as *LAN-to-HUB*). **3.** In the *Source* section, set the *Address* to the local subnet of the spoke. **4.** Configure the following in the *Destination* section: **a.** Set the *Address* to the local subnet of the hub. If an address object does not exist yet, click *Create* in the slide-out pane and configure the address. **b.** Set the *Protocol number* as needed (default = *ANY*). **5.** Configure the following in the *Outgoing Interfaces* section: **a.** Set the *Interface selection strategy* to *Lowest cost (SLA)*. **b.** Set the *Interface preference* to the SD-WAN members. **c.** Set *Required SLA target* to the corresponding performance SLA created by the Fabric Overlay Orchestrator, which is named *FABRIC_VPN_HUB#1* by default. **6.** Click *OK*.

If you need to disable the Fabric Overlay Orchestrator on a spoke FortiGate by setting the *Status* to *Disabled*, you must first delete any SD-WAN rules on the spoke FortiGate created using this procedure to ensure the added configuration does not block the clean-up process.

## SPA easy configuration key for FortiSASE

A gutter section is available in the *Fabric Overlay Orchestrator* page if the FortiSASE SPA license is active. From this section, the user can open a pane that will generate a FortiSASE SPA easy configuration key based on the current Fabric Overlay Orchestrator configuration which can be used in the SPA setup of FortiSASE.

The easy configuration key is an encode of Base64 of a JSON object. It includes the FortiOS version, gateway, peer IP address, BGP Autonomous Systems (AS), BGP method, and the FortiSASE BGP router subnet.

<!-- page 3706 -->

**To access the easy configuration key:**

**1.** Prepare the two FortiGates: **a.** Go to *System > FortiGuard* and confirm that the FortiGates have a FortiSASE SPA license.

**b.** Configure the Security Fabric in both FortiGates. **c.** Go to *VPN > Fabric Overlay Orchestrator* and enable it on both FortiGates. See Using the Fabric Overlay Orchestrator on page 3687. The *FortiSASE Secure Private Access* section will be included in the gutter.

**2.** Access the easy configuration key:

<!-- page 3707 -->

**a.** In *VPN > Fabric Overlay Orchestrator*, click *View easy configuration keys* in the gutter. The *View easy configuration keys* pane is displayed.

**b.** Select the *Incoming interface*. **c.** Enter the *Gateway*.

Shared subnets cannot conflict with FortiSASE's internal subnets.

**d.** Click *Copy* beside the *Configuration key*. This easy configuration key can be pasted into FortiSASE when setting up SPA.

If the FortiOS administrator makes any changes to BGP or to their IPsec, the configuration key is auto-updated on FortiOS. However, the FortiSASE administrator needs to know to re-copy and paste the configuration into FortiSASE. Currently, there is no way to detect the above and throw a warning on either FortiSASE nor FortiOS GUI.

## Fabric Overlay Orchestrator Topology dashboard widget for hub FortiGates

The *Fabric Overlay Orchestrator Topology* dashboard widget provides an interactive view of hub and spoke devices previously configured using the Fabric Overlay Orchestrator feature. It can display health-check status, multiple tunnels, resource usage, shortcuts, and so on.

This dashboard widget is only available on the hub or root FortiGate device.

<!-- page 3708 -->

**To enable the Fabric Overlay Orchestrator Topology widget:**

**1.** Go to *Dashboard > Status*.

**2.** Click *Add widget*. **3.** Select *Fabric Overlay Orchestrator Topology* under *Security Fabric*.

**4.** Enter the *Auto-play speed*.

**5.** Click *OK*. **6.** Click *Close*.

**To review hub and spoke details in the Fabric Overlay Orchestrator Topology widget:**

**1.** Go to *Dashboard > Status*.

**2.** Click the *Fabric Overlay Orchestrator Topology* widget to expand it.

<!-- page 3709 -->

**3.** Review the topology:

- Select a hub or spoke in the topology to view *Details*, such as *Latency*, *Jitter*, and usage information.

- Hover over a hub or spoke in the topology to view device information, such as *Serial Number*, *Model*, and *Version* information.

- Toggle the display options to define what is displayed.

<!-- page 3710 -->

- Use the *+* and *-* to zoom in and out of the topology.

## Fabric Overlay Orchestrator IPAM integration

The Fabric Overlay Orchestrator supports IPAM integration, enabling the overlay orchestrator to utilize IPAM for Hub and Spoke overlay network and spoke LAN addressing scheme.

The following option is available:

```
config system interface
    edit <name>
        set ipam-conflicts [enable | disable]
        ...
    next
end
```

| **Option** | **Description** |
|---|---|
| `ipam-conflicts [enable \|` `disable]` | Configure behavior for this interface on how to handle IPAM conflict detections. • `enable`: Ignore this interface when IPAM conflicts are detected. • `disable`: Do not ignore this interface when IPAM conflicts are detected. |

<!-- page 3711 -->

The following options are available:

```
config system fabric-vpn
    set loopback-address-block-ipam <string>
    config overlays
        edit <name>
            set overlay-tunnel-block-ipam <string>
            ...
        next
    end
end
```

| **Option** | **Description** |
|---|---|
| `loopback-address-block-` `ipam <string>` | IPAM firewall address that will be used for hub's loopback address. Appears when `status` is set to `enable`. |
| `overlay-tunnel-block-ipam` `<string>` | Source for the overlay tunnel, obtained from the firewall addresses managed by IPAM. |

### Example

In this example, the following FortiGates are configured in a Security Fabric:

- FortiGate FGT_130_Hub is the root FortiGate in the Security Fabric. It is also the SD-WAN Hub.

- FortiGates FGT_131_Spoke1 and FGT_132_Spoke2 are the downstream FortiGates in the Security Fabric. They are also the spokes SD-WAN.

IPAM is enabled on the root FortiGate, and the Fabric Overlay Orchestrator with IPAM is used to configure the Hub and Spoke FortiGates in the Security Fabric.

**To use the Fabric Overlay Orchestrator with IPAM:**

**1.** On the root FortiGate FGT_130_Hub, go to *System > Firmware & Registration* to view the Security Fabric topology.

- FortiGate FGT_130_Hub is the root FortiGate in the Security Fabric. It is also the SD-WAN Hub.

- FortiGates FGT_131_Spoke1 and FGT_132_Spoke2 are the downstream FortiGates in the Security Fabric. They are also the spokes SD-WAN.

**2.** On the Hub (FortiGate FGT_130_Hub), enable IPAM. **a.** Go to *Network > IPAM > IPAM Settings*. **b.** Set *Status* to *Enabled*.

<!-- page 3712 -->

**c.** Enable *Require subnet size match*. **d.** Click *OK*.

**3.** On the root FortiGate (FGT_130_Hub), use the Fabric Overlay Orchestrator with IPAM to configure the Hub. **a.** Go to *VPN > Fabric Overlay Orchestrator*. **b.** Set *Status* to *Enabled*. **c.** Set *Policy creation* to *Automatic*, and click *Next*.

**d.** On the *Overlay settings* page, set the *Incoming Interface* to *port3*. **e.** Enter a *Pre-shared key*, and click *Next*.

<!-- page 3713 -->

**f.** On the *Local Network* page, set *Shared interfaces* to *port2*, and click *Next*.

**g.** On the *Summary* page, review the settings, and click *Apply*.

An updated Summary page appears with all the settings.

<!-- page 3714 -->

**4.** On the downstream FortiGate (FGT_131_Spoke1), use the Fabric Overlay Orchestrator with IPAM to configure Spoke1. **a.** Go to *VPN > Fabric Overlay Orchestrator*. **b.** Set *Status* to *Enabled*, and click *Next*.

**c.** On the *Local Network* page, set *Shared interfaces* to *port2*, and click *Next*.

**d.** On the *Summary* page, review the settings, and click *Apply*.

<!-- page 3715 -->

An updated *Summary* page appears with all the settings.

**5.** On downstream FortiGate (FGT_132_Spoke2), use the Fabric Overlay Orchestrator with IPAM to configure Spoke2, using the same steps as Spoke1 (FGT_131_Spoke1).

**6.** On the root FortiGate (FGT_130_Hub), go to the *Network > IPAM* page, and check loopback interfaces of all FortiGates.

- For the FortiGate FGT_130_Hub, the loopback interface *F_Hub_loop* is configured with IP 172.31.0.1, which is from the FGT_130_Hub IPAM type address *fabric_vpn_default_loopback* subnet 172.31.0.0/255.255.255.0.

- For the FortiGate FGT_131_Spoke1, the loopback interface *F_Spoke_loop* is configured with IP 172.31.0.3, which is from the FGT_130_Hub IPAM type address *fabric_vpn_default_loopback* subnet 172.31.0.0/255.255.255.0.

- For the FortiGate FGT_132_Spoke2, the loopback interface *F_Spoke_loop* is configured with IP 172.31.0.2, which is from the FGT_130_Hub IPAM type address *fabric_vpn_default_loopback* subnet 172.31.0.0/255.255.255.0.

<!-- page 3716 -->

**7.** Remaining on the *IPAM* page for the root FortiGate (FGT_130_Hub), check FGT_130_Hub fabric_vpn interface fabric_vpn_1. The *fabric_vpn__1* is configured with IP 172.31.3.253, which is from the FGT_130_Hub IPAM type address *fabric_vpn_port3_1* (overlay-tunnel subnet) 172.31.3.0/255.255.255.0.

**8.** On the root FortiGate (FGT_130_Hub), view the topology.

<!-- page 3717 -->

**a.** Go to *VPN > Fabric Overlay Orchestrator*, and click *View Fabric Overlay Orchestrator topology*.

The *fabric_vpn* topology page opens.

**b.** Click FortiGate FGT_131_Spoke1 and FortiGate FGT_132_Spoke2 to check the fabric_vpn interface IP (shown as *Tunnel IP* in the topology page). FGT_131_Spoke1 Tunnel IP is 172.31.3.1, and FGT_132_Spoke2 Tunnel IP is 172.31.3.2. Both are from the FGT_130_Hub IPAM type address *fabric_vpn_port3_1* (overlay-tunnel subnet) 172.31.3.0/255.255.255.0.

<!-- page 3718 -->

**To view settings in the CLI:**

**1.** On the root FortiGate (FGT_130_Hub), view the settings created by Fabric Overlay Orchestrator:

```
FGT_130_Hub (Interim)# show system fabric-vpn
config system fabric-vpn
    set status enable
    set policy-rule auto
    config overlays
        edit "port3"
            set ipsec-network-id 1
            set overlay-tunnel-block 172.31.3.0 255.255.255.0
            set overlay-tunnel-block-ipam "fabric_vpn_port3_1"
            set remote-gw 172.16.200.130
            set interface "port3"
            set overlay-policy 1
            set bgp-network 1
            set route-policy 1
            set bgp-neighbor-group "fabric_vpn__1"
            set bgp-neighbor-range 1
            set ipsec-phase1 "fabric_vpn__1"
            set sdwan-member 1
        next
    end
    config advertised-subnets
        edit 1
            set prefix 192.168.10.0 255.255.255.0
            set access bidirectional
            set bgp-network 2
            set firewall-address "fabric_vpn_192.168.10.0_255.255.255.0_FGVMSLTM24092990_1"
            set policies 2 3
        next
        edit 2
            set prefix 172.31.0.1 255.255.255.255
            set bgp-network 3
            set firewall-address "fabric_vpn_172.31.0.1_255.255.255.255_FGVMSLTM24092990_1"
            set policies 4
        next
    end
    set loopback-address-block 172.31.0.0 255.255.255.0
    set loopback-address-block-ipam "fabric_vpn_default_loopback"
    set loopback-interface "F_Hub_loop"
    set loopback-advertised-subnet 2
    set psksecret ENC
UbWaJ4C4KUiM/r5gow7kiJGaA0sYGUv7k5Z/V/+O9ncZf9ETKjJCRxpqY5c4iuBIvUO4YaeMA0YSen0tItX1wOXXKjB/Cz
oTpE8dcdl9sYcRxAEcD2ynSGXN0vJxCiMbPja7PvHMZPeX1Ph3tnp2HZMbvRZCHVz9hBGuijWZkDuGdHWrQ+wctEjCmrsE
FReM+4ypQVlmMjY3dkVA
    set bgp-as 65400
    set sdwan-zone "fabric_vpn_sdwan"
    set health-checks "FGVMSLTM24092992" "FGVMSLTM24092991"
end
```

<!-- page 3719 -->
**2.** On Spoke1 (FGT_131_Spoke1), view the settings created by Fabric Overlay Orchestrator:

```
FGT_131_Spoke1 (Interim)# show system fabric-vpn
config system fabric-vpn
    set status enable
    set policy-rule auto
    set vpn-role spoke
    config overlays
        edit "port3"
            set ipsec-network-id 1
            set overlay-tunnel-block 172.31.3.0 255.255.255.0
            set remote-gw 172.16.200.130
            set interface "port3"
            set bgp-neighbor "172.31.3.253"
            set ipsec-phase1 "fabric_vpn__1"
            set sdwan-member 1
        next
    end
    config advertised-subnets
        edit 2
            set prefix 172.31.0.3 255.255.255.255
            set bgp-network 2
            set firewall-address "fabric_vpn_172.31.0.3_255.255.255.255_FGVMSLTM24092991_1"
            set policies 1
        next
        edit 1
            set prefix 10.1.100.0 255.255.255.0
            set bgp-network 1
            set firewall-address "fabric_vpn_10.1.100.0_255.255.255.0_FGVMSLTM24092991_1"
            set policies 2
        next
    end
    set loopback-address-block 172.31.0.0 255.255.255.0
    set loopback-interface "F_Spoke_loop"
    set loopback-advertised-subnet 2
    set psksecret ENC
RwNQT4m1HwbaOtCiF7enyfnr3bLJlcEI6BqK6gOyyDlwZRcLo59F0BWm+0VEkDZc9mo54sgwYHnK6BlsFnv7qsob0pXQJT
X38/GuX7vTUUyp+APsQs51v75w/O0S3op4WUZZeKjYD1tcP4s3kTq1EdNLzo1pfR32M7r/M/EX+x3qVxdWCmjRl1Be5dHj
V4ShmexcZllmMjY3dkVA
    set bgp-as 65400
    set sdwan-zone "fabric_vpn_sdwan"
    set health-checks "FABRIC_VPN_HUB"
end
```

<!-- page 3720 -->
**3.** On Spoke2 (FGT_132_Spoke2), view the settings created by Fabric Overlay Orchestrator:

```
FGT_132_Spoke2 (Interim)# show system fabric-vpn
config system fabric-vpn
    set status enable
    set policy-rule auto
    set vpn-role spoke
    config overlays
        edit "port3"
            set ipsec-network-id 1
            set overlay-tunnel-block 172.31.3.0 255.255.255.0
            set remote-gw 172.16.200.130
            set interface "port3"
            set bgp-neighbor "172.31.3.253"
            set ipsec-phase1 "fabric_vpn__1"
            set sdwan-member 1
        next
    end
    config advertised-subnets
        edit 2
            set prefix 172.31.0.2 255.255.255.255
            set bgp-network 2
            set firewall-address "fabric_vpn_172.31.0.2_255.255.255.255_FGVMSLTM24092992_1"
            set policies 1
        next
        edit 1
            set prefix 10.2.100.0 255.255.255.0
            set bgp-network 1
            set firewall-address "fabric_vpn_10.2.100.0_255.255.255.0_FGVMSLTM24092992_1"
            set policies 2
        next
    end
    set loopback-address-block 172.31.0.0 255.255.255.0
    set loopback-interface "F_Spoke_loop"
    set loopback-advertised-subnet 2
    set psksecret ENC
yzgc/aH+DvY7FlxWIMsXVu7Xm+JR4aF0TmmdGsYwbgz+vuQ/oGvAzJKZojVAGPbwSiHTAqB8MreIzBKzuFp4VHOly+vgO5
U/wzRMhxr7BGyF91atXfEVG0R9CDxxTexRbwtDwb+UQuk9+xs3ljchlEXtuIyLzV8YNQHn4sbZ0O0nZaQ0+oCTVN1xc+tA
c6IYjHI6k1lmMjY3dkVA
    set bgp-as 65400
    set sdwan-zone "fabric_vpn_sdwan"
    set health-checks "FABRIC_VPN_HUB"
end
```

<!-- page 3721 -->
**4.** On the root FortiGate (FGT_130_Hub), check loopback interfaces of all the FortiGates:

```
FGT_130_Hub (Interim)# show firewall address fabric_vpn_default_loopback
config firewall address
    edit "fabric_vpn_default_loopback"
        set uuid de9d3fae-0cff-51f1-9f4f-e97f05cdf9d1
        set type ipam
        set subnet 172.31.0.0 255.255.255.0
    next
end
FGT_130_Hub (Interim)# show system interface F_Hub_loop
config system interface
    edit "F_Hub_loop"
        set vdom "root"
        set ip 172.31.0.1 255.255.255.255
        set allowaccess ping
        set type loopback
        set role dmz
        set snmp-index 15
        set ipam-conflicts enable
    next
end
FGT_131_Spoke1 (Interim)# show system interface F_Spoke_loop
config system interface
    edit "F_Spoke_loop"
        set vdom "root"
        set ip 172.31.0.3 255.255.255.255
        set allowaccess ping
        set type loopback
        set snmp-index 15
        set ipam-conflicts enable
    next
end
FGT_132_Spoke2 (Interim)# show system interface F_Spoke_loop
config system interface
    edit "F_Spoke_loop"
        set vdom "root"
        set ip 172.31.0.2 255.255.255.255
        set allowaccess ping
        set type loopback
        set snmp-index 15
        set ipam-conflicts enable
    next
end
```

<!-- page 3722 -->
**5.** On the root FortiGate (FGT_130_Hub), view the FGT_130_Hub fabric_vpn interface `fabric_vpn__1`. The `fabric_vpn__1` is configured with IP 172.31.3.253, which is from the FGT_130_Hub IPAM type address `fabric_vpn_port3_1` (overlay-tunnel subnet) 172.31.3.0/255.255.255.0.

```
FGT_130_Hub (Interim)# show firewall address fabric_vpn_port3_1
config firewall address
    edit "fabric_vpn_port3_1"
        set uuid 62aa5a50-3a7f-51f1-6e78-a678ca467fa3
        set type ipam
        set subnet 172.31.3.0 255.255.255.0
    next
end
FGT_130_Hub (Interim)# show system interface fabric_vpn__1
config system interface
    edit "fabric_vpn__1"
        set vdom "root"
        set ip 172.31.3.253 255.255.255.255
        set allowaccess ping
        set type tunnel
        set remote-ip 172.31.3.254 255.255.255.0
        set snmp-index 16
        set ipam-conflicts enable
        set interface "port3"
    next
end
```

**6.** On each spoke, the address list.

FGT_131_Spoke1/FGT_132_Spoke2 Tunnel IP is dynamically assigned by FGT_130_Hub vpn mode-cfg, which isn't configured under interface fabric_vpn__1. It can be checked by diagnose command.

```
FGT_131_Spoke1 (Interim)# diagnose ip address list | grep fabric_vpn__1
IP=172.31.3.1->172.31.3.1/255.255.255.0 index=19 devname=fabric_vpn__1
FGT_132_Spoke2 (Interim)# diagnose ip address list | grep fabric_vpn__1
IP=172.31.3.2->172.31.3.2/255.255.255.0 index=19 devname=fabric_vpn__1
```

<!-- page 3723 -->
